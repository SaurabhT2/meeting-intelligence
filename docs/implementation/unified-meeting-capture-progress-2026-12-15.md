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
- Bounded manual sync endpoint: maximum 100 meetings per request and maximum 90-day date range.
- Transactional ingestion into existing `public.meetings` and `public.transcripts` tables with owner checks, row locks and replay protection.
- Existing MI meeting/transcript schema is extended only by a feature-branch migration; no hosted Supabase migration has been applied.

API verification on the latest branch revision:

- Ruff lint and format passed.
- 819 pytest tests passed.
- Both Meeting Capture migrations applied successfully to local Supabase.
- Phase 0 security acceptance passed.
- P6 location, venue and event acceptance passed.
- Optional P0-03 signed-upload-expiry acceptance was skipped by the workflow; it is not claimed as passed.

### Web — first connection and sync controls

Draft PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/61

Implemented on the feature branch:

- Separate Meeting Capture card in Integrations.
- Loads provider capabilities and owner-scoped connection metadata.
- Starts the separate Google Meet OAuth flow.
- Offers manual sync for the previous 30 days and reports meetings, discovered transcripts, ingested transcripts and skipped artifacts.
- Existing Gmail, Calendar, reminder and webhook UI remains usable if capture endpoints are not yet deployed.

Verification:

- ESLint passed.
- TypeScript passed.
- Production build passed.
- Playwright browser acceptance is running; do not mark it complete until the workflow finishes successfully.

## Current limitations

- Google Meet only; Teams and Zoom adapters are not implemented.
- No live media, meeting bot, recording download, Drive restricted scope or automated background polling.
- Google Meet REST access is not guaranteed for every account or meeting. Transcript availability depends on host settings, Workspace edition, admin policy and artifact generation.
- Google OAuth verification and sensitive-scope approval remain deployment gates.
- The capability model deliberately does not claim a verified zero-cost path until the real deployment and account gates are checked.
- The Local Agent is not yet a microphone/system-audio capture runtime. Existing inference execution remains unchanged.
- The manual sync path has not yet been exercised against a real Google Meet account; synthetic CI validates the API, migration and existing platform regressions, not live provider access.

## Next steps

1. Finish Web Playwright acceptance.
2. Add a database-level acceptance for the transcript-ingestion RPC if needed before production enablement.
3. Complete the real Google Cloud OAuth configuration/verification and test with an authorized Workspace account.
4. Verify one transcript end-to-end appears in MI meeting history and is answerable through Ask Your Meetings.
5. Only after explicit approval: merge the API and Web PRs in a coordinated order, apply the migration to hosted Supabase, configure OAuth redirect/scopes and deploy.
6. Audit the Windows Local Agent capture boundary, then evaluate Teams and Zoom independently against the zero-cost and tenant-permission gates.

## Change-control boundary

Both implementation PRs remain draft. No merge to `main`, hosted Supabase migration, Vercel deployment, production OAuth configuration or paid-service activation has been performed.
