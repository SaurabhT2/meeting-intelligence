# Phase-wise feature status

Source: canonical [master feature inventory](master-feature-inventory.csv), 173 rows, imported from API branch `feature/phase0-foundation-closure` at commit `6084ca3fd645f8e9f69054bbef75b270cf3dd8bf`. Counts are computed directly from that CSV; this dashboard is a derived view.

| Phase | Total | Implemented | Partial | Pending | Deferred | Unverified | Not implemented |
|---|---:|---:|---:|---:|---:|---:|---:|
| Phase 0 | 22 | 5 | 17 | 0 | 0 | 0 | 0 |
| Phase 1 | 35 | 25 | 8 | 2 | 0 | 0 | 0 |
| Phase 2 | 39 | 17 | 14 | 8 | 0 | 0 | 0 |
| Phase 3 | 19 | 6 | 8 | 3 | 2 | 0 | 0 |
| Phase 4 | 26 | 19 | 6 | 0 | 0 | 0 | 1 |
| Phase 5 | 22 | 13 | 9 | 0 | 0 | 0 | 0 |
| Phase 6 | 10 | 7 | 3 | 0 | 0 | 0 | 0 |


## Feature-level status by phase — canonical 173-feature inventory

This is the feature-level view requested for the tracker. Each row below is sourced directly from `master-feature-inventory.csv`; the **Dependency / blocked on** field states the concrete prerequisite for every Partial, Pending, Deferred or Not implemented item.

**Legend:** Implemented · Partial · Pending · Deferred · Unverified · Not implemented

Total feature rows: **173**. The tables below include every feature, not only the current follow-through items.

### Phase 0 — 22 features

<text>Implemented: 5 · Partial: 17</text>

| Feature ID | Feature | Status | Dependency / blocked on |
|---|---|---|---|
| P0-01 | Android live transcription V1 | **Partial** | Awaiting: Multi-device and supported-Android-version acceptance; final release gates |
| P0-02 | Live-chunk backend E2E | **Partial** | Awaiting: Run scripts/accept_live_chunk_pipeline.py with consent-cleared speech audio, an authenticated test user and the local GPU worker; verify session closure, detected language, every chunk terminal/succeeded with non-empty text, then verify Android live/final transcript. Chunk-window logic and index-contiguity checks are covered by committed tests; the E2E script now rejects HTTP 409 duplicate uploads/rows rather than counting them as successful, with explicit status-contract tests |
| P0-03 | Migrations, RLS and storage policies | **Partial** | Awaiting: Clean Supabase migration reset and Phase 0 security acceptance now pass in main-branch CI. The signed-upload contract verifies the private bucket, two-hour expiry claim, path binding and fresh upload. The actual HTTP rejection after the two-hour expiry window still requires the dedicated soak test (`scripts/accept_signed_upload_expiry_soak.py`) |
| P0-04 | Offline recording and upload recovery | **Partial** | Awaiting: Validate physical-device process-death/network interruption, imported content-URI persistence, retry exhaustion and cancellation behavior |
| P0-05 | GPU worker processing and recovery | **Partial** | Awaiting: Validate long-running large-v3 inference, VRAM headroom and interactive concurrency on the target workstation |
| P0-06 | Production API configuration | **Partial** | Awaiting: Production API configuration and release-client verification |
| P0-07 | PC/GPU agent online-offline status | **Partial** | Awaiting: API heartbeat persistence and Android/Web/iOS status banners are implemented; verify migration application, live PostgREST heartbeat freshness and cross-client/device acceptance |
| P0-08 | Processing progress and job visibility | **Partial** | Awaiting: Consistent progress visibility on all clients |
| P0-09 | Structured error reporting | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P0-10 | Android CI, lint, unit tests, APK and alignment | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P0-11 | iOS and Web integration verification | **Partial** | Awaiting: Successful Web and iOS main-branch builds are verified; complete authenticated API integration and physical-device/browser acceptance |
| P0-12 | Crash reporting and recording recovery | **Partial** | Awaiting: Validate force-stop/process-crash behavior and interrupted MediaRecorder file readability on physical devices; retain local-only diagnostics |
| P0-13 | Document processing data flows | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P0-14 | Privacy copy matches processing | **Partial** | Awaiting: Verify live-chunk and retention disclosures across clients |
| P0-15 | Feature flags and release configuration | **Partial** | Awaiting: Web PR #7 merged. Typed Android/iOS feature flag fetch and fail-closed gates remain in PRs #5; API server defaults now fail closed in PR #6. Await all remaining CI/merges, then validate all five switches and runtime fail-closed behavior across clients. No Vercel deployment |
| P0-16 | Record Phase 0 decisions | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P0-17 | Documentation matches code | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P0-18 | Scheduler v2 and VRAM measurement | **Partial** | Awaiting: GPU semaphore, strict priority and measured VRAM contention controls |
| P0-19 | Server-side live-chunk retention | **Partial** | Awaiting: The final-transcript marker migration is applied to hosted Whisper and its owner-validated FK/timestamp plus service-role-only idempotent marker RPC are catalog-verified. Retention requires a closed session, a non-null marker older than 24 hours and all chunks terminal; missing markers fail closed. Wire the marker RPC into final-transcript completion and keep cleanup disabled until the full retention gate passes |
| P0-20 | Golden-meeting evaluation set | **Partial** | Awaiting: Ten synthetic text-only fixtures exist; add consent-cleared/synthetic audio and approve languages plus human-review annotations before ASR-quality gates |
| P0-21 | Parity scorecard baseline | **Partial** | Awaiting: Proposed nine-capability scorecard exists; approve weights and establish a measured baseline |
| P0-22 | Port hardening fixes to iOS | **Partial** | Awaiting: iOS hardening fixes are merged and successful post-merge Xcode build is verified; complete physical-device recovery/security and cross-platform parity acceptance |

### Phase 1 — 35 features

<text>Implemented: 25 · Partial: 8 · Pending: 2</text>

| Feature ID | Feature | Status | Dependency / blocked on |
|---|---|---|---|
| P1-01 | Native recording, pause/resume/background capture | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-02 | Import existing audio | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-03 | Offline recording and reliable upload/sync | **Partial** | Awaiting: Offline audio recovery and interruption tests |
| P1-04 | Live transcription beta | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-05 | Whisper and on-device transcription | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-06 | Shared GPU transcription | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-07 | Multilingual transcription and language detection | **Partial** | Awaiting: Hindi, Marathi, Hinglish and English benchmark |
| P1-08 | Speaker diarisation | **Partial** | Awaiting: Accuracy evaluation |
| P1-09 | Executive Summary | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-10 | Key discussion points | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-11 | Decisions | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-12 | Action items | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-13 | Open questions | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-14 | Risks and blockers | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-15 | Next steps | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-16 | Timestamp-linked notes | **Partial** | Awaiting: Source-audio validation across devices |
| P1-17 | Full audio playback | **Partial** | Awaiting: Remote playback for recordings from other devices |
| P1-18 | Timestamp-to-audio seeking | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-19 | Highlight active transcript segment | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-20 | Search within current transcript | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-21 | Rename and delete meeting | **Partial** | Awaiting: Storage audio-object deletion and cascade verification |
| P1-22 | Basic sharing of notes | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-23 | Export transcript and notes | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-24 | Markdown, PDF and JSON export | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-25 | Local-only processing | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-26 | Optional Shared GPU processing | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-27 | Optional cloud processing with consent | **Partial** | Awaiting: Separate cloud-model routing and consent decision |
| P1-28 | Authentication, isolation, encryption and RLS | **Partial** | Awaiting: Adversarial security and encryption verification |
| P1-29 | Retention and live-chunk cleanup | **Pending** | Awaiting: Server-side cleanup and retention acceptance |
| P1-30 | Recording integrity and idempotent sync | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-31 | Generalised notes contract | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-32 | Speakers unavailable message | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-33 | Language-picker limitation | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-34 | Client job cancellation | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-35 | Split MainActivity into per-screen files | **Pending** | Awaiting: Refactoring and regression checks |

### Phase 2 — 39 features

<text>Implemented: 17 · Partial: 14 · Pending: 8</text>

| Feature ID | Feature | Status | Dependency / blocked on |
|---|---|---|---|
| P2-01 | Global meeting search | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-02 | Topic, participant, customer and project search | **Partial** | Awaiting: Android HistoryFilters now supports participant, customer, project, topic, tag and folder criteria and is unit-tested. Filter UI wiring and facet data from synced workspace records remain |
| P2-03 | Date, speaker and meeting filters | **Partial** | Awaiting: Android HistoryFilters implements time-zone-aware date range, speaker and meeting criteria and is unit-tested. Recordings-list UI wiring and full Android/iOS parity remain |
| P2-04 | Playback speed and skip silence | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-05 | Speaker navigation and waveform | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-06 | Trim recording and audio highlights | **Partial** | Awaiting: Android non-destructive trim is persisted in an audio sidecar JSON file; playback and seeking are constrained to the trim window. Named highlight-clip UI and server synchronization remain |
| P2-07 | Folders, tags and categories | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-08 | Audio export and shareable clips | **Partial** | Awaiting: Android can export the trimmed range as a WAV clip through the system file picker without altering the original recording. Server-side clip storage and broader shareable-clip workflows remain |
| P2-09 | Editable transcript | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-10 | Rename and correct speaker labels | **Partial** | Awaiting: Web/iOS parity |
| P2-11 | Custom vocabulary and jargon | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-12 | Language-specific model selection | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-13 | Alternative ASR adapters | **Partial** | Awaiting: Additional ASR providers |
| P2-14 | Transcript translation | **Pending** | Awaiting: Translation pipeline and UX |
| P2-15 | Word-level timestamps and confidence | **Partial** | Awaiting: Word-level UI and confidence benchmarks |
| P2-16 | Noise reduction and audio-quality checks | **Pending** | Awaiting: Audio enhancement and quality analysis |
| P2-17 | Bookmarks and timestamped highlights | **Partial** | Awaiting: Web/iOS UI and acceptance |
| P2-18 | Human text notes during recording | **Partial** | Awaiting: Active-recording capture validation |
| P2-19 | Built-in summary templates | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-20 | Multiple summaries per recording | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-21 | User-created templates | **Partial** | Awaiting: Complete edit/delete UX |
| P2-22 | Template auto-detection with override | **Pending** | Awaiting: Classifier and manual override |
| P2-23 | 1:1, sales, interview and project templates | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-24 | Stand-up, lecture, SOAP, customer and leadership templates | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-25 | Human notes combined with AI notes | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-26 | Automatic transcription-to-summary pipeline | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-27 | Completion and failure notifications | **Partial** | Awaiting: Processing notification validation |
| P2-28 | Follow-up email and message drafts | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-29 | Tone and language selection | **Partial** | Awaiting: Language selection and translation |
| P2-30 | Share-sheet handoff | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-31 | Privacy centre and data-flow view | **Pending** | Awaiting: User-facing privacy centre |
| P2-32 | Consent kit and participant notification | **Partial** | Awaiting: Participant consent kit and legal review |
| P2-33 | Independent audio/transcript/embedding retention | **Pending** | Awaiting: Independent policies and cleanup |
| P2-34 | Export-all and delete-all | **Pending** | Awaiting: Account-wide operations |
| P2-35 | Explicit local-only mode UX | **Partial** | Awaiting: Complete privacy controls and verification |
| P2-36 | Search indexing foundation | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-37 | My Actions with reminders | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-38 | Default-on shared-GPU diarization | **Pending** | Awaiting: Accuracy measurement before default activation |
| P2-39 | Photos attached to recording | **Pending** | Awaiting: Photo attachment support |

### Phase 3 — 19 features

<text>Implemented: 6 · Partial: 8 · Pending: 3 · Deferred: 2</text>

| Feature ID | Feature | Status | Dependency / blocked on |
|---|---|---|---|
| P3-01 | Ask questions about one meeting | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P3-02 | Ask across permitted meetings | **Partial** | Awaiting: Full-library candidate coverage |
| P3-03 | Evidence-linked answers | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P3-04 | Click evidence to play source audio | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P3-05 | Abstain without sufficient evidence | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P3-06 | Save answers as notes/reports | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P3-07 | Reports from selected meetings | **Partial** | Awaiting: Android Ask > Report supports up to 20 synced/transcribed meetings, Overview/Decisions/Actions/Risks, optional focus, durable local-inference jobs, evidence citations with source playback, and save/copy/Markdown share. iOS report UI, live GPU validation and Compose UI automation remain |
| P3-08 | Semantic search | **Partial** | Awaiting: Local-worker E2E and full-library indexing |
| P3-09 | Hybrid lexical/vector retrieval | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P3-10 | Multilingual semantic retrieval | **Pending** | Awaiting: Multilingual embedding validation |
| P3-11 | Real-time meeting Q&A | **Deferred** | Deferred — Future capability. |
| P3-12 | Ask while recording | **Deferred** | Deferred — Future capability. |
| P3-13 | Detect unanswered questions | **Partial** | Awaiting: Android Ask > Analyze surfaces model-flagged unanswered questions with evidence for selected meetings; Ask responses also render returned unanswered questions. Real-meeting quality evaluation and live local-GPU validation remain |
| P3-14 | Contradiction detection | **Partial** | Awaiting: Android Ask > Analyze and Ask responses display model-flagged possible contradictions with cited evidence. This is not ingestion-time detection; deterministic API decision-conflict detection is tracked separately under P4-11. Quality evaluation remains |
| P3-15 | Retrieval permissions and isolation | **Partial** | Awaiting: Adversarial cross-user tests |
| P3-16 | Evaluation harness | **Partial** | Awaiting: Golden-meeting evaluation harness |
| P3-17 | Prompt versioning and output validation | **Partial** | Awaiting: Versioned regression framework |
| P3-18 | Interactive job priority | **Pending** | Awaiting: Phase 0 scheduler priority work |
| P3-19 | Optional cloud model | **Pending** | Awaiting: Explicit Phase 0 decision and consent model |

### Phase 4 — 26 features

<text>Implemented: 19 · Partial: 6 · Not implemented: 1</text>

| Feature ID | Feature | Status | Dependency / blocked on |
|---|---|---|---|
| P4-01 | Personal Executive Memory | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-02 | People Memory | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-03 | Customer and Account Memory | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-04 | Project Memory | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-05 | Relationship Graph | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-06 | Interaction Timeline | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-07 | Decision Ledger | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-08 | Decision ownership and approval | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-09 | Decision lifecycle | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-10 | Decision revision/reversal history | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-11 | Decision contradiction detection | **Partial** | Awaiting: Hosted Phase 4 schema migration is applied and catalog-verified. API conflict-candidate ingestion and review endpoints are implemented. Remaining: real-meeting precision/recall evaluation and Web review UI |
| P4-12 | Commitment Ledger | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-13 | Commitment owner, recipient and due date | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-14 | Commitment status and carry-forward | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-15 | Commitment closure verification | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-16 | Pending decision dashboard | **Partial** | Awaiting: Hosted schema migration is applied and catalog-verified. API dashboard endpoint exposes age buckets, stale flags, open conflicts and throughput. Remaining: Web dashboard UI and authenticated browser acceptance |
| P4-17 | Historical context retrieval | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-18 | Daily and weekly briefings | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-19 | Customer and account briefing | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-20 | Meeting preparation assistant | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-21 | Strategic priority tracking | **Partial** | Awaiting: Hosted schema migration is applied and catalog-verified. API priority lifecycle and append-only events are implemented. Remaining: Web UI and meeting-derived priority extraction/evaluation if required |
| P4-22 | Promise-to-delivery tracking | **Partial** | Awaiting: API promise-to-delivery endpoint reports on-time, late, overdue and dropped commitments, per-assignee and carry-forward depth. Remaining: real commitment-data validation and Web UI |
| P4-23 | Cross-meeting risk detection | **Partial** | Awaiting: API risk endpoint aggregates overdue commitments, repeated carry-forward, stale decisions, conflicts, priorities at risk and recurring risk observations. Remaining: real-meeting precision evaluation and Web UI |
| P4-24 | Commitment escalation suggestions | **Partial** | Awaiting: API suggestion-only escalation workflow supports generate, accept, dismiss and resolve; no external messages are sent. Hosted schema migration is applied. Remaining: Web UI, delivery-channel decision and approval-gated external delivery design |
| P4-25 | Memory correction, export and deletion | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-26 | Persistent speaker voiceprints | **Not implemented** | Awaiting: Separate opt-in, consent, deletion and legal review |

### Phase 5 — 22 features

<text>Implemented: 13 · Partial: 9</text>

| Feature ID | Feature | Status | Dependency / blocked on |
|---|---|---|---|
| P5-01 | Meeting Agent | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P5-02 | Executive Agent | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P5-03 | Account Agent | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P5-04 | Project Agent | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P5-05 | Decision Agent | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P5-06 | Commitment Agent | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P5-07 | Follow-up Agent | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P5-08 | Briefing Agent | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P5-09 | Research Agent | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P5-10 | Workflow and Escalation Agents | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P5-11 | My Actions dashboard | **Partial** | Awaiting: Android Workflow screen consumes My Actions summary, urgency-ordered commitments, workflow actions and pending approvals. Cross-client integration and live API acceptance remain |
| P5-12 | Due-date reminders and push notifications | **Partial** | Awaiting: Android adds notification list/dismiss, reminder-lead preferences, FCM token registration/rotation/unregister, messaging service and permission flow. Push remains inert until google-services.json and the API-side FCM HTTP v1 sender/credentials are configured |
| P5-13 | Calendar integration | **Partial** | Awaiting: Real Calendar OAuth integration |
| P5-14 | Email integration | **Partial** | Awaiting: Provider OAuth and approved email sending |
| P5-15 | Task manager integration | **Partial** | Awaiting: Working task/project provider adapters |
| P5-16 | CRM integration | **Partial** | Awaiting: One working CRM connector |
| P5-17 | Approved follow-up execution | **Partial** | Awaiting: Android adds expiry-aware approve/reject controls with optional reason; the server remains authoritative. Live API execution and approved external follow-up acceptance remain |
| P5-18 | Automatic commitment carry-forward | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P5-19 | ICS export and reminders | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P5-20 | Webhooks and external API | **Partial** | Awaiting: Real receiver delivery testing |
| P5-21 | MCP server | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P5-22 | Approval, audit and rollback | **Partial** | Awaiting: Android adds per-action audit trail, execution-attempt visibility and rollback proposals requiring a reason and idempotency key; rollback still requires approval. Actual rollback execution and failure-recovery acceptance remain |

### Phase 6 — 10 features

<text>Implemented: 7 · Partial: 3</text>

| Feature ID | Feature | Status | Dependency / blocked on |
|---|---|---|---|
| P6-01 | Optional recording location tagging | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P6-02 | Exact GPS or approximate locality | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P6-03 | Venue identification | **Partial** | Awaiting: Saved venue library and user-confirmed venue suggestions are implemented. Automatic reverse geocoding is intentionally absent; confirm manual-only scope or define an opt-in provider. API persistence is migrated; Android/Web/API main CI passed. Physical-device and integrated cross-platform venue acceptance remain open |
| P6-04 | Location map on meeting record | **Partial** | Awaiting: Tile-free map plot is implemented; external map handoff is shown only after disclosure. API persistence is migrated and Android/Web/API main CI passed. Visual/device and integrated authenticated cross-platform acceptance remain open |
| P6-05 | Start/end location snapshots | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P6-06 | Location-based meeting search/history | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P6-07 | Associate location with customer/project | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P6-08 | Location-aware briefing and conference/offsite mode | **Partial** | Awaiting: Conference/offsite event mode and per-day briefing are implemented. API persistence is migrated and Android/Web/API main CI passed. Complete time-zone, authenticated live workflow and physical-device cross-platform acceptance |
| P6-09 | Travel meeting timeline | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P6-10 | Export and delete location metadata independently | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |


## ZIP feature-level reconciliation (1 Dec 2026)

The consolidated ZIP's feature work is now visible in the canonical CSV across 23 IDs:

- **Phase 1:** P1-32 — Android unavailable-speaker notice added; Partial pending Web/iOS parity.
- **Phase 2:** P2-02/P2-03 — filter logic added, UI/facets remain; P2-04/P2-05 — silence detection and waveform implemented (status moved to Implemented, device/UI acceptance remains); P2-06/P2-08 — non-destructive trim and WAV range export added, server/highlight gaps remain.
- **Phase 3:** P3-07 — Android selected-meeting report workflow added; P3-13/P3-14 — Android Analyze/Ask surfaces model-flagged unanswered questions and possible contradictions. Live GPU/quality validation and iOS report UI remain.
- **Phase 4:** P4-11/P4-16/P4-21/P4-22/P4-23/P4-24 — API decision-conflict, dashboard, priorities, promise-to-delivery, risk and escalation capabilities added; Web UI and real-data evaluation remain. The merged API branch's implementation-status document records a 62-migration local Postgres/PostgREST shim passing 37 SQL and 33 API E2E checks; hosted schema migrations are now applied and catalog-verified; application-level workflow validation remains outstanding.
- **Phase 5:** P5-11/P5-12/P5-17/P5-22 — Android My Actions, notification/push registration, approval and audit/rollback client workflows added; live API, Firebase sender/configuration and actual rollback/delivery remain.
- **Phase 6:** P6-03/P6-04/P6-08 — saved venues, tile-free map and conference/offsite event briefing work added across Android/API/Web; physical-device and integrated acceptance remain.

Status changes from the prior inventory: P2-04 and P2-05 moved Partial → Implemented; P1-32 moved Unverified → Partial. Other affected rows remain Partial with the ZIP's specific remaining work captured in the canonical CSV. The original consolidated bundle contained no iOS patch; a separate native iOS implementation is now maintained in `meeting-intelligence-ios`.


## Consolidated handover integration status

The consolidated Android and Web Phase 6 implementations are merged into their respective `main` branches. Android PR and main CI passed (main run 46657419282); self-hosted emulator/physical-device acceptance remains outstanding. Web main CI passed (run 46660065873). API PR #4 promoted the consolidated Phase 0–6 platform to `main` at merge commit `6ab6d1ed9c866e03a0ec6dc4db9a8d85e8141cb2`; API PR #5 then corrected browser CI to clone `meeting-intelligence-web` `main` and install Chromium without unnecessary apt dependencies, merging at `c182ea47ee3e5fddec9adaf82e87d250fb202f8f`. API PR #5 CI run 46679135977 passed all four configured jobs, including quality/tests, local Supabase Phase 0 security, Phase 6 location/venue/event acceptance, and browser acceptance against the consolidated Web repo (3 passed; 2 authenticated tests skipped pending dedicated E2E credentials). API main CI for the PR #5 merge completed successfully (run 46679536080; all four jobs passed). The native iOS Phase 0–6 client was promoted through iOS PR #1 at merge commit `3af19dee6d89a85aae9196a7dd83ec1ca87b5fb0`; the same source commit previously passed Swift syntax, Info.plist and simulator build validation, and the subsequent iOS main push CI run 46691570760 passed its build job; physical-device acceptance remains open. The API `main` retains `vercel.json` with automatic Git deployments disabled. Hosted migrations are applied and catalog-verified; authenticated browser E2E with dedicated credentials, hosted application-workflow validation, and physical-device acceptance remain outstanding.

The API Phase 0, Phase 5 and Phase 6 histories have been reconciled and promoted to API `main` through PR #4; PR #5 corrected the browser acceptance source and Chromium installation path. The two Android shared-upload diagnostics commits were verified to contain identical patches, and their resulting implementation is present on `main`; obsolete branch deletion remains pending because the available GitHub connection does not expose a branch-delete operation. iOS Phase 0–6 is now also merged to iOS `main` through PR #1. The central tracker in this repository remains authoritative. Feature statuses remain evidence-based; merged code alone does not change Partial to Implemented. No Vercel deployment is part of this work.

See [tracker definitions and source lineage](README.md) for PRs, merge commits, detailed validation evidence and remaining gaps. Feature statuses remain evidence-based; merged code alone does not change Partial to Implemented.

## Features requiring follow-through

### Phase 0

- **P0-01 — Android live transcription V1:** Partial
- **P0-02 — Live-chunk backend E2E:** Partial
- **P0-03 — Migrations, RLS and storage policies:** Partial
- **P0-04 — Offline recording and upload recovery:** Partial
- **P0-05 — GPU worker processing and recovery:** Partial
- **P0-06 — Production API configuration:** Partial
- **P0-07 — PC/GPU agent online-offline status:** Partial
- **P0-08 — Processing progress and job visibility:** Partial
- **P0-09 — Structured error reporting:** Partial
- **P0-11 — iOS and Web integration verification:** Partial
- **P0-12 — Crash reporting and recording recovery:** Partial
- **P0-13 — Document processing data flows:** Partial
- **P0-14 — Privacy copy matches processing:** Partial
- **P0-15 — Feature flags and release configuration:** Partial
- **P0-17 — Documentation matches code:** Implemented after correcting Android README API-host wording, Web .env.example preview API URL, and API contract retention/M2 branch statements; cross-repository config, migration and native-build evidence was reconciled.
- **P0-18 — Scheduler v2 and VRAM measurement:** Partial
- **P0-19 — Server-side live-chunk retention:** Partial
- **P0-20 — Golden-meeting evaluation set:** Partial
- **P0-21 — Parity scorecard baseline:** Partial
- **P0-22 — Port hardening fixes to iOS:** Partial

### Phase 1

- **P1-03 — Offline recording and reliable upload/sync:** Partial
- **P1-07 — Multilingual transcription and language detection:** Partial
- **P1-08 — Speaker diarisation:** Partial
- **P1-16 — Timestamp-linked notes:** Partial
- **P1-17 — Full audio playback:** Partial
- **P1-21 — Rename and delete meeting:** Partial
- **P1-27 — Optional cloud processing with consent:** Partial
- **P1-28 — Authentication, isolation, encryption and RLS:** Partial
- **P1-29 — Retention and live-chunk cleanup:** Pending
- **P1-32 — Speakers unavailable message:** Partial
- **P1-35 — Split MainActivity into per-screen files:** Pending

### Phase 2

- **P2-02 — Topic, participant, customer and project search:** Partial
- **P2-03 — Date, speaker and meeting filters:** Partial
- **P2-06 — Trim recording and audio highlights:** Partial
- **P2-08 — Audio export and shareable clips:** Partial
- **P2-10 — Rename and correct speaker labels:** Partial
- **P2-13 — Alternative ASR adapters:** Partial
- **P2-14 — Transcript translation:** Pending
- **P2-15 — Word-level timestamps and confidence:** Partial
- **P2-16 — Noise reduction and audio-quality checks:** Pending
- **P2-17 — Bookmarks and timestamped highlights:** Partial
- **P2-18 — Human text notes during recording:** Partial
- **P2-21 — User-created templates:** Partial
- **P2-22 — Template auto-detection with override:** Pending
- **P2-27 — Completion and failure notifications:** Partial
- **P2-29 — Tone and language selection:** Partial
- **P2-31 — Privacy centre and data-flow view:** Pending
- **P2-32 — Consent kit and participant notification:** Partial
- **P2-33 — Independent audio/transcript/embedding retention:** Pending
- **P2-34 — Export-all and delete-all:** Pending
- **P2-35 — Explicit local-only mode UX:** Partial
- **P2-38 — Default-on shared-GPU diarization:** Pending
- **P2-39 — Photos attached to recording:** Pending

### Phase 3

- **P3-02 — Ask across permitted meetings:** Partial
- **P3-07 — Reports from selected meetings:** Partial
- **P3-08 — Semantic search:** Partial
- **P3-10 — Multilingual semantic retrieval:** Pending
- **P3-11 — Real-time meeting Q&A:** Deferred
- **P3-12 — Ask while recording:** Deferred
- **P3-13 — Detect unanswered questions:** Partial
- **P3-14 — Contradiction detection:** Partial
- **P3-15 — Retrieval permissions and isolation:** Partial
- **P3-16 — Evaluation harness:** Partial
- **P3-17 — Prompt versioning and output validation:** Partial
- **P3-18 — Interactive job priority:** Pending
- **P3-19 — Optional cloud model:** Pending

### Phase 4

- **P4-11 — Decision contradiction detection:** Partial
- **P4-16 — Pending decision dashboard:** Partial
- **P4-21 — Strategic priority tracking:** Partial
- **P4-22 — Promise-to-delivery tracking:** Partial
- **P4-23 — Cross-meeting risk detection:** Partial
- **P4-24 — Commitment escalation suggestions:** Partial
- **P4-26 — Persistent speaker voiceprints:** Not implemented

### Phase 5

- **P5-11 — My Actions dashboard:** Partial
- **P5-12 — Due-date reminders and push notifications:** Partial
- **P5-13 — Calendar integration:** Partial
- **P5-14 — Email integration:** Partial
- **P5-15 — Task manager integration:** Partial
- **P5-16 — CRM integration:** Partial
- **P5-17 — Approved follow-up execution:** Partial
- **P5-20 — Webhooks and external API:** Partial
- **P5-22 — Approval, audit and rollback:** Partial

### Phase 6

- **P6-03 — Venue identification:** Partial
- **P6-04 — Location map on meeting record:** Partial
- **P6-08 — Location-aware briefing and conference/offsite mode:** Partial

## Interpretation

- **Implemented** is an implementation assessment, not an acceptance or release sign-off.
- **Partial**, **Pending**, **Deferred**, **Unverified** and **Not implemented** remain visible as distinct states.
- Use the canonical CSV for full acceptance gaps, repository/layer, test references, execution status and priority.

## Feature audit update (1 Dec 2026)

The 23 consolidated feature IDs were initially audited on the merged Android/API/Web Phase 6 branches and are now integrated into platform main branches. No additional Partial rows were promoted: P1-32, P2-02/03/06/08, P3-07/13/14, P4-11/16/21/22/23/24, P5-11/12/17/22 and P6-03/04/08 remain Partial for their documented parity, UI, provider configuration, live inference, real-data, device or integrated acceptance gaps. P2-04 and P2-05 remain Implemented (implementation present; device/UI acceptance still open). P4 local shim documentation records 37 SQL + 33 API E2E checks; hosted migrations are now applied and catalog-verified, while Web UI and real-meeting evaluation remain open. Android main CI passed; emulator acceptance remains outstanding. See the feature-by-feature audit in README.md and row-level evidence in master-feature-inventory.csv.


## Acceptance follow-through update — refreshed 1 Dec 2026

- **API main:** PR #4 promoted Phase 0–6 to main; PR #5 corrected the browser acceptance source checkout. Main commit `c182ea47ee3e5fddec9adaf82e87d250fb202f8f`; CI run [46679536080](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/46679536080) completed successfully with all four jobs green: quality/tests, Web browser functional acceptance, local Supabase Phase 0 security, and local Supabase Phase 6 location/venue acceptance.
- **Android main:** Phase 0–6 is merged to main at `41a10f3d8f9e244771833455b0cfaf6c2683fc0a`. CI run [46657419282](https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/46657419282) passed unit tests, lint, debug APK assembly and 16 KB alignment. Physical-device/emulator acceptance remains outstanding.
- **Web main:** Phase 0–6 is merged to main at `4c9d5a74f6ec59f4c1623ac9c67f5f971f09c97b`. CI run [46660065873](https://github.com/SaurabhT2/meeting-intelligence-web/actions/runs/46660065873) passed lint, TypeScript, production build and Playwright browser acceptance.
- **iOS main:** Phase 0–6 is merged to main at `3af19dee6d89a85aae9196a7dd83ec1ca87b5fb0`. Post-merge run [46691570760](https://github.com/SaurabhT2/meeting-intelligence-ios/actions/runs/46691570760) completed successfully with the build job passing; physical-device acceptance remains open.
- **Authenticated browser acceptance:** API browser acceptance reported 3 passed and 2 skipped. The skipped Executive Memory and Commitment Ledger tests require dedicated E2E credentials that are not configured in CI; they are not passes.
- **Hosted Whisper migrations:** four additive migrations were applied successfully and catalog-verified on 1 Dec 2026: Phase 6 venues/events, Phase 5 approval payload hash binding, Phase 4 partial feature closure, and Phase 0 final-transcript marker. The seven new tables have RLS enabled and owner-scoped read policies; anon SELECT is absent. The detailed migration versions and advisor findings are in the section below.
- **Physical-device and real-meeting acceptance:** Android/iPhone install, record, upload and recovery on physical devices, plus a complete authenticated real-meeting multi-platform E2E, remain unverified. Hosted CI does not substitute for these acceptance gates.
- **Branch inventory:** API, Web, Android and central tracker repositories each have only `main`. iOS has `main` plus six feature branches awaiting separate comparison/cleanup. No Vercel deployment was triggered.

## Hosted Whisper migration execution (1 Dec 2026)

Approved by the user and applied successfully to Supabase project `nxkooahxizfbqgrsnvjd` (Whisper). All four outstanding additive migrations completed successfully and were recorded in hosted migration history:

- `p6_venues_events` — migration history version `20261201153626`
- `p5_approval_payload_hash_binding` — `20261201153629`
- `p4_partial_feature_closure` — `20261201153632`
- `p0_19_final_transcript_marker` — `20261201153636`

Post-apply catalog verification confirmed the expected 7 tables, 3 columns, and 3 functions exist. The 7 new tables all have RLS enabled, exactly one owner-scoped read policy each, no anon SELECT privilege, authenticated SELECT, and service-role INSERT privilege. The approval hash constraint/function migration and final-transcript marker objects are present. No application data was written or changed by these migrations.

Post-migration Supabase security advisor still reports leaked-password protection disabled and four RLS-enabled service-only tables without policies; their anon/authenticated table grants are absent, so they remain inaccessible to those roles. Performance advisor now reports 25 unindexed foreign keys (up from 22 before the migrations), including three introduced by the new migrations: `live_sessions.final_transcript_id`, `memory_decision_conflicts.decision_a_id`, and `memory_priority_events.priority_id`. These should receive covering indexes in a follow-up migration before production sign-off. The health advisor reports no issues.

iOS post-merge CI run 46691570760 completed successfully with its build job passing; physical-device acceptance remains open. No Vercel deployment was triggered.


## Delivery-stage audit update — 1 Dec 2026

All **26 Partial features in Phases 3–6** now have individual development, merge, automated-test, deployment, acceptance and next-action assessments in the canonical `partial-feature-delivery-status.csv`. Test-execution evidence was refreshed in `master-feature-inventory.csv`. P0-13 and P0-17 were promoted from Partial to Implemented after the data-flow map and cross-repository documentation/config audit were reconciled with current main code and relevant CI evidence. The canonical inventory now has 92 Implemented and 65 Partial features; the total remains 173. P0-09 structured-error parsing and P1-32 unavailable-speaker notices are implemented across Android, Web and iOS; physical-device/browser acceptance remains a separate gate.

| Phase | Partial features audited | Main findings |
|---|---:|---|
| Phase 3 | 8/8 | Bounded cross-meeting retrieval and local semantic search exist; full-library indexing, quality harness and adversarial isolation acceptance remain. Android report/analyze UI exists; iOS report UI remains open. |
| Phase 4 | 6/6 | Decision conflict, dashboard, priority, promise, risk and escalation APIs exist; dedicated Web review/analytics surfaces and real-data quality evaluation remain. |
| Phase 5 | 9/9 | My Actions, notifications, internal approval workflow and signed webhook infrastructure exist. Calendar/email/task/CRM provider entries are placeholders; FCM sender and external follow-up execution remain open. |
| Phase 6 | 3/3 | Venue/event persistence and Android/Web map/briefing flows exist. iOS venue/map/event parity and physical-device/timezone acceptance remain. |

### Verified main CI at audit time

- API run [46691560843](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/46691560843): all four configured jobs passed.
- Android run [46657419282](https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/46657419282): build passed; emulator acceptance skipped.
- Web run [46660065873](https://github.com/SaurabhT2/meeting-intelligence-web/actions/runs/46660065873): lint, typecheck, production build and Playwright passed.
- iOS run [46691570760](https://github.com/SaurabhT2/meeting-intelligence-ios/actions/runs/46691570760): post-merge build passed; physical-device acceptance remains open.

No application production deployment is claimed, and no Vercel deployment was triggered.
