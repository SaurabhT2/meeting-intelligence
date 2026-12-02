# Phase-wise feature status

Source: canonical [master feature inventory](master-feature-inventory.csv), 173 feature rows. This dashboard is regenerated from that CSV; update the canonical inventory first, then regenerate this derived view.

| Phase | Total | Implemented | Partial | Pending | Deferred | Unverified | Not implemented |
|---|---:|---:|---:|---:|---:|---:|---:|
| Phase 0 | 22 | 6 | 16 | 0 | 0 | 0 | 0 |
| Phase 1 | 35 | 25 | 8 | 2 | 0 | 0 | 0 |
| Phase 2 | 39 | 25 | 6 | 8 | 0 | 0 | 0 |
| Phase 3 | 19 | 7 | 7 | 3 | 2 | 0 | 0 |
| Phase 4 | 26 | 25 | 0 | 0 | 0 | 0 | 1 |
| Phase 5 | 22 | 13 | 9 | 0 | 0 | 0 | 0 |
| Phase 6 | 10 | 7 | 3 | 0 | 0 | 0 | 0 |
| **Total** | **173** | **108** | **49** | **13** | **2** | **0** | **1** |

## Wave 1 execution update (2 Dec 2026; P0-03 and P0-15 excluded)

This is the current implementation sprint, distinct from the original fixed 69-feature wave allocation above. Feature status remains **Partial** until implementation, merge and the required acceptance gates are complete.

| Feature | Current execution status | Evidence / next gate |
|---|---|---|
| P0-19 | In progress — marker migration/RPC and fail-closed retention gate exist, but the final transcript lifecycle is not connected. Android LiveStreamer closes the live session independently; API offline sync returns both meeting_id and transcript_id, but Android currently reads only meeting_id. The local transcript store also has no live_session_id field. | Implement durable live_session_id association through local transcript persistence/sync, return transcript_id from sync, then invoke an owner-validated API marker endpoint. Add retry/idempotency tests; keep cleanup disabled until end-to-end acceptance passes. |
| P0-14 | iOS transcript-to-notes confirmation merged (PR #11; commit `af80f14`); pre-merge iOS CI run `46856091495` passed. | Audit iOS upload consent and refresh Android/Web source/CI evidence; approve retention wording after P0-19. Feature remains Partial. |
| P1-28 | Not started in this sprint. | Add adversarial authentication, isolation, encryption and RLS verification. |
| P3-15 | Per-meeting Q&A owner-isolation regression merged (API PR #17; commit `7d5fd0c`); corrected-head CI run `46857092302` passed all four jobs. | Extend coverage to vector chunks, assistant jobs, saved answers and citations; verify post-merge CI before full acceptance. Feature remains Partial. |
| P0-06 | Source-level configuration audit completed: Android, Web and iOS API/Supabase endpoints align; API defaults remain fail-closed; Vercel Git deployments remain disabled. | Production API health/deployment and signed Android/iOS release-client smoke tests remain unverified; feature stays Partial. |
| P5-20 | Implementation and local CI accepted; external endpoint acceptance pending. | Run controlled public HTTPS receiver test with approved synthetic event. |
| P6-03 / P6-04 / P6-08 | Feature implementation present; integrated acceptance pending. | Complete authenticated cross-platform, time-zone and physical-device acceptance. |

P0-03 and P0-15 are intentionally excluded from this implementation sprint and remain separately tracked as acceptance/integration items.

## Wave 2 delivery snapshot (2 Dec 2026)

**All 15 Wave 2 feature slices are accepted for implementation and configured CI:** P2-02, P2-03, P2-06, P2-08, P2-10, P2-17, P2-18, P2-21, P3-17, P4-11, P4-16, P4-21, P4-22, P4-23 and P4-24. No Wave 2 feature remains active or not started. Live device/runtime validation and release remain separately tracked. See [wave-2-execution-status.md](wave-2-execution-status.md) for feature-level status and [partial-feature-delivery-status.csv](partial-feature-delivery-status.csv) for development, merge, tests, deployment and acceptance stages.

## Four-wave allocation — original 69-feature plan

The original execution allocation is a fixed baseline: Wave 1 (15), Wave 2 (16), Wave 3 (18) and Wave 4 (20), for 69 features. **Cell format: Completed / Remaining.** Completed means the canonical feature status is Implemented; Remaining means it is not yet Implemented (Partial, Pending, Deferred or Not implemented). The **Remaining** column is the live outstanding count and must decrease as features move to Implemented. The original allocation is retained only for traceability. Counts below are recalculated from the current 2 Dec 2026 master inventory.

**Overall: 20 completed; 49 remaining out of the original 69.**

| Wave | Phase 0 | Phase 1 | Phase 2 | Phase 3 | Phase 4 | Phase 5 | Phase 6 | Original allocation | Completed | Remaining |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Wave 1 | 4 / 8 | 1 / 1 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 1 | 0 / 0 | 15 | 5 | **10** |
| Wave 2 | 0 / 7 | 0 / 2 | 6 / 1 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 16 | 6 | **10** |
| Wave 3 | 0 / 0 | 0 / 4 | 2 / 4 | 1 / 7 | 0 / 0 | 0 / 0 | 0 / 0 | 18 | 3 | **15** |
| Wave 4 | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 0 | 6 / 0 | 0 / 8 | 0 / 3 | 20 | 6 | **14** |
| **Total** | **4 / 16** | **1 / 8** | **8 / 6** | **1 / 7** | **6 / 0** | **0 / 9** | **0 / 3** | **69** | **20** | **49** |

**Reconciliation note:** The original Wave 2 allocation has 16 features; six are now Implemented and ten remain. The separate Wave 2 fast-track execution stream contains 15 features and is complete (15/15 implementation slices accepted): six belong to original Wave 2, three were pulled forward from original Wave 3 and six from original Wave 4. Therefore, the 15/15 fast-track result must not be mistaken for 15 completed features in the original Wave 2 allocation. The original allocation is retained in the master inventory's `Wave / priority` column; fast-track execution details remain in `wave-2-execution-status.md`.

### Original feature IDs by wave

- **Wave 1 (15):** P0-03, P5-20, P0-17, P0-13, P0-21, P1-32, P0-11, P0-22, P0-01, P0-12, P0-04, P1-03, P0-07, P0-09, P0-15.
- **Wave 2 (16):** P0-08, P1-16, P2-17, P2-10, P2-02, P2-03, P2-21, P2-15, P2-18, P0-14, P0-06, P0-19, P0-20, P0-05, P0-18, P1-28.
- **Wave 3 (18):** P1-07, P1-08, P1-17, P1-21, P2-06, P2-08, P2-13, P2-29, P2-32, P2-35, P3-17, P3-15, P3-16, P3-13, P3-14, P3-07, P3-02, P3-08.
- **Wave 4 (20):** P4-16, P4-11, P4-21, P4-22, P4-23, P5-11, P5-12, P5-13, P5-14, P5-15, P5-16, P5-17, P5-22, P4-24, P6-03, P6-04, P6-08, P1-27, P2-27, P0-02.

## Feature-level status by phase — canonical 173-feature inventory

Every feature row below is sourced from `master-feature-inventory.csv`. Dependencies are taken from the canonical inventory. A merged implementation remains distinct from real-data, physical-device, operational and release acceptance.

**Legend:** Implemented · Partial · Pending · Deferred · Unverified · Not implemented

### Phase 0 — 22 features

<text>Implemented: 5 · Partial: 17</text>

| Feature ID | Feature | Status | Dependency / blocked on |
|---|---|---|---|
| P0-01 | Android live transcription V1 | **Partial** | Awaiting: Multi-device and supported-Android-version acceptance; final release gates |
| P0-02 | Live-chunk backend E2E | **Partial** | Awaiting: Run scripts/accept_live_chunk_pipeline.py with consent-cleared speech audio, an authenticated test user and the local GPU worker; verify session closure, detected language, every chunk terminal/succeeded with non-empty text, then verify Android live/final transcript. Chunk-window logic and index-contiguity checks are covered by committed tests; the E2E script now rejects HTTP 409 duplicate uploads/rows rather than counting them as successful, with explicit status-contract tests |
| P0-03 | Migrations, RLS and storage policies | **Partial** | Await completion of isolated local Supabase two-hour soak; verify expired token rejected and synthetic object cleanup passes. No hosted Supabase URL. |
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
| P0-14 | Privacy copy matches processing | **Partial** | iOS PR #11 adds an explicit confirmation before transcript-to-notes generation/regeneration; iOS build passed. Upload confirmation, Android/Web source/CI refresh, approved retention wording and P0-19 enforcement acceptance remain open. See [P0-14 disclosure matrix](p0-14-privacy-disclosure-matrix.md). |
| P0-15 | Feature flags and release configuration | **Partial** | Await all API PR #9 CI jobs and merge plus iOS PR #5 successful Xcode build/merge; then cross-client runtime flag and direct API bypass acceptance. |
| P0-16 | Record Phase 0 decisions | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P0-17 | Documentation matches code | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P0-18 | Scheduler v2 and VRAM measurement | **Partial** | Awaiting: GPU semaphore, strict priority and measured VRAM contention controls |
| P0-19 | Server-side live-chunk retention | **Partial** | Awaiting: The final-transcript marker migration is applied to hosted Whisper and its owner-validated FK/timestamp plus service-role-only idempotent marker RPC are catalog-verified. Retention requires a closed session, a non-null marker older than 24 hours and all chunks terminal; missing markers fail closed. Wire the marker RPC into final-transcript completion and keep cleanup disabled until the full retention gate passes |
| P0-20 | Golden-meeting evaluation set | **Partial** | Awaiting: Ten synthetic text-only fixtures exist; add consent-cleared/synthetic audio and approve languages plus human-review annotations before ASR-quality gates |
| P0-21 | Parity scorecard baseline | **Implemented** | Owner-approved scoring standard and first 173-feature × Android/Web/iOS evidence matrix are committed in the parity-scorecard baseline files. Overall scorecard is Red under the automatic P0-03 security and P0-14 privacy override; close those gates and enrich feature-level evidence under their own IDs. |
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

<text>Implemented: 25 · Partial: 6 · Pending: 8</text>

| Feature ID | Feature | Status | Dependency / blocked on |
|---|---|---|---|
| P2-01 | Global meeting search | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-02 | Topic, participant, customer and project search | **Implemented** | Owner-confirmed person/account/project/topic entities drive filters; suggested/rejected observations are excluded. API, Android, Web and iOS parity merged and CI accepted. No hosted migration or app deployment. |
| P2-03 | Date, speaker and meeting filters | **Implemented** | Android timezone-aware date/speaker/meeting filters plus Web/iOS search parity are merged; Android date-boundary unit tests and Web authenticated Playwright passed. Emulator/device acceptance was skipped; no deployment. |
| P2-04 | Playback speed and skip silence | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-05 | Speaker navigation and waveform | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-06 | Trim recording and audio highlights | **Implemented** | API #14, Android #8, Web #22 and iOS #7 merged. Named clip create/list/export/share/delete is available across clients; source audio remains unchanged. Android emulator was skipped; physical-device validation remains a release follow-up. No hosted migration or app deployment. |
| P2-07 | Folders, tags and categories | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-08 | Audio export and shareable clips | **Implemented** | API #14, Android #8, Web #22 and iOS #7 merged. Owner-scoped WAV/M4A objects, upload verification, deletion and 15-minute signed links are covered by automated acceptance. No Vercel deployment or hosted Supabase migration. |
| P2-09 | Editable transcript | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-10 | Rename and correct speaker labels | **Implemented** | None for code implementation; hosted Supabase migration and application release remain separate |
| P2-11 | Custom vocabulary and jargon | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-12 | Language-specific model selection | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-13 | Alternative ASR adapters | **Partial** | Awaiting: Additional ASR providers |
| P2-14 | Transcript translation | **Pending** | Awaiting: Translation pipeline and UX |
| P2-15 | Word-level timestamps and confidence | **Partial** | Awaiting: Word-level UI and confidence benchmarks |
| P2-16 | Noise reduction and audio-quality checks | **Pending** | Awaiting: Audio enhancement and quality analysis |
| P2-17 | Bookmarks and timestamped highlights | **Implemented** | API, Android, Web and iOS bookmark create/list/delete plus timestamped source-audio navigation merged. API 522-test suite, Android unit/lint/APK/alignment, Web authenticated Playwright and iOS simulator build passed. Physical-device source-audio validation remains a release gate; Android emulator CI job was skipped. |
| P2-18 | Human text notes during recording | **Implemented** | Timestamped note capture during active Android/iOS recording and Web browser recording is merged; local/job persistence and sync after meeting creation are implemented. API 522-test suite, Android unit/lint/APK/alignment, Web authenticated Playwright and iOS simulator build passed. Real microphone/pause-resume/recovery runtime validation remains a release gate; Android emulator CI job was skipped. |
| P2-19 | Built-in summary templates | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-20 | Multiple summaries per recording | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-21 | User-created templates | **Implemented** | None for implementation/CRUD acceptance. P2-02/03 participant metadata and cross-client filters are separate feature rows and are not prerequisites for custom template CRUD. |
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

<text>Implemented: 7 · Partial: 7 · Pending: 3 · Deferred: 2</text>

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
| P3-17 | Prompt versioning and output validation | **Implemented** | None for implementation slice; future prompt changes require comparison against a reviewed golden-meeting evaluation set. |
| P3-18 | Interactive job priority | **Pending** | Awaiting: Phase 0 scheduler priority work |
| P3-19 | Optional cloud model | **Pending** | Awaiting: Explicit Phase 0 decision and consent model |

### Phase 4 — 26 features

<text>Implemented: 25 · Not implemented: 1</text>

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
| P4-11 | Decision contradiction detection | **Implemented** | None for implementation/review UI slice; precision/recall evaluation on reviewed real-meeting labeled pairs remains a quality evaluation gate. |
| P4-12 | Commitment Ledger | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-13 | Commitment owner, recipient and due date | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-14 | Commitment status and carry-forward | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-15 | Commitment closure verification | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-16 | Pending decision dashboard | **Implemented** | None for the merged Web implementation slice; real meeting-data accuracy review and release/runtime acceptance remain separate. |
| P4-17 | Historical context retrieval | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-18 | Daily and weekly briefings | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-19 | Customer and account briefing | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-20 | Meeting preparation assistant | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P4-21 | Strategic priority tracking | **Implemented** | None for the merged Web implementation slice; real meeting-data accuracy review and release/runtime acceptance remain separate. |
| P4-22 | Promise-to-delivery tracking | **Implemented** | Web, API |
| P4-23 | Cross-meeting risk detection | **Implemented** | API, Web |
| P4-24 | Commitment escalation suggestions | **Implemented** | API, Web |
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
| P5-20 | Webhooks and external API | **Partial** | Await a controlled public HTTPS receiver endpoint and approved synthetic test event for end-to-end production DNS/TLS/signature/idempotency/retry validation. |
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

## Interpretation

- **Implemented** is an implementation assessment, not a blanket production release sign-off.
- **Partial**, **Pending**, **Deferred**, **Unverified** and **Not implemented** remain distinct states.
- Wave 2 feature stages (development, merge, automated testing, deployment, acceptance and next action) are in [partial-feature-delivery-status.csv](partial-feature-delivery-status.csv).
- The [Wave 2 execution tracker](wave-2-execution-status.md) records active work, merge commits and blockers.
- No Vercel deployment or preview deployment was triggered as part of the Wave 2 work.
