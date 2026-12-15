# Google Meet Attendee Transcript Capture — Design Note

**Status:** API implementation present on feature branch; activation gated  
**Date:** 15 December 2026  
**Applies to:** `feature/unified-meeting-capture`  
**Hard constraint:** No unapproved incremental spend; no silent capture

## Problem

The first Google Meet adapter uses `conferenceRecords.list`. Google documents that this method returns conferences where the authenticated user was the meeting organiser. It does not enumerate all meetings the user merely attended.

That makes organiser-side discovery a valid first slice, not complete personal meeting capture.

## Candidate attendee path

Google's documented Meet and Workspace Events behavior provides a provider-native attendee route:

1. **Discover candidate events from Calendar.** A distinct OAuth start/callback now requests `calendar.events.readonly` alongside `meetings.space.readonly`, with `include_granted_scopes=false`. The disclosure states that MI reads primary-calendar event details only to identify Meet links and cannot create, edit or delete events. The bounded discovery endpoint requests Calendar `conferenceDataVersion=1`, filters video entry points to `meet.google.com`, and returns only minimal event fields plus the canonical Meet space resource. It does not silently reuse the existing read/write Workspace grant.
2. **Resolve the meeting space.** Extract the Meet meeting code from the Calendar `conferenceData`/video entry point and call Meet `spaces.get` using the `spaces/{meetingCode}` alias. The API validates the returned `spaces/{spaceId}` resource and returns the Workspace Events target `//meet.googleapis.com/spaces/{spaceId}`; the meeting code is never persisted as a durable identity.
3. **Subscribe to the individual space.** Authenticated owner-scoped API routes now create, list, inspect/poll, renew and delete per-space subscriptions. Create is idempotent by owner and canonical resource, persists the Google long-running operation while pending, and validates the completed subscription's resource, per-owner topic and exact event-type set. Creation and renewal are disabled unless the event feature flag and push identity/audience configuration are explicitly enabled. A pre-provisioned active owner-specific Pub/Sub endpoint is required. Renewal is currently user-triggered; an automated renewal scheduler remains outstanding. The routes create subscriptions for the space and only the required event types:
   - `google.workspace.meet.conference.v2.started`
   - `google.workspace.meet.transcript.v2.fileGenerated`
   Google documents that calendar invitees and other invited participants can receive these two event types. They do not receive all participant/recording events.
4. **Receive the event through Pub/Sub and Vercel.** Workspace Events delivers the CloudEvent in a Pub/Sub push envelope to the Vercel-hosted MI API. The endpoint verifies Google's OIDC push token, expected audience and service-account email; checks the project and event allowlist; then resolves the exact subscription to an active owner-scoped record. It never trusts an owner ID from the event body.
5. **Persist and claim delivery.** The event ledger deduplicates by owner-scoped Workspace subscription and CloudEvent ID. A short processing lease makes a timed-out Vercel invocation recoverable through Pub/Sub redelivery. Each MI owner must have a distinct Pub/Sub topic and push subscription; each Workspace per-space subscription publishes to that owner's topic. This prevents an event from being ambiguously attributed when multiple MI users attend the same meeting.
6. **Fetch and ingest the transcript.** For transcript-file-generated events, Vercel retrieves the referenced structured transcript entries using the connected user's existing Meet read-only scope, writes through the existing transcript-ingestion RPC and enqueues the semantic-index job. Ask Your Meetings remains unchanged.

## Important API facts

- `conferenceRecords.list` returns only conferences where the authenticated user was the meeting organiser.
- A meeting space has a stable server-generated `spaces/{space}` name and a `spaces/{meetingCode}` alias. Meeting codes are not durable identifiers.
- Invited calendar participants can receive only conference-started and transcript-file-generated events for a meeting space.
- Workspace Events subscriptions require a Pub/Sub topic as their notification endpoint.
- Without resource data, Workspace Events subscriptions can last up to 7 days; resource-data subscriptions have shorter lifetimes. Meet attendee events should use the minimal payload and fetch transcript content via the Meet API.
- Conference records and transcript entries expire/become unavailable after 30 days.

## Cost gate — not yet zero-cost certified

Google's Workspace Events setup guide requires a billing-enabled Cloud project before creating subscriptions. Google Cloud Pub/Sub includes a free monthly usage allowance, but usage beyond that is billable; the allowance is not a hard spending cap. Thus the design can target zero usage charges, but it cannot truthfully promise that no billing account or billing exposure exists.

Therefore:
- The event-ingress code, subscription lifecycle routes and database migration are feature-branch only and disabled by default. The schema separates per-owner Pub/Sub endpoints from per-space Workspace subscriptions. No Pub/Sub topic, push subscription, Workspace Events subscription or hosted migration has been provisioned.
- The implementation targets zero incremental spend and assumes the intended Pub/Sub workload stays within the available free allowance; the free allowance itself is usage-based rather than a hard spend cap. Verify the Cloud project’s actual budget/usage controls before enabling the transport.
- Vercel owns event ingress, delivery processing and orchestration. The Windows Local Agent is not an audio-capture or orchestration fallback; its approved role is local Ollama inference and Whisper transcription only.

## Security and lifecycle requirements

- Calendar discovery must be explicitly consented, bounded and owner-scoped. Do not use the existing broad `calendar.events` grant merely because it technically permits reads; current UI wording promises the opposite.
- Store the stable space resource name, event ID, owner, provider account and subscription ID under the same owner-scoped capture model.
- Bind each subscription to one authenticated owner and one Calendar event. Never infer ownership from an incoming Pub/Sub payload.
- Verify Pub/Sub push authentication, expected audience/service account, topic, subscription and message envelope before accepting an event.
- Deduplicate by CloudEvent ID and transcript resource name. Treat Pub/Sub delivery as at-least-once.
- Validate the transcript resource belongs to the subscribed space and owner mapping before fetching.
- Do not download Drive recordings or request Drive restricted scopes.
- No meeting bot, hidden recording, microphone/system-audio capture, or background local capture.
- Expire/delete subscriptions and local mappings when Calendar events are cancelled, consent is revoked, or subscription renewal fails. Workspace subscriptions require renewal and are not permanent.
- Record source, consent, artifact provenance, timestamps and the exact capture path for audit.

## Implementation status and remaining sequence

Implemented on the API feature branch:
- Separate PKCE Calendar consent start/callback using `calendar.events.readonly` plus Meet readonly; it updates the owner's existing Google Meet Vault-backed connection only after both scopes are confirmed.
- Bounded primary Calendar discovery with conferenceData enabled, strict Meet host filtering, `spaces.get` resolution and minimal event output.
- Authenticated owner-scoped Workspace Events subscription create/list/operation-sync/renew/delete routes, with idempotent owner/resource creation and validation of the returned target, topic, event types and expiry.
- Pending long-running subscription operations are persisted for later polling.
- Create and renew are gated behind the disabled-by-default event flag and exact push configuration; no Pub/Sub resources are provisioned.
- Google OIDC push-token verification with exact configured audience and service-account identity.
- Pub/Sub envelope/project validation and strict allowlist for the two invitee-supported Meet event types.
- Owner-scoped subscription and delivery tables, RLS/service-role-only access, resource binding and CloudEvent deduplication.
- Leased delivery claim/completion; transcript-file-generated events fetch structured entries, reuse transactional MI ingestion and enqueue the existing semantic index.
- The ingress is disabled by default. No hosted migration, Pub/Sub topic, subscription or production deployment exists.

Remaining:
1. Provision a per-owner Pub/Sub topic and push subscription only after the Cloud billing controls and required Meet publisher IAM grant are reviewed; keep the feature flag disabled until verified.
2. Add a scheduled, cost-bounded renewal worker for subscriptions approaching expiry; the current renewal route is user-triggered.
3. Configure the Calendar callback URI and complete consent with a real Google account.
4. Test with an account that is an attendee (not organiser) of a meeting and verify MI history and Ask retrieval end to end.
5. Keep organiser sync as a separate fallback and expose coverage mode accurately in the UI.

## Official references

- https://developers.google.com/workspace/meet/api/guides/conferences
- https://developers.google.com/workspace/meet/api/guides/meeting-spaces-overview
- https://developers.google.com/workspace/meet/api/guides/artifacts
- https://developers.google.com/workspace/events/guides/events-meet
- https://developers.google.com/workspace/events/guides/create-subscription
- https://developers.google.com/workspace/events/guides/auth
- https://cloud.google.com/pubsub/pricing
- https://developers.google.com/workspace/events/guides/create-subscription

## Decision

**Proceed with the Vercel-hosted attendee event-processing path as the preferred provider-native design.** The ingress and transcript-processing code are implemented behind a disabled feature flag; do not activate it until the Calendar-consent, subscription-lifecycle and Cloud billing-control checks are complete. Do not describe the organiser-only manual-sync slice as complete cross-meeting capture.
