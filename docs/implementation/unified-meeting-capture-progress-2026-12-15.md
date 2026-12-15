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
- A separate attendee-side design note now documents the provider-native route: bounded Calendar event discovery, resolving the Meet space, per-space Workspace Events subscription, Pub/Sub delivery, then transcript retrieval through the existing Meet read-only adapter and MI ingestion pipeline. This path is designed but not implemented or activated.
- Google Workspace Events documentation allows invited participants to receive conference-started and transcript-file-generated events for a meeting space. This is the key attendee-side signal; participant-level join/leave events are not available to invitees.
- The attendee route needs explicit read-only Calendar consent. The existing Google Workspace OAuth grant includes `calendar.events` (read/write), while the current Integrations UI says MI does not list the calendar. Do not silently reuse that grant for attendee discovery; align consent and UI before implementation.
- Workspace Events requires Pub/Sub. The first 10 GB/month is free, but usage beyond that is billable and the free tier is not a hard spending cap. Under the strict zero-incremental-cost policy, Pub/Sub provisioning and subscriptions remain blocked pending explicit cost approval.
- Google Meet transcript entries are available for 30 days after the conference ends; older meetings may remain undiscoverable as transcript content even if meeting metadata exists.
- Transactional ingestion into existing `public.meetings` and `public.transcripts` tables with owner checks, row locks and replay protection.
- Successful ingestion queues the existing MI semantic-index workflow for the affected meeting IDs, so captured transcripts can enter the Ask retrieval index without a separate manual indexing step.
- OAuth callback can optionally redirect to the Web Integrations page through a fixed operator-configured URL; the default remains a safe JSON response. The Web page displays a connection confirmation and removes the callback query parameter.
- Sync rejects timezone-naive ranges and ranges longer than 30 days before credential access. Google Meet meeting codes are not misrepresented as human-readable titles.
- Existing MI meeting/transcript schema is extended only by a feature-branch migration; no hosted Supabase migration has been applied.

API verification before this scope clarification:

- Ruff lint and format passed.
- 821 pytest tests passed on API CI run `49534600902`.
- Both Meeting Capture migrations applied successfully to local Supabase.
- Phase 0 security acceptance passed, including the new SQL-level Meeting Capture transcript-ingestion acceptance: first ingestion, idempotent replay, owner isolation and persisted artifact linkage.
- P6 location, venue and event acceptance passed.
- The follow-up API CI run `49534600902` passed after the OAuth callback redirect, sync-range validation and automatic semantic-index queueing changes. The callback route explicitly disables response-model inference for its JSON/redirect response union.
- Optional P0-03 signed-upload-expiry acceptance was skipped by the workflow; it is not claimed as passed.

### Web — first connection and sync controls

Draft PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/61

Implemented on the feature branch:

- Separate Meeting Capture card in Integrations.
- Loads provider capabilities and owner-scoped connection metadata.
- Starts the separate Google Meet OAuth flow.
- Offers manual sync for the previous 30 days and reports meetings, discovered transcripts, ingested transcripts and skipped artifacts.
- Existing Gmail, Calendar, reminder and webhook UI remains usable if capture endpoints are not yet deployed.
- The provider capability notes are rendered in the Meeting Capture card, so the organiser-only and 30-day limitations are visible in the UI.

Verification before the scope clarification:

- Latest Web CI run `49534450173` passed ESLint, TypeScript, production build and authenticated Playwright browser acceptance.
- The Integrations sync result now reports how many meetings were queued for Ask semantic indexing.

## Current limitations

- Google Meet first slice covers conferences organised by the connected account, not all meetings the user merely attended. This is a provider API limitation, not a permission toggle in MI.
- Attendee-side Workspace Events/Pub/Sub path is documented in `docs/architecture/google-meet-attendee-transcript-capture.md` but not implemented. It requires separate Calendar read-only consent, Pub/Sub infrastructure and explicit acceptance of the billing exposure.
- Google Meet transcript entries have a 30-day availability window after the conference ends.
- Google Meet only; Teams and Zoom adapters are not implemented.
- No live media, meeting bot, recording download, Drive restricted scope or automated background polling.
- Transcript availability also depends on host settings, Workspace edition, admin policy and artifact generation.
- Google OAuth verification and sensitive-scope approval remain deployment gates.
- The capability model deliberately does not claim a verified zero-cost path until the real deployment and account gates are checked.
- The Local Agent is not yet a microphone/system-audio capture runtime. Existing inference execution remains unchanged.
- The manual sync path has not yet been exercised against a real Google Meet account; synthetic CI validates the API, migration and existing platform regressions, not live provider access.

## Next steps

1. Resolve the attendee-side cost and consent gates: decide whether Pub/Sub's free-tier-with-billable-overage model is acceptable, and approve a separate Calendar read-only consent/UI disclosure. If not, prioritize a visible, explicit Windows Local Agent capture mode instead.
2. Obtain the user's Google OAuth client configuration and consent, then validate the organiser-side callback, token refresh, conference discovery and transcript ingestion with an authorised Workspace account.
3. Verify a captured transcript appears in MI history, is indexed by the existing Local Agent/Ollama embedding queue via the API-owned semantic-index workflow, and is answerable through Ask Your Meetings.
4. Only after explicit approval: merge the API and Web PRs in a coordinated order, apply the migration to hosted Supabase, configure production OAuth and deploy.
5. Audit the Windows Local Agent capture boundary, then evaluate Teams and Zoom independently against zero-cost and tenant-permission gates.

## Change-control boundary

Both implementation PRs remain draft. No merge to `main`, hosted Supabase migration, Vercel deployment, production OAuth configuration or paid-service activation has been performed.
