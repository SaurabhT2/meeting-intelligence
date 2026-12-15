# Unified Meeting Capture — Implementation Progress

**Date:** 15 December 2026  
**Working branch:** `feature/unified-meeting-capture`  
**Deployment state:** Not merged or deployed  
**Cost policy:** No incremental paid capture, media or inference services

## Current delivery

### API — Google Meet first provider

Draft PR: https://github.com/SaurabhT2/meeting-intelligence-api/pull/103

Implemented on the feature branch:

- Provider-neutral capture contracts and a capability registry, separate from the inference-provider registry.
- Owner-scoped capture connections, external meeting identity mapping and artifact ledger.
- Vault-backed credential storage, in-place secret refresh/reconnect and atomic one-time OAuth state.
- Separate Google Meet OAuth flow using PKCE and `meetings.space.readonly`; existing Gmail/Calendar scopes remain unchanged.
- Google Meet REST adapter for conference discovery, transcript resource discovery and structured transcript-entry retrieval.
- Bounded manual sync endpoint: maximum 100 meetings per request and maximum 30-day date range, matching the documented transcript-entry retention window.
- Google Meet discovery is organiser-only: `conferenceRecords.list` returns conferences where the authenticated user was the meeting organiser, not every conference they attended. This is an explicit first-slice coverage limitation.
- A separate attendee-side design note documents the provider-native route: bounded Calendar event discovery, resolving the Meet space, per-space Workspace Events subscription, Pub/Sub delivery, then transcript retrieval through the existing Meet read-only adapter and MI ingestion pipeline. This path is designed but not implemented or activated.
- A tested adapter helper now resolves a Calendar Meet meeting-code alias with `spaces.get` and validates the returned canonical `spaces/{spaceId}` resource. Meeting codes are aliases and must not be persisted as durable identifiers.
- Google Workspace Events documentation allows invited participants to receive conference-started and transcript-file-generated events for a meeting space. Participant-level join/leave events are not available to invitees.
- The attendee route needs explicit read-only Calendar consent. The existing Google Workspace OAuth grant includes `calendar.events` (read/write), while the current Integrations UI says MI does not list the calendar. Do not silently reuse that grant for attendee discovery; align consent and UI before implementation.
- Workspace Events requires Pub/Sub. The first 10 GB/month is free, but usage beyond that is billable and the free tier is not a hard spending cap. The implementation target is zero incremental spend; do not describe the free tier as a guaranteed no-billing cap. Vercel owns event ingress and orchestration; Pub/Sub is only the provider notification transport.
- Google Meet transcript entries and conference records are available for 30 days after the conference ends.
- Transactional ingestion into existing `public.meetings` and `public.transcripts` tables with owner checks, row locks and replay protection.
- Successful ingestion queues the existing MI semantic-index workflow for the affected meeting IDs, so captured transcripts can enter the Ask retrieval index without a separate manual indexing step.
- OAuth callback can optionally redirect to the Web Integrations page through a fixed operator-configured URL; the default remains a safe JSON response. The Web page displays a connection confirmation and removes the callback query parameter.
- Sync rejects timezone-naive ranges and ranges longer than 30 days before credential access. Google Meet meeting codes are not misrepresented as human-readable titles.
- Existing MI meeting/transcript schema is extended only by feature-branch migrations; no hosted Supabase migration has been applied.

### API verification

Latest full API CI run before the small `spaces.get` alias helper/test was added: `49537130949`.

- Ruff lint passed.
- Ruff format passed.
- Pytest passed.
- Phase 0 local Supabase security acceptance passed, including Meeting Capture transcript-ingestion replay/owner-isolation and Local Agent inference-queue acceptance.
- P6 local Supabase location, venue and event acceptance passed.
- Web browser functional acceptance and optional P0-03 two-hour signed-upload-expiry acceptance were skipped by workflow design; the Web PR has its own authenticated Playwright acceptance.
- A newer API CI run `49538247576` now includes the `get_space_by_meeting_code` helper and its two tests. Ruff lint, Ruff format and pytest have passed; local Supabase Phase 0 security acceptance is still starting, and P6 is pending. The full workflow is not yet green.

### Web — first connection and sync controls

Draft PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/61

Implemented on the feature branch:

- Separate Meeting Capture card in Integrations.
- Loads provider capabilities and owner-scoped connection metadata.
- Starts the separate Google Meet OAuth flow.
- Offers manual sync for the previous 30 days and reports meetings, discovered transcripts, ingested transcripts and skipped artifacts.
- Existing Gmail, Calendar, reminder and webhook UI remains usable if capture endpoints are not yet deployed.
- Provider capability notes are rendered in the Meeting Capture card, so organiser-only and 30-day limitations are visible in the UI.

Verification:
- Web CI run `49534450173` passed ESLint, TypeScript, production build and authenticated Playwright browser acceptance.
- Integrations sync result reports how many meetings were queued for Ask semantic indexing.

## Windows Local Agent audio-capture audit

Reviewed the current `SaurabhT2/meeting-intelligence-local-agent` main branch. It is an inference runtime, not an audio acquisition runtime:

- `transcription/cli.py` accepts an existing media file.
- `worker/live_processor.py` downloads an audio chunk that has already been created and staged by the API, then transcribes it.
- `transcription/audio_utils.py` validates/probes media files; it does not acquire audio.
- `integrations/api/client.py` claims/heartbeats/completes API-owned jobs; it has no capture-session or audio-acquisition contract.
- No WASAPI loopback, microphone capture or device-acquisition source was found in the inspected repository modules.

A local attendee-capture fallback therefore requires a new explicit acquisition subsystem plus API-owned capture-session/upload contracts; it is not a configuration switch. See `docs/reviews/local-agent-audio-capture-feasibility-2026-12-15.md`.

## Current limitations

- Google Meet first slice covers conferences organised by the connected account, not all meetings the user merely attended. This is a provider API limitation, not a permission toggle in MI.
- Attendee-side Workspace Events/Pub/Sub path is documented in `docs/architecture/google-meet-attendee-transcript-capture.md` but not implemented. It requires separate Calendar read-only consent, Pub/Sub infrastructure and explicit acceptance of the billing exposure.
- Local Agent currently does not acquire microphone/system audio; explicit Windows capture is a new workstream.
- Google Meet transcript entries have a 30-day availability window after the conference ends.
- Google Meet only; Teams and Zoom adapters are not implemented.
- No live media, meeting bot, recording download, Drive restricted scope or automated background polling.
- Transcript availability also depends on host settings, Workspace edition, admin policy and artifact generation.
- Google OAuth verification and sensitive-scope approval remain deployment gates.
- The capability model deliberately does not claim a verified zero-cost path until real deployment and account gates are checked.
- The manual sync path has not yet been exercised against a real Google Meet account; synthetic CI validates the API, migration and existing platform regressions, not live provider access.

## Next steps

1. Resolve the attendee-side cost and consent gates: decide whether Pub/Sub's free-tier-with-billable-overage model is acceptable, and approve a separate Calendar read-only consent/UI disclosure. If not, scope the Windows Local Agent capture subsystem as a new explicit feature.
2. Run CI on the latest adapter alias-resolution helper and tests; do not claim those commits verified until a run is available.
3. Obtain the Google OAuth client configuration and consent, then validate the organiser-side callback, token refresh, conference discovery and transcript ingestion with an authorised Workspace account.
4. Verify a captured transcript appears in MI history, is indexed by the existing Local Agent/Ollama embedding queue via the API-owned semantic-index workflow, and is answerable through Ask Your Meetings.
5. Only after explicit approval: merge the API and Web PRs in a coordinated order, apply the migration to hosted Supabase, configure production OAuth and deploy.
6. Evaluate Teams and Zoom independently against zero-cost and tenant-permission gates.

## Change-control boundary

Both implementation PRs remain draft. No merge to `main`, hosted Supabase migration, Vercel deployment, production OAuth configuration, Pub/Sub provisioning or paid-service activation has been performed.
