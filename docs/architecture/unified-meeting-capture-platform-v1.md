# Unified Meeting Capture Platform — Architecture V1

**Status (reconciled 24 December 2026):** Provider-neutral capture foundation and Google Meet organiser-side discovery/manual transcript ingestion are merged into API `main` (PR #103) and Web `main` (PR #61). The attendee-side Calendar/Workspace Events path is implemented in the API behind a disabled-by-default feature flag; it is not activated or production-ready. Teams and Zoom adapters remain unimplemented.  
**Cost policy:** Hard zero-incremental-spend requirement; the attendee event path is not yet certified against billing exposure.  
**Scope:** Provider-neutral Teams, Google Meet and Zoom capture integration; Google Meet is the first implemented provider slice

## 1. Objective

Extend Meeting Intelligence (MI) to discover, capture and ingest meetings hosted on Teams, Google Meet and Zoom while preserving one provider-independent intelligence pipeline.

The platform adapters are input channels, not separate intelligence products. A meeting captured from any supported provider must resolve to one canonical MI meeting and flow through the existing transcript, speaker, memory, retrieval and Ask Your Meetings pipelines.

## 2. Non-negotiable constraints

1. No paid API plans, paid meeting-bot subscriptions, paid cloud transcription, paid GPU, or paid media-processing infrastructure.
2. Use provider APIs only where available within free access and applicable quotas.
3. Use existing MI API, Supabase free allocation, Vercel service/orchestration capabilities and locally installed inference models.
4. Never silently switch to paid services or cloud inference.
5. If a capability is unavailable without payment, degrade gracefully and report the limitation.
6. No production deployment, Vercel configuration change, Supabase plan change, or production migration is part of this work without separate approval.
7. Do not destabilize Ask Your Meetings, existing beta workflows, or current meeting ingestion.
8. Capture and processing require appropriate user authorization, meeting consent, provider permissions and organizational policy compliance.

Zero-cost means zero incremental vendor/service spend. It does not imply that OAuth verification, security assessments, legal review, engineering or user-operated hardware have no effort or indirect cost.

## 3. Target architecture

```text
Teams API / Google Meet REST API / Zoom APIs
                    |
          Provider-specific adapters
                    |
      OAuth + subscriptions + discovery
                    |
       Vercel-hosted MI API
       (event ingress + orchestration)
                    |
        Owner-bound event ledger
                    |
       Provider artifact retrieval
                    |
       Canonical meeting identity
                    |
       Existing MI ingestion pipeline
                    |
   Transcript -> intelligence -> memory -> Ask

Windows Local Agent
  Ollama inference + Whisper transcription only
```

### Separation of responsibilities

- **Vercel service/orchestration layer:** Owns event ingress, provider/workflow orchestration, service-side integrations, scheduled work and coordination across providers. Keep orchestration in Vercel rather than the Windows Local Agent.
- **Web:** Owns account connection UX, provider status, permissions explanation, meeting discovery status, capture controls and user-visible failure/degradation states. It must not hold provider client secrets or refresh tokens.
- **Windows Local Agent:** Inference-only runtime. It may run local Ollama inference and Whisper transcription for work dispatched through MI. It must not acquire microphone/system audio, host provider integrations, coordinate workflows, own meeting state or act as a general-purpose service runtime.
- **Central repository:** Owns cross-platform architecture, decisions, roadmap, status and acceptance governance.
- **Android/iOS:** Consume canonical MI meetings and intelligence. Native platform capture is not part of the first implementation slice; any later mobile capture must respect OS restrictions and be separately designed.

## 4. Capture modes

### Mode A — Post-meeting artifact ingestion

Preferred first delivery. Discover meeting records and retrieve available transcripts, recordings or attendance artifacts through provider-supported APIs. Normalize them and submit them to the existing MI pipeline.

### Mode B — Provider event-driven artifact capture

Use provider events delivered to authenticated Vercel-hosted MI endpoints. Persist an owner-bound delivery, claim it with a short lease, fetch the referenced transcript through the provider API, and reuse the existing MI ingestion and semantic-index pipeline. Pub/Sub is a notification transport, not an orchestration runtime.

### Mode C — Provider live media

Only implement if a provider exposes a supported, policy-compliant path that remains within the zero-cost constraint. No paid bots or paid media infrastructure.

## 5. Provider-specific constraints and design implications

### Google Meet

- Meet REST API usage is available at no additional cost, subject to per-minute quotas and 429 handling with exponential backoff.
- REST API requires user OAuth. Request the narrowest scopes possible.
- Meeting space metadata uses sensitive scopes and requires Google app verification.
- Access to Meet-created recordings/transcripts through Drive uses restricted scopes such as `drive.meet.readonly`; restricted-scope verification and, when data is stored/transmitted by MI servers, a third-party security assessment may apply. This is a compliance/cost gate, not an API usage fee.
- Native recordings/transcripts depend on Workspace edition, host permissions, administrator policy, Drive availability and meeting configuration. Do not promise artifact availability for every personal Gmail or Workspace account.
- Meet REST API can provide conference records, participants, recordings, transcript resources and transcript entries when available.
- Google announced that the Meet Media API endpoints will be shut down on 15 January 2027. Do not build the live capture design on Meet Media API.
- Google Meet API data must not be used for employee performance tracking or user evaluation. Product use must remain focused on user-benefiting meeting productivity, outcomes, insights and collaboration, with consent and authorization.

Official references:
- https://developers.google.com/workspace/meet/api/guides/overview
- https://developers.google.com/workspace/meet/api/guides/limits
- https://developers.google.com/workspace/meet/api/guides/authenticate-authorize
- https://developers.google.com/workspace/workspace-api-user-data-developer-policy
- https://developers.google.com/workspace/meet/release-notes
- https://support.google.com/meet/answer/12849897

**Gate:** Before enabling server-side transcript/recording retrieval for general users, complete the OAuth verification and restricted-scope/security-assessment feasibility review. Build the adapter behind a capability flag until this gate is cleared.

#### Attendee-side Google Meet capture — implemented, gated

The first Google Meet adapter uses `conferenceRecords.list`, which is organiser-only. Do not claim that it captures every meeting the connected user attended.

The provider-native attendee route is implemented in the API behind a disabled-by-default feature flag: bounded Calendar discovery of Meet video entry points; resolution of the meeting space with `spaces.get` using its meeting-code alias; owner-scoped per-space Workspace Events subscription lifecycle routes for conference-started and transcript-file-generated events; authenticated Pub/Sub event ingress; transcript retrieval with the existing Meet read-only scope; and reuse of the existing MI ingestion and semantic-index queue. Google explicitly limits invited participants to those two event types. Live subscriptions and Pub/Sub infrastructure have not been provisioned, and the route is not activated.

Important constraints:
- Meeting codes are aliases and must not be stored as durable identifiers; persist the returned server-generated space name.
- Attendee discovery uses a separate, explicitly disclosed `calendar.events.readonly` consent flow alongside Meet read-only scope; it does not reuse the existing broad `calendar.events` read/write grant. Real-account consent and end-to-end validation remain outstanding.
- Workspace Events requires a Pub/Sub topic. Pub/Sub's first 10 GB/month is free, but usage beyond that is billable; the free tier is not a hard spend cap. This route is not certified zero-cost until billing exposure is explicitly accepted.
- Do not provision per-owner Pub/Sub topics/push subscriptions, create live Workspace Events subscriptions, or activate this path until billing controls, IAM, renewal operations and real-account acceptance are verified and explicitly approved.
- Vercel owns event ingress and orchestration. The Windows Local Agent is not a capture or integration fallback; it is restricted to local Ollama inference and Whisper transcription.

See [Google Meet attendee transcript capture design](google-meet-attendee-transcript-capture.md).

### Microsoft Teams

- Start with Microsoft Graph for meeting metadata, attendance and available transcript/recording artifacts.
- Validate delegated vs application permissions, tenant admin consent, policy settings, organizer/participant access and artifact availability.
- Do not assume every tenant permits application access to meeting artifacts.
- Evaluate real-time media APIs only after a free, supported and operationally feasible path is proven.
- Do not introduce paid bot services.

Official references to validate during implementation:
- https://learn.microsoft.com/graph/teams-concept-overview
- https://learn.microsoft.com/graph/api/resources/callrecords-api-overview
- https://learn.microsoft.com/graph/api/resources/onlinemeeting

### Zoom

- Start with OAuth, webhooks, meeting metadata and available cloud recording/transcript artifacts.
- Validate account plan, host permissions, app scopes, retention settings and recording availability.
- Treat Zoom RTMS as a separate capability gate. Do not assume unlimited or zero-cost media streaming; do not enable any paid credits or services.
- If no free, supported live-media route is available, degrade to provider-supported post-meeting artifacts; do not route audio acquisition through the Windows Local Agent.

Official references to validate during implementation:
- https://developers.zoom.us/docs/api/
- https://developers.zoom.us/docs/api/webhooks/
- https://developers.zoom.us/docs/rtms/

## 6. Canonical meeting identity and idempotency

A provider meeting is not automatically a new MI meeting. The API must resolve provider identities and artifacts to a canonical owner-scoped `mi_meeting_id`.

Minimum identity dimensions:
- Provider and provider tenant/account identifier.
- Provider meeting/space identifier.
- Provider conference/session identifier where distinct.
- Organizer and authenticated MI owner mapping.
- Start/end timestamps and timezone.
- Participant/session identifiers.
- Source artifact identifiers and content hashes.

Ingestion must be idempotent. Re-fetching a transcript, recording or attendance record must update/reconcile the same canonical meeting and must not create duplicate meetings, transcript segments, summaries, memory entries or Ask evidence.

Preserve source provenance, original timestamps, participant identifiers, transcript segment ordering, capture mode, consent/authorization evidence and artifact processing version.

## 7. Initial implementation sequence

### Workstream 0 — Current-state audit (first)

- Inspect API provider registry, integration routes, OAuth/token storage, webhook framework, meeting schema, ingestion services and existing provider capability endpoint.
- Inspect Web integrations UI and current account connection flows.
- Audit the Windows Local Agent inference contract only; do not expand it into an audio capture or orchestration runtime.
- Identify existing reusable code before adding abstractions.
- Record gaps and exact files to change. No speculative refactor.

### Workstream 1 — Provider-neutral API foundation

- Define provider adapter and capability contracts.
- Add provider connection/account model and secure token lifecycle using existing security conventions.
- Add provider event/subscription registration and webhook verification.
- Add meeting discovery and canonical identity resolution.
- Add artifact ingestion, idempotency, retry/backoff and audit.
- Keep each provider feature flag independently controllable.

### Workstream 2 — First post-meeting provider

- Implement the first provider only after the audit identifies the lowest-risk free path.
- Validate one real test account and supported meeting types.
- Ingest a transcript/artifact into an existing MI meeting and verify all existing intelligence features.
- Do not infer the provider ordering from API popularity; choose based on permissions, free access, artifact coverage and testability.

### Workstream 3 — Remaining providers

- Implement Teams and Zoom using the same adapter contract.
- Avoid provider-specific branches in the intelligence engine.
- Add provider-specific capability reporting and graceful degradation.

### Workstream 4 — Provider event orchestration on Vercel

- Implement provider event ingress, authenticated delivery, leased processing and retries in the Vercel-hosted MI API.
- Validate webhook/Pub/Sub OIDC identity, audience, subscription project, active owner-scoped subscription, resource binding and CloudEvent deduplication.
- Retrieve provider artifacts with the connected user's least-privilege OAuth token and reuse the existing MI ingestion/indexing pipeline.
- Keep provider credentials and persistence behind the existing MI API/Supabase security boundary.
- Dispatch only local inference work to the Windows Local Agent; Ollama and Whisper remain its only service roles.
- Do not add microphone/system-audio acquisition, provider OAuth or orchestration to the Local Agent.

## 8. Acceptance criteria

1. Users can connect and disconnect each provider independently.
2. Provider tokens and secrets never reach browser/mobile clients or Local Agent.
3. Provider capabilities are discovered and surfaced accurately; unavailable artifacts are not represented as errors in MI intelligence.
4. Meeting discovery is owner-scoped and tenant/account aware.
5. A meeting has one canonical MI identity even when multiple artifacts or ingestion paths refer to it.
6. Repeated webhooks, polling and artifact downloads are idempotent.
7. Transcript timestamps, speaker/participant identifiers and provenance are preserved.
8. Existing MI transcript, notes, intelligence, memory and Ask Your Meetings behavior remains unchanged for existing meetings.
9. Provider throttling, expired OAuth, revoked consent, missing artifacts and tenant policy restrictions degrade safely.
10. No paid service is invoked; tests assert no paid/cloud fallback configuration is enabled.
11. Automated tests cover provider contract conformance, OAuth state/CSRF, webhook signatures, ownership isolation, idempotency, retries and artifact reconciliation.
12. Real-account acceptance is completed separately for each provider before marking it verified.

## 9. Out of scope for the first slice

- Paid bots or third-party capture vendors.
- Paid Zoom RTMS credits or paid cloud media processing.
- Google Meet Media API.
- Employee performance scoring or individual ranking from Meet data.
- Mobile OS-level call interception.
- Production migrations, deployment, or changing existing beta flags.
- Rewriting the intelligence or Ask Your Meetings pipelines.

## 10. Decision log

| Decision | State |
|---|---|
| Zero incremental vendor/service spend | Approved |
| Vercel service/orchestration plane; Local Agent inference-only (Ollama/Whisper) | Approved |
| One provider-neutral ingestion and intelligence pipeline | Approved |
| No mandatory meeting bot | Approved |
| No paid cloud inference/media fallback | Approved |
| Start with a current-state audit before implementation | Approved |
| Provider delivery order | Pending audit |
| Google restricted-scope verification/security assessment | Must be resolved before production artifact access |
| Mobile capture integration | Deferred to separate design |

---
**Implementation status (reconciled 24 December 2026):** API PR #103 and Web PR #61 are merged. The API includes separate read-only Calendar consent and bounded Meet discovery, owner-scoped Workspace Events subscription lifecycle routes, authenticated Pub/Sub ingress, CloudEvent deduplication, leased delivery processing and transcript ingestion into the existing MI pipeline. The event path remains disabled by default; no per-owner Pub/Sub topics/push subscriptions or live Workspace Events subscriptions have been provisioned, and no hosted migration or production deployment is claimed here. Subscription renewal is currently user-triggered; a scheduled renewal worker and real-account attendee end-to-end acceptance remain outstanding. The Pub/Sub 85% application guardrail remains a separate draft workstream and is not a provider-enforced billing cap. Do not claim zero billing exposure or activate the attendee path until authoritative usage metering/reconciliation and billing controls are verified. Teams and Zoom remain unimplemented. See [implementation progress](../implementation/unified-meeting-capture-progress-2026-12-15.md).
