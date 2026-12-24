# Unified Meeting Capture — Current-State Audit

**Audit date:** 15 December 2026  
**Baseline:** `main` of the API, Web and Windows Local Agent repositories  
**Working branch:** `feature/unified-meeting-capture`  
**Purpose:** Record verified reusable foundations and gaps before implementation.

## Executive finding

MI has a reusable Google Workspace OAuth/integration foundation and a Web provider directory, but the reviewed implementation does not yet establish Teams, Google Meet or Zoom meeting capture. The current Local Agent is documented and packaged as an inference executor, not as a Windows meeting-audio capture runtime.

The implementation should extend existing integration boundaries without confusing calendar/email integrations with meeting-capture providers or confusing inference providers with external meeting-platform adapters.

## 1. API repository — `meeting-intelligence-api`

### Verified existing components

- `app/api/integrations.py` owns the integration provider directory, owner-scoped connection listing, webhook management and Google OAuth routes.
- Existing provider directory advertises:
  - `google_calendar`: Google OAuth connection implemented.
  - `gmail`: Google OAuth connection implemented.
  - `microsoft_calendar`: planned.
  - No Teams meeting, Google Meet meeting or Zoom meeting provider is currently advertised.
- Existing Google OAuth uses PKCE, state, token exchange, user profile verification and refresh-token handling.
- `app/providers/google_workspace.py` currently defines these Google scopes:
  - `openid`, `email`, `profile`
  - `gmail.send`, `gmail.metadata`
  - `calendar.events`
- The Google Workspace adapter contains Gmail and Google Calendar operations. The reviewed source does not contain Meet conference, participant, recording or transcript retrieval operations.
- Existing Google OAuth is used for Gmail and Calendar. Do not silently expand this existing consent request with Meet restricted scopes.
- `app/providers/registry.py` and `app/api/v1.py` expose an inference-provider registry and `/api/v1/providers`. This registry describes local transcription/inference capabilities; it is not the external meeting-platform integration registry.
- `app/api/integrations.py` exposes `/api/v1/integrations/providers` and outgoing signed workflow webhooks. The existing webhook functionality is not a verified inbound Teams/Meet/Zoom event subscription pipeline.
- `app/main.py` mounts the integrations and versioned API routers. New routes should follow existing router ownership and authentication patterns.
- API README states that the API owns authorization, application state, orchestration, persistence and workflow state; the Local Agent is not allowed to access Supabase directly.

### API gaps to close

1. Provider-neutral meeting-capture adapter contract, separate from `InferenceProvider`.
2. Provider-specific OAuth connection lifecycle and narrowly scoped permissions.
3. Secure storage, refresh, revocation and deletion of provider credentials.
4. Incoming webhook/event verification and subscription renewal.
5. Meeting discovery, provider-to-MI identity mapping and idempotent artifact ingestion.
6. Capability and status reporting that distinguishes metadata, artifacts and live-media support.
7. Provider-specific retry/backoff, rate-limit handling and audit evidence.

## 2. Web repository — `meeting-intelligence-web`

### Verified existing components

- `src/app/integrations/page.tsx` already provides an authenticated Integrations & Notifications surface.
- It calls `/api/v1/integrations/providers` and displays provider status and owner connections.
- It has an existing Google Workspace connect flow at `/api/v1/integrations/oauth/google/start`.
- Its current Google explanation explicitly limits the existing connection to Gmail send and Google Calendar event creation.
- The page has reusable loading, error, connection status and signed-in account patterns.

### Web gaps to close

1. Add distinct Teams, Google Meet and Zoom connection cards and account state.
2. Explain provider permissions, Workspace/tenant requirements, recording/transcript availability and consent.
3. Show per-provider capabilities and degradation reason (metadata only, post-meeting artifacts, local fallback).
4. Add disconnect/revoke and connection-health UX using API-owned operations.
5. Avoid presenting a provider as live-capture capable when only post-meeting artifacts are available.

## 3. Windows Local Agent repository

### Verified existing components

- README describes a Windows-native local inference runtime for Faster-Whisper, Ollama and optional pyannote.
- The Local Agent authenticates to the API broker and executes API-authored inference requests.
- It has no Supabase URL, service-role key, PostgREST access or direct Storage credentials.
- `pyproject.toml` dependencies include Pydantic, HTTPX, dotenv and PyAV; optional GPU/diarization dependencies are separate.
- Existing queues are live transcription chunks, batch transcription and Ollama inference. These are inference execution queues, not evidence of desktop system-audio acquisition.

### Local Agent gaps to verify before implementation

1. Inspect runtime modules and Windows packaging for any existing WASAPI loopback/system-audio or microphone capture.
2. If absent, select a maintained Windows-compatible capture mechanism that adds no paid dependency or hosted service.
3. Define explicit user start/stop, device selection, visible capture state, consent, buffering and crash recovery.
4. Send captured media/session data through the authenticated API contract; do not introduce direct Supabase access or application orchestration into the agent.
5. Confirm capture does not bypass platform controls, protected media boundaries or meeting consent.

## 4. Central architecture and governance

- The central `meeting-intelligence` repository is documentation/governance only.
- Cross-platform architecture and decisions belong in the central repository; runtime implementation belongs in the API, Web and Local Agent repositories.
- Android/iOS are not included in the first implementation slice. They remain consumers of canonical MI meetings; any native mobile capture path requires a separate OS-permission design.
- Existing Ask Your Meetings and beta flows remain outside this integration change.

## 5. Google-specific implementation gates

1. Meet REST API usage has no additional API usage charge and has published per-minute quotas; implement quota-aware exponential backoff.
2. Meet REST API uses user OAuth. Use least-privilege scopes and separate Meet authorization from the existing Gmail/Calendar grant.
3. `meetings.space.readonly` is sensitive and requires OAuth app verification.
4. `drive.meet.readonly` is restricted. Google may require restricted-scope verification and a third-party security assessment when MI stores/transmits this data server-side. This may create compliance cost even though API calls are free.
5. Workspace edition, organizer/host permissions, administrator policy and Drive availability determine whether native recording/transcript artifacts exist.
6. Google Meet Media API endpoints are scheduled to shut down on 15 January 2027. Do not build the live-capture path on this API.
7. Google Meet data must not be used for employee performance tracking or user evaluation. Keep the product use user-benefiting and consented.

Official sources:
- https://developers.google.com/workspace/meet/api/guides/overview
- https://developers.google.com/workspace/meet/api/guides/limits
- https://developers.google.com/workspace/meet/api/guides/authenticate-authorize
- https://developers.google.com/workspace/workspace-api-user-data-developer-policy
- https://developers.google.com/workspace/meet/release-notes
- https://support.google.com/meet/answer/12849897

## 6. Recommended first implementation slice

1. Add a separate meeting-capture provider contract and capability model in the API. Do not reuse or rename the inference provider registry.
2. Extend the integration provider directory with explicit capability fields, initially disabled/unavailable until the provider adapter and OAuth gate are ready.
3. Build provider-neutral canonical meeting identity and idempotent artifact ingestion before enabling provider polling/webhooks.
4. Add separate provider OAuth flows; do not broaden existing Google Gmail/Calendar scopes.
5. Update the Web Integrations page to render the new capabilities and permission states.
6. In parallel, finish the Local Agent audio-capture audit. Implement local capture only after confirming no existing reusable capture module.
7. Enable one provider at a time after real-account testing; preserve the same downstream MI pipeline.

## 7. Verification status

| Area | Audit result |
|---|---|
| Existing Google Workspace OAuth | Verified present |
| Google Meet adapter | Not found in reviewed source |
| Teams meeting adapter | Not found in provider directory/reviewed source |
| Zoom meeting adapter | Not found in provider directory/reviewed source |
| Meeting-capture adapter abstraction | Not found in reviewed source |
| Inference-provider registry | Verified present; separate concern |
| Web integration surface | Verified present |
| Incoming provider meeting-event pipeline | Not established |
| Windows Local Agent inference runtime | Verified present |
| Windows system-audio capture | Not yet verified; requires source-level audit |
| Canonical provider meeting identity | Not yet verified in relevant ingestion paths |

**Important:** This is a bounded source audit of the reviewed files, not a claim that every file in all repositories has been exhaustively inspected. No integration implementation, production configuration change, deployment or migration is claimed by this audit.
