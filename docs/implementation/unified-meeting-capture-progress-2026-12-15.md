# Unified Meeting Capture — Implementation Progress

**Historical implementation snapshot:** 15 December 2026  
**Last reconciled:** 24 December 2026  
**Historical working branch:** `feature/unified-meeting-capture`  
**Current deployment state:** API PR #103 and Web PR #61 are merged to their respective `main` branches. The attendee event path remains disabled; no production activation is claimed.  
**Cost policy:** No incremental paid capture, media or inference services; Pub/Sub billing exposure remains an activation gate.

> **Status reconciliation (24 December 2026):** This document preserves the 15 December implementation snapshot below. Later changes supersede its draft/unmerged statements: API PR #103 and Web PR #61 were merged; the separate read-only Calendar consent and owner-scoped Workspace Events subscription lifecycle are implemented in API `main`; Web PR #62 (safe Google Meet sync diagnostics) has also merged. The attendee event ingress remains disabled by default, no per-owner Pub/Sub infrastructure or live Workspace Events subscriptions have been provisioned, and the real-account attendee-to-MI-history-to-Ask acceptance is still outstanding. Subscription renewal is user-triggered; scheduled renewal is not implemented. The 85% Pub/Sub guardrail is still a draft foundation, not a provider-enforced billing cap. Do not claim zero billing exposure or production readiness until authoritative usage metering/reconciliation and billing controls are verified.

---

## Historical snapshot — 15 December 2026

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
- A Vercel-hosted attendee event ingress and processor are now implemented on the API feature branch, behind a disabled-by-default flag. The route verifies Google OIDC push identity, audience and service-account email; validates the Pub/Sub project and event allowlist; resolves an active owner-scoped subscription; deduplicates CloudEvents; leases the delivery; fetches transcript entries; and reuses the existing MI transcript ingestion and semantic-index queue. No provider subscription or Pub/Sub infrastructure has been provisioned.
- A tested adapter helper resolves a Calendar Meet meeting-code alias with `spaces.get`, validates the returned `spaces/{spaceId}` resource and returns the full Workspace Events target `//meet.googleapis.com/spaces/{spaceId}`. Meeting codes are aliases and are not persisted as durable identifiers.
- Added a separate PKCE Calendar consent flow using only `calendar.events.readonly` plus `meetings.space.readonly` and basic identity scopes. The callback validates both grants and updates the existing Google Meet connection only after explicit consent; it does not reuse the separate Gmail/Calendar read-write integration grant.
- Added bounded primary Calendar discovery (maximum 30 days, maximum 100 results per page) with `conferenceDataVersion=1`, strict `meet.google.com` link filtering, `spaces.get` canonical resolution and minimal returned event fields.
- Added authenticated owner-scoped Workspace Events subscription routes: create, list, poll pending create operations, renew and delete. Creation is idempotent per owner and canonical space; completed operations are checked against the expected resource, per-owner topic, exact event types and expiry. Pending long-running operations are persisted. Renewal is currently user-triggered; scheduled renewal automation is not implemented.
- Subscription create/renew and event ingress are gated behind `google_workspace_events_enabled` (false by default) and push identity/audience configuration. An active per-owner Pub/Sub endpoint must already exist; the API does not provision Pub/Sub resources.
- Google Workspace Events documentation allows invited participants to receive conference-started and transcript-file-generated events for a meeting space. Participant-level join/leave events are not available to invitees.
- Added a Google Workspace Events adapter for create/get/renew/delete of per-space subscriptions. The authenticated API routes that call it, persist the returned subscription lifecycle and reconcile expiry are still outstanding.
- The Integrations UI now exposes separate read-only Calendar consent, upcoming Meet discovery, per-meeting attendee subscription create/status/remove controls and manual subscription renewal. It displays the backend provisioning boundary; no automatic subscription renewal worker exists yet.
- Workspace Events requires Pub/Sub and Google's setup guide requires a billing-enabled Cloud project. The implementation targets zero usage charges by staying within the free allowance, but that allowance is usage-based, not a hard spend cap. Vercel owns event ingress, event processing and orchestration; Pub/Sub is only the provider notification transport. The route remains disabled until the subscription lifecycle and project billing controls are verified.
- Google Meet transcript entries and conference records are available for 30 days after the conference ends.
- Transactional ingestion into existing `public.meetings` and `public.transcripts` tables with owner checks, row locks and replay protection.
- Successful ingestion queues the existing MI semantic-index workflow for the affected meeting IDs, so captured transcripts can enter the Ask retrieval index without a separate manual indexing step.
- OAuth callback can optionally redirect to the Web Integrations page through a fixed operator-configured URL; the default remains a safe JSON response. The Web page displays a connection confirmation and removes the callback query parameter.
- Sync rejects timezone-naive ranges and ranges longer than 30 days before credential access. Google Meet meeting codes are not misrepresented as human-readable titles.
- Existing MI meeting/transcript schema is extended only by feature-branch migrations; no hosted Supabase migration has been applied.

### API verification

- Previous full API CI run `49538247576` passed quality/tests, local Supabase Phase 0 security acceptance and P6 acceptance, including transcript-ingestion replay/owner-isolation and Local Agent inference-queue acceptance.
- Latest API CI run `49549010285` is pending for the Calendar consent/discovery and subscription lifecycle revision. Earlier runs exposed and corrected a Meet resource regex escaping issue and Ruff violations; do not treat the current head as verified until the latest quality, pytest and local Supabase Phase 0 acceptance jobs finish.
- Web browser functional acceptance and optional P0-03 two-hour signed-upload-expiry acceptance are skipped by workflow design; the Web PR has its own authenticated Playwright acceptance.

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
- Previous Web CI run `49534450173` passed ESLint, TypeScript, production build and authenticated Playwright browser acceptance.
- Latest Web CI run `49551203750` passed ESLint, TypeScript, production build and authenticated Playwright browser acceptance, including the expired/revoked subscription re-enable UI. Its workflow clones the API default branch, so it validates the Web UI against the existing API baseline, not the feature-branch migration in API PR #103.
- Integrations sync result reports how many meetings were queued for Ask semantic indexing.

## Windows Local Agent audio-capture audit

Reviewed the current `SaurabhT2/meeting-intelligence-local-agent` main branch. It is an inference runtime, not an audio acquisition runtime:

- `transcription/cli.py` accepts an existing media file.
- `worker/live_processor.py` downloads an audio chunk that has already been created and staged by the API, then transcribes it.
- `transcription/audio_utils.py` validates/probes media files; it does not acquire audio.
- `integrations/api/client.py` claims/heartbeats/completes API-owned jobs; it has no capture-session or audio-acquisition contract.
- No WASAPI loopback, microphone capture or device-acquisition source was found in the inspected repository modules.

The audit confirms the Local Agent remains an inference runtime. Its approved role is restricted to local Ollama inference and Whisper transcription; audio acquisition, provider integration and orchestration are explicitly out of scope. See `docs/reviews/local-agent-audio-capture-feasibility-2026-12-15.md`.

## Current limitations

- Google Meet first slice covers conferences organised by the connected account, not all meetings the user merely attended. This is a provider API limitation, not a permission toggle in MI.
- Vercel-hosted Workspace Events ingress, transcript processing, Calendar read-only consent/discovery APIs and subscription create/list/sync/renew/delete APIs are implemented on the feature branch but remain disabled. The Integrations UI is wired; actual per-owner Pub/Sub provisioning and scheduled subscription renewal remain outstanding.
- No Pub/Sub topic or Workspace Events subscription has been provisioned; no hosted migration or Vercel deployment has occurred.
- Local Agent is inference-only (Ollama/Whisper); no audio acquisition or general-purpose orchestration is planned.
- Google Meet transcript entries have a 30-day availability window after the conference ends.
- Google Meet only; Teams and Zoom adapters are not implemented.
- No live media, meeting bot, recording download, Drive restricted scope or automated background polling.
- Transcript availability also depends on host settings, Workspace edition, admin policy and artifact generation.
- Google OAuth verification and sensitive-scope approval remain deployment gates.
- The capability model deliberately does not claim a verified zero-cost path until real deployment and account gates are checked. Workspace Events requires a billing-enabled Cloud project and Pub/Sub's free tier is not a hard spend cap.
- The manual sync path has not yet been exercised against a real Google Meet account; synthetic CI validates the API, migration and existing platform regressions, not live provider access.

## Next steps

1. Provision per-owner Pub/Sub topic/push endpoint configuration only after Cloud billing controls and the required Meet publisher IAM permission are verified; keep ingress disabled until then.
2. Add a scheduled, cost-bounded renewal worker; the current renewal action is manual.
3. Complete local Supabase Phase 0/P6 migration and security acceptance plus Web Playwright acceptance for the latest revisions.
4. Configure the Google OAuth callback URIs and validate organiser-side sync plus attendee-side event delivery with an authorised Workspace account.
5. Verify a captured transcript appears in MI history and is answerable through Ask Your Meetings.
6. Only after explicit approval: merge the API and Web PRs in a coordinated order, apply the migration to hosted Supabase, configure production OAuth and deploy.
7. Evaluate Teams and Zoom independently against zero-cost and tenant-permission gates.

## Change-control boundary

Both implementation PRs remain draft. No merge to `main`, hosted Supabase migration, Vercel deployment, production OAuth configuration, Pub/Sub provisioning or paid-service activation has been performed.
