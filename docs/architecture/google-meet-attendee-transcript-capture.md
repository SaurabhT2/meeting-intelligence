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
4. **Receive the event through Pub/Sub.** Workspace Events delivers events to a Google Cloud Pub/Sub topic. The transcript-generated event identifies the transcript resource, which includes the conference record identifier.
5. **Fetch the transcript.** Use the existing Meet read-only scope and adapter to fetch the structured transcript entries while they remain available. Google documents a 30-day availability window after the conference ends.
6. **Reuse existing MI ingestion.** Normalize the artifact, apply the existing owner/account mapping and idempotency rules, write through the existing transcript-ingestion RPC, and enqueue the existing semantic-index job. Ask Your Meetings remains unchanged.

## Important API facts

- `conferenceRecords.list` returns only conferences where the authenticated user was the meeting organiser.
- A meeting space has a stable server-generated `spaces/{space}` name and a `spaces/{meetingCode}` alias. Meeting codes are not durable identifiers.
- Invited calendar participants can receive only conference-started and transcript-file-generated events for a meeting space.
- Workspace Events subscriptions require a Pub/Sub topic as their notification endpoint.
- Without resource data, Workspace Events subscriptions can last up to 7 days; resource-data subscriptions have shorter lifetimes. Meet attendee events should use the minimal payload and fetch transcript content via the Meet API.
- Conference records and transcript entries expire/become unavailable after 30 days.

## Cost gate — not yet zero-cost certified

Google Cloud Pub/Sub currently includes the first 10 GB of monthly message volume at no charge; usage beyond that is billed. A billing-enabled Cloud project and a Pub/Sub topic are required. The free allowance is not a hard spending cap.

Therefore:
- Do not enable Pub/Sub subscriptions in production under the current strict zero-incremental-cost policy until the owner explicitly accepts the billing exposure or a genuinely hard spend cap is available.
- No paid billing account, Pub/Sub topic, push subscription, or Workspace Events subscription is to be created by this implementation without explicit approval.
- If the cost gate is not accepted, the no-new-cloud-infrastructure alternative remains an explicitly user-started, visible Windows Local Agent capture mode, subject to OS-level audio permissions and meeting consent. The current Local Agent does not acquire audio; a new capture-device subsystem and API-owned session/upload contract are required. See [Local Agent audio-capture feasibility audit](../reviews/local-agent-audio-capture-feasibility-2026-12-15.md).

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

## Implementation sequence after cost/consent gate

1. Add a separate Calendar read-only consent flow and a bounded calendar discovery endpoint.
2. Add tested extraction of Meet space aliases from Calendar event conferenceData and resolve them with `spaces.get`.
3. Add owner-scoped subscription records and Pub/Sub push verification/ingress.
4. Add subscription create/renew/delete lifecycle and bounded retry/reconciliation.
5. On transcript-file-generated events, fetch entries, ingest idempotently and enqueue existing Ask indexing.
6. Test with an account that is an attendee (not organiser) of a meeting and verify MI history and Ask retrieval end to end.
7. Keep organiser sync as a separate fallback and expose coverage mode accurately in the UI.

## Official references

- https://developers.google.com/workspace/meet/api/guides/conferences
- https://developers.google.com/workspace/meet/api/guides/meeting-spaces-overview
- https://developers.google.com/workspace/meet/api/guides/artifacts
- https://developers.google.com/workspace/events/guides/events-meet
- https://developers.google.com/workspace/events/guides/create-subscription
- https://developers.google.com/workspace/events/guides/auth
- https://cloud.google.com/pubsub/pricing

## Decision

**Proceed with the attendee route as the preferred provider-native design, but do not implement or activate its Pub/Sub infrastructure until the cost and Calendar-consent gates are explicitly accepted.** Do not describe the current organiser-only slice as complete cross-meeting capture.
