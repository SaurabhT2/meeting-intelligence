# Phase-wise feature status

**Generated view — read-only.** Source of truth: [Master Engineering Tracker](master-engineering-tracker.csv), 173 feature rows. Update the CSV first and regenerate this dashboard; do not edit feature status here. Reconciled against the five implementation repositories plus the central documentation repository (six repositories total), all on `main`, on 5 Dec 2026. See [platform repository and feature dependency map](platform-repository-dependency-map.md). The CSV retains 173 feature rows and now includes inferred primary implementation repository, dependency repositories and a conservative end-to-end verification status. This dashboard is derived from that CSV; update the canonical inventory first, then regenerate this view.

| Phase | Total | Implemented | Partial | Pending | Deferred | Unverified | Not implemented |
|---|---:|---:|---:|---:|---:|---:|---:|
| Phase 0 | 22 | 9 | 13 | 0 | 0 | 0 | 0 |
| Phase 1 | 35 | 25 | 10 | 0 | 0 | 0 | 0 |
| Phase 2 | 39 | 26 | 6 | 7 | 0 | 0 | 0 |
| Phase 3 | 19 | 8 | 7 | 2 | 2 | 0 | 0 |
| Phase 4 | 26 | 25 | 0 | 0 | 0 | 0 | 1 |
| Phase 5 | 22 | 13 | 9 | 0 | 0 | 0 | 0 |
| Phase 6 | 10 | 7 | 3 | 0 | 0 | 0 | 0 |
| **Total** | **173** | **113** | **48** | **9** | **2** | **0** | **1** |

## Wave 1 closure update (3 Dec 2026)

The original fixed Wave 1 allocation contains 15 features. **Seven are now Implemented and eight remain Partial.** This closure effort includes the previously excluded P0-03 and P0-15; both are now implemented, with optional authenticated runtime smoke checks retained as release verification.

| Feature | Current status | Evidence / remaining gate |
|---|---|---|
| P0-03 | Implemented | API PR #7 merged as `24eaae9`; two-hour local Supabase signed-upload expiry acceptance run `46842448160` passed all five jobs, including expired-token rejection and synthetic-object cleanup. |
| P0-15 | Implemented | API fail-closed enforcement, Android/Web wiring and iOS PR #12 (`f6e8c1d`) are merged. API direct-bypass tests and iOS build run `46865712078` passed. Authenticated runtime flag-flip smoke is optional release verification. |
| P0-01 | Partial | Android live capture and chunk pipeline are implemented; unit/build CI passes. Multi-device and supported-Android-version acceptance remain. |
| P0-04 / P1-03 | Partial | Offline sync preserves pending transcripts and retries transient failures. Android PR #17 is merged as `9fefcc2`; main hosted build run `46868137068` passed and trusted emulator acceptance remains queued. Physical process-death, content-URI and retry-exhaustion acceptance remain. |
| P0-07 | Partial | API PR #20 merged as `5a9d8d4`; CI run `47082996800` passed Ruff, 539 pytest tests, browser acceptance and local Supabase Phase 0/P6 acceptance. New regression covers immediate startup, periodic and graceful-shutdown heartbeats. Live Whisper query returned zero heartbeat rows; owner-controlled GPU worker and approved reachable API remain required for runtime acceptance. |
| P0-11 | Partial | Web main CI `46865456461` passed lint/typecheck/build/Playwright; iOS main CI `46891269015` passed Xcode build. Authenticated two-user API/browser acceptance and physical iPhone integration remain. |
| P0-12 | Partial | Local recovery markers and JVM tests exist; force-stop/process-crash and interrupted MediaRecorder recovery need device acceptance. |
| P0-22 | Partial | iOS PR #14 merged as `b7d6e9d`; CI `47083769459` passed Swift syntax, Info.plist validation, the new security invariant guard and Xcode Simulator build. Physical iPhone recovery/security and cross-platform parity remain. |
| P0-09 / P0-13 / P0-17 / P0-21 / P1-32 | Implemented | Existing implementation and evidence retained in the canonical inventory. |
| P5-20 | Partial | DNS-pinned HTTPS webhook implementation and local TLS/HMAC/idempotency/SSRF/retry tests are merged; API main CI `46865840329` passed. Public DNS/TLS delivery acceptance requires a user-approved receiver URL and synthetic event. |

Supporting cross-wave closures completed during this effort:

| Feature | Status | Evidence / remaining gate |
|---|---|---|
| P0-14 | Implemented | iOS upload/manual/automatic-notes disclosures, Android upload/live-chunk/notes disclosures and Web upload/notes disclosures are present. iOS PR #13 merged as `d53b520`; CI passed. Retention copy remains configuration-dependent. |
| P0-19 | Partial | API PR #18 (`a0ebe91`) and Android PR #13 (`184c311`) are merged; API and Android CI passed. Marker retry is implemented; 24-hour retention and production runtime acceptance remain. Cleanup stays disabled. |
| P1-28 | Partial | Live Supabase audit: 55/55 public tables RLS-enabled, private audio bucket, no direct anon SELECT grants; Auth leaked-password protection is disabled. See [P1-28 security assessment](p1-28-security-assessment.md). |
| P3-15 | Implemented | API PR #17 and PR #19 merged; cross-owner Q&A, assistant-job, vector-chunk and saved-answer tests passed API CI run `46865437591`. |
| P0-06 | Partial | Source configuration aligns, but Vercel production projects show only CANCELED deployments; production health and signed release-client acceptance are blocked. |
| P6-03 / P6-04 / P6-08 | Partial | Core implementation is now merged across Android, iOS, Web and API. API CI `47276871265` passed 542 pytest tests and local Supabase P6 acceptance; API main CI `47277471412`, iOS main CI `47277433824`, Android PR CI `47277022459` and Web CI `47279032710` passed their configured gates. Web authenticated P6 browser scenarios were skipped because dedicated non-production credentials were unavailable. Physical-device and live authenticated cross-platform acceptance remain. Manual-only venue identification remains the current scope; no geocoder or Samvad dependency. |

**Wave 1 is not yet complete.** Remaining gates depend on trusted emulator/device acceptance, production deployment approval, and a user-approved public HTTPS receiver for P5-20. No Vercel preview or production deployment was triggered.

## Wave 2 delivery snapshot (3 Dec 2026)

**All 15 Wave 2 feature slices are accepted for implementation and configured CI:** P2-02, P2-03, P2-06, P2-08, P2-10, P2-17, P2-18, P2-21, P3-17, P4-11, P4-16, P4-21, P4-22, P4-23 and P4-24. No Wave 2 feature remains active or not started. Live device/runtime validation and release remain separately tracked. See [wave-2-execution-status.md](wave-2-execution-status.md) for feature-level status and [partial-feature-delivery-status.csv](partial-feature-delivery-status.csv) for development, merge, tests, deployment and acceptance stages.

## Four-wave allocation — original 69-feature plan

The original execution allocation is a fixed baseline: Wave 1 (15), Wave 2 (16), Wave 3 (18) and Wave 4 (20), for 69 features. **Cell format: Completed / Remaining.** Completed means the canonical feature status is Implemented; Remaining means it is not yet Implemented (Partial, Pending, Deferred or Not implemented). The **Remaining** column is the live outstanding count and must decrease as features move to Implemented. The original allocation is retained only for traceability. Counts below are recalculated from the current 3 Dec 2026 master inventory.

**Overall: 24 completed; 45 remaining out of the original 69.**

| Wave | Phase 0 | Phase 1 | Phase 2 | Phase 3 | Phase 4 | Phase 5 | Phase 6 | Original allocation | Completed | Remaining |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Wave 1 | 6 / 6 | 1 / 1 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 1 | 0 / 0 | 15 | 7 | **8** |
| Wave 2 | 1 / 6 | 0 / 2 | 6 / 1 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 16 | 7 | **9** |
| Wave 3 | 0 / 0 | 0 / 4 | 2 / 4 | 2 / 6 | 0 / 0 | 0 / 0 | 0 / 0 | 18 | 4 | **14** |
| Wave 4 | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 0 | 6 / 0 | 0 / 8 | 0 / 3 | 20 | 6 | **14** |
| **Total** | **7 / 13** | **1 / 8** | **8 / 6** | **2 / 6** | **6 / 0** | **0 / 9** | **0 / 3** | **69** | **24** | **45** |

**Reconciliation note:** The original Wave 2 allocation has 16 features; seven are now Implemented and nine remain. The separate Wave 2 fast-track execution stream contains 15 features and is complete (15/15 implementation slices accepted): six belong to original Wave 2, three were pulled forward from original Wave 3 and six from original Wave 4. Therefore, the 15/15 fast-track result must not be mistaken for 15 completed features in the original Wave 2 allocation. The original allocation is retained in the master inventory's `Wave / priority` column; fast-track execution details remain in `wave-2-execution-status.md`.

### Original feature IDs by wave

- **Wave 1 (15):** P0-03, P5-20, P0-17, P0-13, P0-21, P1-32, P0-11, P0-22, P0-01, P0-12, P0-04, P1-03, P0-07, P0-09, P0-15.
- **Wave 2 (16):** P0-08, P1-16, P2-17, P2-10, P2-02, P2-03, P2-21, P2-15, P2-18, P0-14, P0-06, P0-19, P0-20, P0-05, P0-18, P1-28.
- **Wave 3 (18):** P1-07, P1-08, P1-17, P1-21, P2-06, P2-08, P2-13, P2-29, P2-32, P2-35, P3-17, P3-15, P3-16, P3-13, P3-14, P3-07, P3-02, P3-08.
- **Wave 4 (20):** P4-16, P4-11, P4-21, P4-22, P4-23, P5-11, P5-12, P5-13, P5-14, P5-15, P5-16, P5-17, P5-22, P4-24, P6-03, P6-04, P6-08, P1-27, P2-27, P0-02.

## Feature-level status by phase — canonical 173-feature inventory

Every feature row below is sourced from `master-feature-inventory.csv`. Dependencies are taken from the canonical inventory. A merged implementation remains distinct from real-data, physical-device, operational and release acceptance.

**Legend:** Implemented · Partial · Pending · Deferred · Unverified · Not implemented

### Phase 0 — 22 features

<text>Implemented: 9 · Partial: 13</text>

| Feature ID | Feature | Status | Dependency / blocked on |
|---|---|---|---|
| P0-01 | Android live transcription V1 | **Partial** | Android live capture/chunk pipeline and unit/build checks pass; Samvad emulator acceptance is enabled on trusted main pushes; hosted build passed in run `46867061925` and the self-hosted emulator job is queued. Multi-device and supported-Android-version matrix remain. |
| P0-02 | Live-chunk backend E2E | **Partial** | Awaiting: Run scripts/accept_live_chunk_pipeline.py with consent-cleared speech audio, an authenticated test user and the local GPU worker; verify session closure, detected language, every chunk terminal/succeeded with non-empty text, then verify Android live/final transcript. Chunk-window logic and index-contiguity checks are covered by committed tests; the E2E script now rejects HTTP 409 duplicate uploads/rows rather than counting them as successful, with explicit status-contract tests |
| P0-03 | Migrations, RLS and storage policies | **Implemented** | Two-hour local Supabase expiry soak passed in API PR #7 CI run `46842448160`; expired token rejected and synthetic object cleanup passed. |
| P0-04 | Offline recording and upload recovery | **Partial** | Android PR #17 merged as `9fefcc2`; its CI run `46867374750` passed unit tests, lint, debug APK assembly and 16 KB alignment. The post-merge main build is in progress. Physical process-death, imported content-URI, retry-exhaustion and cancellation acceptance remain. Physical process-death, imported content-URI, retry-exhaustion and cancellation acceptance remain. |
| P0-05 | GPU worker processing and recovery | **Partial** | Awaiting: Validate long-running large-v3 inference, VRAM headroom and interactive concurrency on the target workstation |
| P0-06 | Production API configuration | **Partial** | Await approved production deployment/health check and signed Android/iOS release-client smoke tests; Vercel returned only canceled production deployments and no preview was created. |
| P0-07 | PC/GPU agent online-offline status | **Partial** | Worker heartbeat table and status banners are implemented; live Whisper has service-role-only `worker_heartbeats` access. Verify a fresh production heartbeat and cross-client stale/offline transitions after an approved production deployment; current Vercel deployments are canceled. |
| P0-08 | Processing progress and job visibility | **Partial** | Awaiting: Consistent progress visibility on all clients |
| P0-09 | Structured error reporting | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P0-10 | Android CI, lint, unit tests, APK and alignment | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P0-11 | iOS and Web integration verification | **Partial** | Web P0-14 PR #26 passed lint/typecheck/build and Playwright acceptance (`46864878290`); iOS P0-15 PR #12 passed Xcode build (`46865712078`). Authenticated API integration and physical-device/browser acceptance remain. |
| P0-12 | Crash reporting and recording recovery | **Partial** | Local recovery markers and JVM tests are present; Android PR #13 and main CI passed unit/lint/build. Force-stop/process-crash and interrupted MediaRecorder file readability still require emulator/physical-device acceptance. No third-party crash SDK is used. |
| P0-13 | Document processing data flows | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P0-14 | Privacy copy matches processing | **Implemented** | iOS PR #11 and PR #13, Android PR #14 and Web PR #26 disclosures are merged; all clients have upload and notes consent, Android live chunks are disclosed, and retention copy is configuration-dependent. See [P0-14 disclosure matrix](p0-14-privacy-disclosure-matrix.md). |
| P0-15 | Feature flags and release configuration | **Implemented** | API direct-bypass tests reject disabled upload/transcription/notes/assistant endpoints; Android/Web wiring and iOS PR #12 (`f6e8c1d`) are merged; iOS build passed. Authenticated runtime flag-flip smoke remains optional release verification. |
| P0-16 | Record Phase 0 decisions | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P0-17 | Documentation matches code | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P0-18 | Scheduler v2 and VRAM measurement | **Partial** | Priority scheduler, strict ordering, GPU semaphore and VRAM sampler implemented; target-GPU measurement and contention benchmark remain |
| P0-19 | Server-side live-chunk retention | **Partial** | API PR #18 (`a0ebe91`) and Android PR #13 (`184c311`) wire owner-validated final-transcript marking through offline sync; API and Android CI passed. Await 24-hour retention and production runtime acceptance; cleanup remains disabled. |
| P0-20 | Golden-meeting evaluation set | **Partial** | Awaiting: Ten synthetic text-only fixtures exist; add consent-cleared/synthetic audio and approve languages plus human-review annotations before ASR-quality gates |
| P0-21 | Parity scorecard baseline | **Implemented** | Owner-approved scoring standard and first 173-feature × Android/Web/iOS evidence matrix are committed. P0-03 and P0-14 automatic Red overrides are now closed; the weighted baseline remains a historical snapshot and must be recalculated against current active-repository evidence before release. |
| P0-22 | Port hardening fixes to iOS | **Partial** | iOS PR #12 merged and current-main Xcode build passed; physical-device recovery/security and cross-platform parity acceptance remain. |

### Phase 1 — 35 features

<text>Implemented: 25 · Partial: 8 · Pending: 2</text>

| Feature ID | Feature | Status | Dependency / blocked on |
|---|---|---|---|
| P1-01 | Native recording, pause/resume/background capture | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-02 | Import existing audio | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-03 | Offline recording and reliable upload/sync | **Partial** | Android PR #17 is merged as `9fefcc2`; main hosted build run `46868137068` passed and trusted emulator acceptance remains queued. Physical-device network interruption, imported URI persistence and retry exhaustion remain. |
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
| P1-28 | Authentication, isolation, encryption and RLS | **Partial** | Read-only Supabase audit found 55/55 public tables RLS-enabled, a private audio bucket and no direct anon SELECT grants; leaked-password protection remains disabled and broader adversarial/provider encryption verification is open. See [P1-28 security assessment](p1-28-security-assessment.md). |
| P1-29 | Retention and live-chunk cleanup | **Partial** | Live-chunk retention worker, guarded terminal-session cleanup and orphan cleanup implemented; non-production acceptance remains |
| P1-30 | Recording integrity and idempotent sync | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-31 | Generalised notes contract | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-32 | Speakers unavailable message | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-33 | Language-picker limitation | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-34 | Client job cancellation | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P1-35 | Split MainActivity into per-screen files | **Partial** | Sign-in, overview/live transcript, Transcribe, History, Ask meetings, bottom navigation and workspace root are extracted into dedicated Kotlin files; `MainActivity.kt` is down to 308 lines. Shared chrome/theme helpers remain. CI `47475268390` exposed a stale source-level test path (permission code moved to `WorkspaceRootScreen.kt`); test corrected on main in `5ad23c6eec3f707da8747062304f4d90163810ef`. CI rerun `47479778563` is queued; emulator acceptance remains pending. |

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
| P2-15 | Word-level timestamps and confidence | **Partial** | Android word-level UI, millisecond intervals, optional ASR confidence and word-start seek implemented; PR #19 CI passed. Awaiting approved reference-corpus confidence/accuracy benchmark and physical-device playback acceptance |
| P2-16 | Noise reduction and audio-quality checks | **Pending** | Awaiting: Audio enhancement and quality analysis |
| P2-17 | Bookmarks and timestamped highlights | **Implemented** | API, Android, Web and iOS bookmark create/list/delete plus timestamped source-audio navigation merged. API 522-test suite, Android unit/lint/APK/alignment, Web authenticated Playwright and iOS simulator build passed. Physical-device source-audio validation remains a release gate; Android emulator CI job was skipped. |
| P2-18 | Human text notes during recording | **Implemented** | Timestamped note capture during active Android/iOS recording and Web browser recording is merged; local/job persistence and sync after meeting creation are implemented. API 522-test suite, Android unit/lint/APK/alignment, Web authenticated Playwright and iOS simulator build passed. Real microphone/pause-resume/recovery runtime validation remains a release gate; Android emulator CI job was skipped. |
| P2-19 | Built-in summary templates | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-20 | Multiple summaries per recording | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P2-21 | User-created templates | **Implemented** | None for implementation/CRUD acceptance. P2-02/03 participant metadata and cross-client filters are separate feature rows and are not prerequisites for custom template CRUD. |
| P2-22 | Template auto-detection with override | **Implemented** | Merged to Android main in PR #23 (`dc1f568`); deterministic local suggestions, explicit override and ambiguity tests are present |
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

<text>Implemented: 8 · Partial: 6 · Pending: 3 · Deferred: 2</text>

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
| P3-15 | Retrieval permissions and isolation | **Implemented** | API PR #17 and PR #19 merged; cross-owner Q&A, assistant-job, vector-chunk and saved-answer negative tests passed all four CI jobs in run `46865437591`. |
| P3-16 | Evaluation harness | **Partial** | Awaiting: Golden-meeting evaluation harness |
| P3-17 | Prompt versioning and output validation | **Implemented** | None for implementation slice; future prompt changes require comparison against a reviewed golden-meeting evaluation set. |
| P3-18 | Interactive job priority | **Partial** | Strict interactive job priority is implemented and tested in the API scheduler; target-GPU latency/VRAM acceptance remains under P0-18 |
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
| P5-17 | Approved follow-up execution | **Partial** | Android expiry-aware approve/reject controls and optional rejection reason are implemented; authenticated non-production API execution acceptance remains |
| P5-18 | Automatic commitment carry-forward | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P5-19 | ICS export and reminders | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P5-20 | Webhooks and external API | **Partial** | Await a controlled public HTTPS receiver endpoint and approved synthetic test event for end-to-end production DNS/TLS/signature/idempotency/retry validation. |
| P5-21 | MCP server | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P5-22 | Approval, audit and rollback | **Partial** | Android audit/attempt history and reason-bound rollback proposal with idempotency key are implemented; live rollback/failure-recovery acceptance remains |

### Phase 6 — 10 features

<text>Implemented: 7 · Partial: 3</text>

| Feature ID | Feature | Status | Dependency / blocked on |
|---|---|---|---|
| P6-01 | Optional recording location tagging | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P6-02 | Exact GPS or approximate locality | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P6-03 | Venue identification | **Partial** | Awaiting: Owner-scoped saved venue library, proximity suggestions and explicit user application are implemented across Android/iOS/Web/API. Manual/user-confirmed identification is the current scope; reverse geocoding is optional future scope, not a blocker. API 542-test/local P6 acceptance, Android and iOS CI passed; Web build/browser suite passed with authenticated P6 cases skipped for missing test credentials. Physical-device and live authenticated cross-platform acceptance remain |
| P6-04 | Location map on meeting record | **Partial** | Awaiting: Provider-free in-record plot and explicit external-map disclosure/confirmation are implemented across Android/iOS/Web/API. API local acceptance and Android/iOS/Web CI gates passed; authenticated Web handoff test is committed but skipped without dedicated credentials. Physical-device visual, consent and handoff acceptance remain |
| P6-05 | Start/end location snapshots | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P6-06 | Location-based meeting search/history | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P6-07 | Associate location with customer/project | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P6-08 | Location-aware briefing and conference/offsite mode | **Partial** | Awaiting: Conference/offsite event creation, explicit meeting attach/detach and per-day IANA-time-zone briefing are implemented across Android/iOS/Web/API. API and Android DST boundary tests passed; iOS preserves local calendar dates and formats event-local meeting times. Web authenticated event test is committed but skipped without dedicated credentials. Physical-device and live authenticated cross-platform acceptance remain |
| P6-09 | Travel meeting timeline | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |
| P6-10 | Export and delete location metadata independently | **Implemented** | None — implementation is marked Implemented; no open implementation blocker is recorded in the inventory. |

## Interpretation

- **Implemented** is an implementation assessment, not a blanket production release sign-off.
- **Partial**, **Pending**, **Deferred**, **Unverified** and **Not implemented** remain distinct states.
- Wave 2 feature stages (development, merge, automated testing, deployment, acceptance and next action) are in [partial-feature-delivery-status.csv](partial-feature-delivery-status.csv).
- The [Wave 2 execution tracker](wave-2-execution-status.md) records active work, merge commits and blockers.
- No Vercel deployment or preview deployment was triggered as part of the Wave 2 work.
