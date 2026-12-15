# Google Meet Attendee Transcript Capture — Design Note

**Status:** Feasibility established; implementation gated  
**Date:** 15 December 2026  
**Applies to:** `feature/unified-meeting-capture`  
**Hard constraint:** No unapproved incremental spend; no silent capture

## Problem

The first Google Meet adapter uses `conferenceRecords.list`. Google documents that this method returns conferences where the authenticated user was the meeting organiser. It does not enumerate all meetings the user merely attended.

That makes organiser-side discovery a valid first slice, not complete personal meeting capture.

## Candidate attendee path

Google's documented Meet and Workspace Events behavior provides a provider-native attendee route:

1. **Discover candidate events from Calendar.** Read a bounded date window of the user's primary calendar and identify events with a Google Meet video entry point. Do not ingest arbitrary event data. The existing Google Workspace connection currently requests `calendar.events` (read/write); the current UI copy says it does not list the calendar. Do not silently reuse that grant for attendee discovery. The attendee feature must have an explicit, separate disclosure and preferably a separate read-only Calendar consent grant.
2. **Resolve the meeting space.** Extract the Meet meeting code from the Calendar `conferenceData`/video entry point and call Meet `spaces.get` using the `spaces/{meetingCode}` alias. Store the returned server-generated space resource name, not the meeting code; Google warns that meeting codes can be reassigned/reused. A validated adapter helper for this lookup and unit tests are now present on the API feature branch; they are not yet CI-verified.
3. **Subscribe to the individual space.** Create a Google Workspace Events subscription for the space and only the required event types:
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
- The event-ingress code and database migration are feature-branch only and disabled by default. The schema separates per-owner Pub/Sub endpoints from per-space Workspace subscriptions, so one owner's push subscription cannot be confused with another owner's event. No Pub/Sub topic or Workspace Events subscription has been provisioned.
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
- Google OIDC push-token verification with exact configured audience and service-account identity.
- Pub/Sub envelope/project validation and strict allowlist for the two invitee-supported Meet event types.
- Owner-scoped subscription and delivery tables, RLS/service-role-only access, resource binding and CloudEvent deduplication.
- Leased delivery claim/completion; transcript-file-generated events fetch structured entries, reuse transactional MI ingestion and enqueue the existing semantic index.
- The ingress is disabled by default. No hosted migration, Pub/Sub topic, subscription or production deployment exists.

Remaining:
1. Add a separately disclosed Calendar read-only consent flow and bounded calendar discovery.
2. Create/renew/delete per-space Workspace Events subscriptions only after consent and deployment gates are satisfied.
3. Verify Vercel push endpoint audience/service-account configuration and Cloud project budget/usage controls.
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
