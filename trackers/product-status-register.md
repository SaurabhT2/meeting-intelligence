# Meeting Intelligence — Product Status Register

**Single operational source of truth**  
**Branch:** `main`  
**Baseline:** 5 December 2026  
**Scope:** Product → platforms → capabilities → features → code / verification / dependencies

> This file replaces the separate live feature, phase, parity and security status views. Feature-level status must be maintained here. Supporting historical evidence may remain archived, but it must not become a competing status source.

## 0. Canonical status snapshot — 7 December 2026

This is the **only authoritative product/feature status record**. All 173 feature rows below were counted from this file on the audited `main` branch. These counts are a snapshot, not a separate tracker.

| Code status | Features |
|---|---:|
| Implemented | 125 |
| Partial | 36 |
| Pending | 9 |
| Deferred | 2 |
| Not implemented | 1 |
| **Total** | **173** |

| Verification status | Features |
|---|---:|
| Verified | 3 |
| Partially verified | 72 |
| Not verified | 98 |
| **Total** | **173** |

**Interpretation:** Code status and verification status are independent. “Implemented” does not mean accepted; “Partial” does not mean the same percentage across features. Do not use the superseded 48-feature acceptance matrix or any archived tracker to report current counts. Update the relevant feature row here first; update supporting test-traceability evidence separately without creating another feature-status narrative.


## 1. Product definition

**Product:** Meeting Intelligence (user-facing workspace: **Meeting Workspace**).

**Product purpose:** A shared workspace that captures or imports meetings, converts audio into searchable transcripts, produces structured notes and summaries, and turns meeting context into retrievable knowledge, decisions, commitments and approved follow-up workflows.

**Core product characteristics**
- **Multiple processing paths:** Android on-device transcription; explicitly selected Shared GPU transcription through the API and a user-controlled Windows Local Agent; optional processing modes remain consent- and feature-flag-controlled.
- **Shared workspace:** Android, iOS and Web use a common identity and backend for owner-scoped meetings, transcripts, notes and related records.
- **Local inference boundary:** The Local Agent performs Faster-Whisper transcription and optional pyannote diarisation on the Windows host. It authenticates to the API broker and does not hold Supabase credentials.
- **API-owned orchestration:** The API owns authentication/authorization, job creation, queue selection, leases, retries, cancellation, signed URLs, persistence and worker state.
- **Separate assistant runtime:** Meeting notes and assistant Q&A/embedding work use the API-owned local-model worker path (Ollama); this is distinct from the transcription Local Agent.
- **Progressive intelligence:** The product roadmap extends from transcription and notes to cross-meeting retrieval, personal/customer/project memory, decision and commitment intelligence, specialist agents, integrations and consent-based location context.

**Product architecture at a glance**

`Android / iOS / Web → Meeting Intelligence API ↔ Supabase`

`Meeting Intelligence API → authenticated broker → Windows Local Agent (Faster-Whisper / optional pyannote)`

`API-owned local-model worker → Ollama (notes, assistant Q&A and embeddings)`

The Local Agent is a runtime dependency, not a fourth end-user client. The central `meeting-intelligence` repository is governance/documentation, not a runtime service.

## 2. Supported platforms and repository map

| Platform / component | Supported | Repository | Role and current boundary |
|---|---|---|---|
| Android | Yes | [meeting-intelligence-android](https://github.com/SaurabhT2/meeting-intelligence-android) | Native capture, local transcription, Shared GPU flow, workspace, playback and Android device integration |
| iOS | Yes | [meeting-intelligence-ios](https://github.com/SaurabhT2/meeting-intelligence-ios) | Native recording, upload, shared meeting workspace, transcript and notes experience; iOS 17+ |
| Web | Yes | [meeting-intelligence-web](https://github.com/SaurabhT2/meeting-intelligence-web) | Browser workspace and cross-meeting intelligence UI |
| Backend / API | Yes — system component | [meeting-intelligence-api](https://github.com/SaurabhT2/meeting-intelligence-api) | Shared authenticated API, data/queue control plane and API-owned assistant worker |
| Windows Local Agent | Yes — conditional runtime component | [meeting-intelligence-local-agent](https://github.com/SaurabhT2/meeting-intelligence-local-agent) | Owner-controlled Windows GPU inference runtime; availability depends on host, API broker configuration and worker being online |
| Central governance | Yes — non-runtime | [meeting-intelligence](https://github.com/SaurabhT2/meeting-intelligence) | This product register, architecture and release governance; not a product platform |

### Repository baseline — freshly re-read 7 December 2026

The following are the exact `main` HEADs used for this feature reconciliation. They supersede the 5–6 December baseline above. A green repository CI run is not equivalent to full product acceptance.

| Repository | Branch | Audited HEAD |
|---|---|---|
| meeting-intelligence | main | `36a3882b4af89139ceecc90a948f240940486f22` |
| meeting-intelligence-android | main | `1dd9e13f913e3ae315016e6a1e0f22077a75ff1e` |
| meeting-intelligence-ios | main | `337d39f163eef6672d6d9e5e86a7810befafd6c5` |
| meeting-intelligence-web | main | `5af6c3f8376260f5677680c4fb4959198eea11db` |
| meeting-intelligence-api | main | `6a20834ab77fef753b55a33ec4cecbef7f230495` |
| meeting-intelligence-local-agent | main | `82ab16bb66fd90dd57db023a5a4e27dff774b91b` |

### Current main CI evidence used in this audit

| Repository | Run | Result | What it proves / does not prove |
|---|---:|---|---|
| Android | [47734850336](https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/47734850336) | Build, unit tests, lint, APK and 16 KB alignment passed; emulator acceptance queued | Host-side checks passed; no emulator/device acceptance claim |
| iOS | [47729811756](https://github.com/SaurabhT2/meeting-intelligence-ios/actions/runs/47729811756) | Passed | Swift parse, security and Phase 6 contract scripts, DST formatter test and simulator build; no full UI/XCTest suite |
| Web | [47761927745](https://github.com/SaurabhT2/meeting-intelligence-web/actions/runs/47761927745) | Passed | Lint, typecheck, production build and Phase 6 Playwright browser acceptance; workflow explicitly filters browser tests to Phase 6 |
| API | [47760231620](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/47760231620) | Passed, except separate P0-03 two-hour soak skipped | Ruff, full pytest, Phase 0 security, P1-28 owner isolation, signed-upload URL contract, Phase 5 workflow-control-plane SQL acceptance and Phase 6 DB acceptance passed |
| Local Agent | [47724772932](https://github.com/SaurabhT2/meeting-intelligence-local-agent/actions/runs/47724772932) | Passed | Current-main Python unit tests and Ruff passed |
| Central governance | No CI workflow run found | No CI evidence | Documentation repository; feature-status review is manual |

The Web Phase 4 authenticated Playwright file exists but is not selected by the current Web CI command, which runs only the Phase 6 location suite. The API browser job has no E2E identity credentials, so it does not substitute for authenticated Phase 4 UI acceptance.

## 3. Product capability coverage

The matrix below is the product-level view. The client columns indicate whether the capability has an explicitly mapped implementation/dependency in that client repository. API and Local Agent columns show runtime involvement, not end-user platform availability.

**Interpretation:** `Yes` means at least one child feature in that capability is explicitly mapped to the repository. `No` means no such mapping is recorded in the current feature inventory; it does not prove technical impossibility or a product decision not to support it. A capability-level Yes does not mean every child feature is complete or verified.

| Capability | Android | iOS | Web | API | Local Agent |
|---|---:|---:|---:|---:|---:|
| Platform foundation, integration & engineering | Yes | Yes | Yes | Yes | No |
| Product governance & parity | No | No | No | No | No |
| Meeting capture, live sessions & recovery | Yes | Yes | Yes | Yes | Yes |
| Transcription & speaker intelligence | Yes | Yes | Yes | Yes | Yes |
| Playback & transcript workspace | Yes | Yes | Yes | Yes | No |
| Meeting notes & summaries | Yes | Yes | Yes | Yes | Yes |
| Meeting library, sharing & export | Yes | Yes | Yes | Yes | No |
| Runtime operations & job orchestration | Yes | Yes | Yes | Yes | Yes |
| Privacy, security & platform controls | Yes | Yes | Yes | Yes | No |
| Privacy, security & processing controls | Yes | Yes | Yes | Yes | Yes |
| Quality, evaluation & acceptance | No | No | No | Yes | Yes |
| AI assistant, retrieval & evaluation | Yes | Yes | Yes | Yes | Yes |
| Personal, people & relationship memory | Yes | Yes | Yes | Yes | No |
| Decision, commitment & action intelligence | Yes | Yes | Yes | Yes | No |
| Agentic workflows & integrations | Yes | Yes | Yes | Yes | No |
| Location & contextual intelligence | Yes | Yes | Yes | Yes | No |

## 4. Capability detail and feature traceability

## Percentage calculation rules — evidence-based only

**The percentage fields are intentionally `Not assessed` until each feature has a defined, auditable denominator.** Do not infer percentages from Code status or Verified? labels, PR merge state, file counts, or repository-wide CI.

- **Implementation %** = completed, feature-specific implementation gates ÷ total agreed implementation gates × 100.
- **Verification %** = passed, feature-specific verification gates ÷ total required verification gates × 100.
- Each feature must first have a finite checklist of implementation gates and verification gates derived from its intended scope and acceptance criteria. Record each gate as Done, Partial, Blocked or Not started, with a link or concrete evidence for Done/Partial.
- Count a gate as Done only when its acceptance condition is met in the current `main` code. A merged PR or passing unrelated CI job is not sufficient evidence.
- A partially completed gate does not count as a completed gate. If partial credit is genuinely measurable, split that gate into smaller independently testable gates before calculating the percentage.
- Exclude a feature from aggregate averages while its denominator is undefined; report the number assessed alongside any aggregate.
- Keep Code status and Verified? as qualitative roll-ups. They do not determine either percentage.



Each capability section contains:
- platform support (Yes/No) using the repository-mapping rule above;
- all feature IDs assigned to that capability;
- code implementation status from the canonical 173-feature inventory;
- verification state derived separately from test/acceptance evidence;
- primary code owner, dependent repositories/services and the next acceptance/evidence item.

**Verification definitions**
- **Verified:** the feature's recorded acceptance is explicitly Accepted or Implemented and the evidence does not say the relevant tests were not run.
- **Partially verified:** CI/unit/component evidence exists, but integrated, real-device, real-audio, live-worker, quality or owner acceptance remains open.
- **Not verified:** no passing evidence is recorded, or the available record explicitly says not executed/not evidenced.
- **Code status** remains the original inventory status (Implemented, Partial, Pending, Deferred or Not implemented). It is never upgraded because a CI build passes.

### Platform foundation, integration & engineering

Cross-client foundations, configuration, API contracts, build/release integration and engineering maintainability.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent No

| Feature ID | Feature | Code status | Implementation % | Verified? | Verification % | Primary code owner | Depends on | Evidence / next action |
|---|---|---:|---:|---|---:|---|---|---|
| P0-06 | Production API configuration | Partial | 75% | Not verified | 0% | meeting-intelligence-api | meeting-intelligence-web; meeting-intelligence-android; meeting-intelligence-ios; External dependency: Vercel | **Implementation gates: 3/4 complete (75%).** Web reads `NEXT_PUBLIC_API_BASE_URL` in `src/lib/api.ts`; Android supports `API_BASE_URL` and `RELEASE_API_BASE_URL` Gradle overrides in `app/build.gradle.kts`; iOS reads `API_BASE_URL` from `Config/MeetingWorkspace.xcconfig` through `AppConfig.swift`. **Open implementation gate (1/4):** one approved non-preview production API hostname configured consistently in the release environments; iOS currently defaults to `https://api.example.invalid`, while Web/Android source defaults reference the Vercel app hostname, so consistency and approval are not established. **Verification gates: 0/3 complete (0%):** no current-main authenticated connectivity smoke evidence for Web, Android and iOS against the approved production endpoint. Existing repository CI build/contract checks do not prove live API reachability. |
| P0-09 | Structured error reporting | Implemented | 100% | Partially verified | 40% | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | **Implementation gates: 4/4 complete (100%).** API emits a stable error envelope with code/message/retryable/request ID; Android parses code/retryability/request ID; iOS parses the same fields and HTTP status; Web parses the same fields and HTTP status. Evidence: API `app/main.py`, `tests/test_api_error_envelope.py`; Android `Errors.kt`, `StructuredApiErrorsTest.kt`; iOS `MeetingWorkspaceClient.swift`; Web `src/lib/api.ts`. **Verification gates: 2/5 passed (40%).** API contract tests pass in current-main API CI; Android structured-error unit tests are present and current-main Android unit-test step passed. No dedicated iOS or Web structured-error parser test was found; authenticated cross-client failure/retry/support workflow acceptance remains open. Current-main iOS/Web build success proves compilation, not error behavior. |
| P0-10 | Android CI, lint, unit tests, APK and alignment | Implemented | 100% | Partially verified | 83.3% | meeting-intelligence-android | None identified from current row | **Implementation gates: 6/6 configured (100%).** Main CI defines unit tests, lint, debug APK assembly, 16 KB native-library alignment, APK artifact upload and emulator acceptance. **Verification gates: 5/6 passed (83.3%).** Current-main run 47734850336 passed unit tests, lint, APK assembly, 16 KB alignment and artifact upload; the emulator-acceptance job was cancelled. Remaining gate: execute Phase 0–5 instrumentation/emulator acceptance on the frozen main head. |
| P0-11 | iOS and Web integration verification | Partial | 50% | Partially verified | 0% | meeting-intelligence-web | meeting-intelligence-ios | **Implementation gates: 1/2 complete (50%).** Web has a credential-gated authenticated Phase 4 Playwright suite in `e2e/phase4-authenticated.spec.ts`; iOS has build/security/contract checks but no signed-device integration smoke suite in the current workflow. **Verification gates: 0/2 passed (0%).** The Web CI workflow currently filters browser acceptance to Phase 6 location tests, so Phase 4 authenticated tests are not executed; the required two-user sign-in/upload/transcript/owner-isolation run is absent. No signed iPhone smoke result is recorded. |
| P0-13 | Document processing data flows | Implemented | 100% | Partially verified | 71.4% | Cross-platform / owner not explicit | Cross-platform; no single repository owner | **Documentation implementation gates: 7/7 flow families documented (100%).** The API data-flow map covers Android local transcription, Android Shared GPU upload, Web upload, iOS recording/upload, the Windows Local Agent, notes/assistant inference and live-chunk retention; API README and Local Agent README add worker/inference details. **Documentation verification gates: 5/7 reconciled to current main (71.4%).** The Web and iOS sections in `meeting-intelligence-api/docs/phase0-data-flows-and-privacy.md` still say their transfer-consent prompts are pending PRs #5 and #4; both PRs are merged (Web `047096a`, iOS `b41898e`) and current iOS `RecordingView.swift` contains the upload-consent disclosure. Update those stale statements and re-check the corresponding Web implementation. Remaining acceptance: verify actual network payload boundaries for local-only vs Shared GPU modes and confirm deployed notes endpoint location; documentation alone is not runtime proof. |
| P0-17 | Documentation matches code | Implemented | 100% | Partially verified | 50% | meeting-intelligence | meeting-intelligence-api; meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web; meeting-intelligence-local-agent | **Documentation implementation gates: 6/6 core artifacts exist (100%).** Repository map, system architecture, API contract index, data-flow map, API README and Local Agent README are present. **Documentation accuracy gates: 3/6 passed (50%).** System architecture, API README and Local Agent README match the current repository responsibility boundaries. Three fail/review: (1) repository map HEAD table matches only 1/5 current implementation-repository HEADs (iOS); Android, Web, API and Local Agent SHAs are stale; (2) central API contract index lists Executive Memory at `/api/v1/executive-memory`, while current API mounts both executive-memory and executive-insights routers under `/api/v1/memory`; (3) API data-flow map still says Web PR #5 and iOS PR #4 consent prompts are pending, but both PRs are merged. Automated docs-to-code drift detection is not present. |
| P1-35 | Split MainActivity into per-screen files | Implemented | 100% | Partially verified | 80% | meeting-intelligence-android | None identified from current row | **Implementation gates: 4/4 complete (100%).** `MainActivity.kt` is 52 lines and now handles Activity lifecycle, auth callback consumption and top-level signed-in routing; workspace theme/reusable UI is in `WorkspaceUi.kt`; navigation/root orchestration and individual feature screens are split into dedicated files (including `WorkspaceRootScreen.kt`, `WorkspaceNavigation.kt`, `HistoryScreen.kt`, `TranscribeScreen.kt`, `ActionsScreen.kt` and related components). **Verification gates: 4/5 passed (80%).** Current-main Android CI run 47734850336 passed unit tests, lint, debug APK assembly and 16 KB alignment. Emulator instrumentation acceptance was cancelled, so device-level navigation and lifecycle behavior is the remaining gate. |

### Product governance & parity

Product decisions, product-wide parity baselines and governance artefacts.

**Platform support:** Android No · iOS No · Web No · API No · Local Agent No

| Feature ID | Feature | Code status | Implementation % | Verified? | Verification % | Primary code owner | Depends on | Evidence / next action |
|---|---|---:|---:|---|---:|---|---|---|
| P0-16 | Record Phase 0 decisions | Implemented | 100% | Verified | 100% | meeting-intelligence (central governance) | None identified from current row | **Implementation gates: 11/11 decisions recorded (100%).** The approved Phase 0 owner-decision table contains all 11 decisions, including hosting, cloud inference, recording consent, retention and scorecard weights. **Verification gates: 11/11 approval records present (100%).** The document explicitly records product-owner approval on 30 November 2026; approval is governance evidence and does not waive implementation or release gates. |
| P0-21 | Parity scorecard baseline | Partial | 66.7% | Not verified | 0% | Cross-platform / owner not explicit | None identified from current row | **Implementation gates: 2/3 complete (66.7%).** (1) Six-dimension weights and 0–4 evidence scale were approved on 2 December 2026 in the archived scorecard proposal and Phase 0 owner decisions; (2) a historical feature × client evidence matrix exists in `trackers/archive/parity-scorecard-baseline.csv` with 519 data rows (173 features × 3 clients), plus its baseline report; (3) refresh against the current five implementation-repository `main` heads is not complete. **Verification gates: 0/1 current-baseline gate (0%).** The 24.75% value in API `docs/phase0-parity-scorecard.md` is a 30 November provisional capability score, not the approved six-dimension scorecard; the historical matrix explicitly warns its numeric scores use legacy commits. The API doc's claim that weights are still awaiting owner approval is stale. Recalculate the approved matrix against current main and attach current evidence before publishing a current parity percentage. |

### Meeting capture, live sessions & recovery

Create or import recordings, capture live audio, preserve work offline and recover/synchronise sessions.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent Yes

| Feature ID | Feature | Code status | Implementation % | Verified? | Verification % | Primary code owner | Depends on | Evidence / next action |
|---|---|---:|---:|---|---:|---|---|---|
| P0-01 | Android live transcription V1 | Partial | 100% | Partially verified | 50% | meeting-intelligence-android | meeting-intelligence-api | **Implementation gates: 5/5 complete (100%).** Current Android main contains 16 kHz mono capture/MediaCodec AAC recording, 30-second ADTS chunk cutting, durable local chunk buffering and ordered retry/upload, live-result polling/display, and final full-recording transcription with live-session-to-final-transcript association. Evidence: `LiveCaptureRecorder.kt`, `LiveChunks.kt`, `LiveStreamer.kt`, `WorkspaceBackend.kt`, `LocalMeetingStoreLiveSessionTest.kt`. **Verification gates: 2/4 passed (50%).** Chunk framing/timing unit tests and live-session marker persistence tests are included in current Android unit CI and passed. Remaining: live capture/upload/transcription acceptance on two supported physical Android device classes and final-transcript comparison against the actual recording. |
| P0-02 | Live-chunk backend E2E | Partial | 100% | Partially verified | 66.7% | meeting-intelligence-api | External dependency: Supabase; meeting-intelligence-android; meeting-intelligence-local-agent | **Implementation gates: 4/4 complete (100%).** Current main contains owner-scoped session/chunk persistence, ordered chunk claims/leases/retries, Faster-Whisper live-chunk processing, result persistence and an authenticated test-data acceptance harness (`scripts/accept_live_chunk_pipeline.py`). **Verification gates: 2/3 passed (66.7%).** API CI run 47760231620 passed the automated API/unit suite and Phase 0 live-transcription security/RLS acceptance. The harness's real test-data run with consent-cleared audio and a live GPU worker has not been evidenced; this is the remaining end-to-end gate. |
| P0-04 | Offline recording and upload recovery | Partial | 100% | Partially verified | 40% | meeting-intelligence-android | meeting-intelligence-api | **Implementation gates: 5/5 present (100%).** Local transcripts are persisted in app-owned files with stable event IDs; active recordings have a durable recovery marker and are never auto-uploaded after process death; WorkManager queues network-constrained sync with exponential backoff and an eight-attempt ceiling; `SyncCoordinator` serializes requests and uses stable event IDs for idempotent server sync; imported content URIs are copied into app-owned staging files before processing. Evidence: `LocalMeetingStore.kt`, `RecordingRecovery.kt`, `SyncWork.kt`, `Recording.kt`, API offline-sync contract. **Verification gates: 2/5 passed (40%).** Recovery-marker unit tests and sync retry/session-marker unit tests are included in current Android CI and passed. Still open: physical-device airplane-mode/reconnect, process death/force-stop and reboot, retry exhaustion/cancellation, and imported content URI recovery after process recreation. |
| P0-12 | Crash reporting and recording recovery | Implemented | 100% | Partially verified | 75% | meeting-intelligence-android | meeting-intelligence-api | **Implementation gates: 4/4 present (100%).** Android writes an active-recording marker, clears it on normal stop, detects it on next launch, and preserves a potentially incomplete file without auto-uploading it. **Verification gates: 3/4 passed (75%).** Recovery-marker unit tests and current-main Android build/unit/lint checks pass (PR CI 47730219770; main build job in 47730595370). The emulator-acceptance job was cancelled. Remaining gate: physical force-stop/process-kill acceptance with MediaRecorder file-integrity inspection on a device. |
| P0-19 | Server-side live-chunk retention | Partial | 100% | Partially verified | 66.7% | meeting-intelligence-api | External dependency: Supabase; meeting-intelligence-android; meeting-intelligence-local-agent | **Implementation gates: 5/5 present (100%).** Migration adds an owner-validated final-transcript marker and service-role-only RPC; Android persists the live-session/recording association and calls the API marker endpoint after the final transcript sync; retention worker requires a closed session, final-transcript marker older than the retention cutoff and all chunks terminal; orphan sweep checks age and absence of a chunk record; cleanup is disabled by default. Evidence: API migration `20261130130000_p0_19_final_transcript_marker.sql`, `LiveChunkRetentionRepository`, `LiveChunkRetentionWorker`; Android `SyncCoordinator` and `WorkspaceBackend`. **Verification gates: 2/3 passed (66.7%).** API retention/marker unit tests and Android live-session marker/retry tests pass in current-main CI. Remaining gate: owner-approved non-production Storage acceptance over the configured retention window, including actual object deletion, orphan sweep and retry behavior. Keep cleanup disabled until that run and approval are complete. |
| P1-01 | Native recording, pause/resume/background capture | Implemented | 100% | Partially verified | 50% | meeting-intelligence-android | None identified from current row | **Implementation gates: 4/4 present (100%).** Native AAC recording uses app-private storage; pause/resume and monotonic elapsed-time accounting are implemented; a foreground service/process-wide controller keeps capture independent of the composable; microphone permission is enforced in the UI and recorder boundary. Evidence: `Recording.kt`, `ForegroundServices.kt`, `WorkspaceRootScreen.kt`. **Verification gates: 2/4 passed (50%).** Recording-state timing tests and microphone-permission contract tests pass in current Android unit CI. Remaining: physical-device pause/resume/background/lock-screen capture and long-recording audio-integrity acceptance across the supported device/API matrix. |
| P1-02 | Import existing audio | Implemented | 100% | Not verified | 0% | meeting-intelligence-android | None identified from current row | **Implementation gates: 4/4 present (100%).** Android exposes the system OpenDocument picker for audio/video files; it attempts to retain read permission for the selected content URI; it resolves MIME type from provider metadata or supported filename extensions; Shared GPU upload copies provider content into app-owned staging, rejects empty files and enforces the 50 MiB limit before creating the upload job. Evidence: `WorkspaceRootScreen.kt`, `MediaUtils.kt`, `Recording.kt`, `WorkspaceBackend.createCloudUpload`. **Verification gates: 0/3 passed (0%).** No focused current-main acceptance evidence was found for provider/file-format compatibility, 50 MiB boundary behavior, or reopening/reusing a selected content URI after process recreation. Current CI compilation is not import acceptance. |
| P1-03 | Offline recording and reliable upload/sync | Partial | 100% | Partially verified | 40% | meeting-intelligence-android | meeting-intelligence-api | **Implementation gates: 5/5 present (100%).** Local transcript persistence with stable event IDs, WorkManager network constraints/backoff, serialized idempotent API sync, durable active-recording marker and content-URI permission/staging are implemented. Evidence: `LocalMeetingStore.kt`, `SyncWork.kt`, `RecordingRecovery.kt`, `ViewModels.kt`, `WorkspaceBackend.kt`. **Verification gates: 2/5 passed (40%).** Recovery-marker and sync retry/session-marker unit tests pass in current Android CI. Still open: airplane-mode/reconnect, process death/reboot, retry exhaustion/cancellation, duplicate sync against a live API and imported content-URI recovery on physical devices. |
| P1-04 | Live transcription beta | Implemented | 100% | Partially verified | 50% | meeting-intelligence-android | meeting-intelligence-api | **Implementation gates: 5/5 present (100%).** User-selectable live mode, 16 kHz mono capture with 30-second AAC chunks, ordered local buffering/upload, live text polling/display and final full-recording transcription with session-marker association are implemented. Evidence: `LiveCaptureRecorder.kt`, `LiveStreamer.kt`, `LiveChunks.kt`, `WorkspaceBackend.kt`, `SyncWork.kt`. **Verification gates: 2/4 passed (50%).** Android chunk framing/timing and session-marker persistence/retry tests pass in current-main unit CI. Remaining: live GPU transcription using consent-cleared audio on two physical Android device classes and final transcript comparison/quality acceptance. |
| P1-30 | Recording integrity and idempotent sync | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-android | meeting-intelligence-api | Full recovery and duplicate-prevention acceptance. |
| P2-39 | Photos attached to recording | Pending | Not assessed | Not verified | Not assessed | meeting-intelligence-android | meeting-intelligence-ios; meeting-intelligence-web; meeting-intelligence-api | Photo attachment support. |

### Transcription & speaker intelligence

On-device/shared-GPU ASR, language handling, diarisation, transcript quality and speaker attribution.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent Yes

| Feature ID | Feature | Code status | Implementation % | Verified? | Verification % | Primary code owner | Depends on | Evidence / next action |
|---|---|---:|---:|---|---:|---|---|---|
| P1-05 | Whisper and on-device transcription | Implemented | 100% | Partially verified | 50% | meeting-intelligence-android | meeting-intelligence-local-agent | **Implementation gates: 4/4 present (100%).** Android downloads and SHA-256-verifies the local Whisper model with resumable partial downloads; audio is resampled to 16 kHz using a streaming band-limited resampler; long audio is split with a silence-aware chunker; silent chunks are suppressed before inference. Evidence: `WhisperModelManager.kt`, `AudioProcessing.kt`, `AudioProcessingTest.kt`, `LocalTranscriber.kt`. **Verification gates: 1/2 passed (50%).** Current Android unit CI passes resampler, chunk-boundary, sample-preservation and silence-detection tests. Remaining: run reference audio on target Android devices and record transcription quality, language accuracy, latency, memory and thermal behavior. |
| P1-06 | Shared GPU transcription | Implemented | 100% | Partially verified | 66.7% | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-web; meeting-intelligence-local-agent | **Implementation gates: 5/5 present (100%).** Android and Web create authenticated upload sessions; API enforces the Shared GPU feature flag, durable job store, private Storage and signed upload URL; clients complete upload and poll/cancel owner-scoped jobs; Local Agent receives brokered tasks and signed audio URLs; Faster-Whisper processes the uploaded audio and returns persisted transcript results. Evidence: API `app/api/transcriptions.py`; Android `WorkspaceBackend.createCloudUpload`; Web `src/app/page.tsx`; Local Agent `worker/transcription_processor.py`. **Verification gates: 2/3 passed (66.7%).** API current-main upload/idempotency/owner-isolation/cancel/progress tests pass; Local Agent current-main unit/lease tests pass. Remaining: run a consent-cleared real audio upload through the live GPU worker, verify transcript persistence and client recovery after worker interruption. |
| P1-07 | Multilingual transcription and language detection | Partial | 75% | Partially verified | 33.3% | meeting-intelligence-android | meeting-intelligence-api; meeting-intelligence-local-agent | **Implementation gates: 3/4 present (75%).** Android exposes auto-detect and language selection for local Whisper; API and Local Agent pass requested language to inference and return detected language/confidence; multilingual evaluation harness calculates language match and WER for English, Hindi and Hinglish/Devanagari text. The supplied benchmark manifest/reference-audio set is not present in the current API repository, so the evaluation package is not runnable from the repository alone. Evidence: Android `LocalTranscriber.kt`/`ViewModels.kt`; Local Agent `worker/transcription_processor.py`; API `scripts/evaluate_multilingual_asr.py`. **Verification gates: 1/3 passed (33.3%).** Current API CI exercises multilingual tokenization and WER calculations. No reference-audio manifest execution, human-reviewed language accuracy or CPU/GPU comparison is recorded. |
| P1-08 | Speaker diarisation | Partial | 100% | Partially verified | 66.7% | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | **Implementation gates: 4/4 present (100%).** API and Local Agent contain optional pyannote pipelines with protected HF token configuration and CPU/GPU device selection; speaker turns are aligned to transcript segments by maximum temporal overlap; API persists speaker roster/segments and owner-scoped label overrides; Android, iOS and Web display speaker turns and support editable speaker labels. Evidence: API `app/worker/diarization.py`, Local Agent `diarization/pyannote_diarizer.py`, Android `SpeakerTranscript.kt`, iOS `MeetingDetailView.swift`, Web `src/app/page.tsx`. **Verification gates: 2/3 passed (66.7%).** API/Local Agent mocked-pipeline and alignment tests pass; Android speaker transcript parsing tests and API owner-scoped label tests pass in current CI. Remaining: execute `scripts/evaluate_diarization.py` against consent-cleared audio and human-annotated RTTM references, then review DER, overlap and cross-client speaker attribution. |
| P1-32 | Speakers unavailable message | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-ios | Android, Web and iOS all show an accessible notice when transcript segments exist but speaker metadata is unavailable. Complete visual/accessibility acceptance on physical devices and browser with representative meetings. |
| P1-33 | Language-picker limitation | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-ios | Confirm consistent UX across platforms. |
| P2-11 | Custom vocabulary and jargon | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Quality benchmarks. |
| P2-12 | Language-specific model selection | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Language-specific evaluation. |
| P2-13 | Alternative ASR adapters | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-local-agent | meeting-intelligence-api | Local Agent supports explicit `WHISPER_PROVIDER=faster-whisper \| whisper.cpp`, retaining Faster-Whisper as default and adding a local whisper.cpp CLI adapter for batch jobs. The adapter uses the existing API-brokered signed audio URL, passes language/prompt, parses timestamped JSON and returns the existing transcription result contract. Windows launcher now installs the CPU whisper.cpp runtime without the Faster-Whisper/CUDA extras, preserves the Faster-Whisper device preference, and preflight verifies the configured binary and GGML model while skipping CUDA. Live transcription remains Faster-Whisper-only. PR #4 merged as `d7d5e5216fde1ce4e3ef5f3ff6145f65a45a8428`; CPU integration fix PR #6 merged as `4060656f72ac575d5db779c02d619d45a7ade927`. PR #6 CI run [47795459258](https://github.com/SaurabhT2/meeting-intelligence-local-agent/actions/runs/47795459258) passed (113 tests, Ruff and Windows launcher parse). Remaining verification: run the configured local binary/model on representative audio and record comparative throughput and human-reviewed transcript quality; mocked CLI tests do not satisfy this gate. |
| P2-14 | Transcript translation | Pending | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Translation pipeline and UX. |
| P2-15 | Word-level timestamps and confidence | Partial | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android | API persists word-level timestamps and optional probability metadata; Android PR #19 now renders expandable word-level intervals at millisecond precision, shows optional ASR confidence and supports seeking to a word start when local audio … |
| P2-16 | Noise reduction and audio-quality checks | Pending | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android | Audio enhancement and quality analysis. |
| P2-38 | Default-on shared-GPU diarization | Pending | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-local-agent | Accuracy measurement before default activation. |

### Playback & transcript workspace

Listen, navigate, search, edit and annotate transcripts and audio.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent No

| Feature ID | Feature | Code status | Implementation % | Verified? | Verification % | Primary code owner | Depends on | Evidence / next action |
|---|---|---:|---:|---|---:|---|---|---|
| P1-16 | Timestamp-linked notes | Implemented | 100% | Partially verified | 75% | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | **Implementation gates: 4/4 present (100%).** Android note timestamps seek the source audio through `Playback.kt`; iOS `MeetingDetailView.swift` implements `jumpToNoteTimestamp`; Web `src/app/page.tsx` sets the audio player's current time from the selected note; API persists timestamped human-note endpoints. **Verification gates: 3/4 passed (75%).** Android `PlaybackTest.kt` covers seeking logic; Web PR #34 browser acceptance passed; iOS current-main simulator build/contract checks pass. Remaining: physical-device signed-audio seek acceptance and cross-client timestamp alignment on a real meeting. |
| P1-17 | Full audio playback | Implemented | 100% | Partially verified | 60% | meeting-intelligence-android | meeting-intelligence-api | **Implementation gates: 4/4 present (100%).** Android, iOS and Web clients retrieve owner-scoped playback URLs and provide audio playback controls; clients support seek/current-time synchronization; signed URL refresh and playback state handling are implemented. Evidence: Android `Playback.kt`/`WorkspaceBackend.kt`; iOS `MeetingDetailView.swift`; Web `src/app/page.tsx`; API audio-download route family. **Verification gates: 3/5 passed (60%).** Android/iOS/Web PR CI and current-main build/test evidence pass; API signed-download contract checks are present. Remaining: signed URL expiry/refresh during active playback and two-owner isolation on physical Android/iPhone devices and authenticated browser. |
| P1-18 | Timestamp-to-audio seeking | Implemented | 100% | Partially verified | 75% | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-ios | **Implementation gates: 4/4 present (100%).** Android provides timestamp-to-playback seek helpers and note/transcript seek callbacks; Web seeks the audio element from timestamped note links; iOS uses AVPlayer seek for timestamped bookmarks/notes; API persists source timestamps for notes and transcript segments. Evidence: Android `Playback.kt`/`HistoryScreen.kt`; Web `src/app/page.tsx`; iOS `MeetingDetailView.swift`; API timestamp fields. **Verification gates: 3/4 passed (75%).** Android `PlaybackTest.kt` passes seek-boundary and clamping tests; Web timestamp-note seek flow has browser acceptance evidence; iOS current-main simulator build/contract checks pass. Remaining: physical-device seek against signed playback URLs and cross-client timestamp alignment acceptance. |
| P1-19 | Highlight active transcript segment | Partial | 50% | Partially verified | 50% | meeting-intelligence-android | None identified from current row | **Implementation gates: 1/2 present (50%).** `Playback.activeIndex()` computes the active transcript line from playback position and has a binary-search implementation; current Android transcript rendering does not consume this helper or apply an active-line highlight. **Verification gates: 1/2 passed (50%).** `PlaybackTest.kt` verifies active-index boundary behavior; UI-level playback-to-transcript highlighting is not implemented or tested. Next: wire player position updates to transcript rendering, apply active-line styling and add Compose/instrumentation acceptance. |
| P1-20 | Search within current transcript | Partial | 50% | Partially verified | 50% | meeting-intelligence-android | None identified from current row | **Implementation gates: 1/2 present (50%).** `TranscriptFind.kt` implements case-insensitive match ranges, counts and sentence filtering, but the current transcript detail UI does not call these helpers or expose a find-in-transcript control. **Verification gates: 1/2 passed (50%).** `TranscriptFindTest.kt` covers multiple matches, case folding, blank/long queries and sentence filtering; no UI integration or user-flow acceptance is present. Next: wire a transcript-local search control to the helper, highlight matches and add UI tests for navigation/zero-results/clear behavior. |
| P2-04 | Playback speed and skip silence | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-android | None identified from current row | True audio-RMS silence detection and the Skip silence toggle are implemented. Physical-device playback behavior and acceptance remain. |
| P2-05 | Speaker navigation and waveform | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-android | None identified from current row | Decoded-audio waveform, tap-to-seek and played/trimmed-out shading are implemented. Compose interaction and physical-device acceptance remain. |
| P2-06 | Trim recording and audio highlights | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-android | meeting-intelligence-api; meeting-intelligence-web; meeting-intelligence-ios | Named highlight authoring, exact-range WAV/M4A export and cloud sync are merged across API, Android, Web and iOS. API PR #14 supports owner-scoped clip metadata, private upload sessions, object-existence completion checks, 15-minute signed… |
| P2-09 | Editable transcript | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Cross-platform regression. |
| P2-10 | Rename and correct speaker labels | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-web; meeting-intelligence-ios | API, Android, Web and iOS speaker correction/reset flows merged; original diarization IDs, provider labels and transcript segments remain unchanged. Hosted release/runtime verification remains separate. |
| P2-17 | Bookmarks and timestamped highlights | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-web; meeting-intelligence-ios | Owner-scoped bookmark create/list/delete and timestamp-to-source navigation are implemented across API, Android, Web and iOS. Physical-device and live cross-client source-audio acceptance remain separate release checks. |
| P2-18 | Human text notes during recording | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-web; meeting-intelligence-ios | Timestamped note capture is implemented during active Android/iOS recordings and browser microphone recording; notes persist locally or by transcription job and sync after a meeting is created. Playback-position note entry is also supporte… |

### Meeting notes & summaries

Generate structured notes, summaries, templates, follow-up drafts and combined human/AI notes.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent Yes

| Feature ID | Feature | Code status | Implementation % | Verified? | Verification % | Primary code owner | Depends on | Evidence / next action |
|---|---|---:|---:|---|---:|---|---|---|
| P1-09 | Executive Summary | Implemented | 100% | Partially verified | 66.7% | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | **Implementation gates: 4/4 present (100%).** Notes schema includes `executive_summary`; generation prompt constrains factuality, non-invention and concise summaries; asynchronous worker generates, validates and persists notes artifacts; Android, iOS and Web consume/render the shared notes artifact. Evidence: API `app/schemas/meeting_notes.py`, `app/services/meeting_notes.py`, `app/worker/meeting_notes.py`; iOS `MeetingDetailView.swift`; shared client API contracts. **Verification gates: 2/3 passed (66.7%).** API notes-service normalization/schema tests and worker persistence/job lifecycle tests pass in current-main CI. Remaining: human-reviewed factuality/quality evaluation against a representative golden transcript set, including unsupported-fact and omission scoring. |
| P1-10 | Key discussion points | Implemented | 100% | Partially verified | 66.7% | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | **Implementation gates: 4/4 present (100%).** `MeetingNotes.key_points` is a typed list of evidence points; generation prompt requests timestamp support and forbids invented facts; service normalizes model collection shapes and persists structured notes; Android, iOS and Web render the shared key-point collection. Evidence: API `app/schemas/meeting_notes.py`, `app/services/meeting_notes.py`, `app/worker/meeting_notes.py`; client notes views. **Verification gates: 2/3 passed (66.7%).** API schema/normalization tests and asynchronous worker persistence tests pass in current-main CI. Remaining: run a human-reviewed golden set to score key-point precision, recall, timestamp correctness and hallucination rate. |
| P1-11 | Decisions | Implemented | 100% | Partially verified | 66.7% | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | **Implementation gates: 4/4 present (100%).** Structured decision schema includes text, rationale and source timestamp; generation prompt explicitly distinguishes proposals from agreed decisions and forbids invented decisions; service normalizes and validates decision collections; Android, iOS and Web consume the shared persisted notes artifact. Evidence: API `app/schemas/meeting_notes.py`, `app/services/meeting_notes.py`, `app/worker/meeting_notes.py`; shared client notes models/views. **Verification gates: 2/3 passed (66.7%).** API normalization/schema tests and asynchronous worker persistence tests pass in current-main CI. Remaining: human-reviewed validation of proposed-versus-confirmed decision precision and unsupported-decision hallucination rate on a golden transcript set. |
| P1-12 | Action items | Implemented | 100% | Partially verified | 66.7% | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | **Implementation gates: 4/4 present (100%).** Action-item schema supports owner, explicit due date, status and source timestamp; service normalizes action/task aliases and discards ambiguous relative dates rather than inventing dates; worker persists the structured artifact; all three clients consume the shared notes response. Evidence: API `MeetingActionItem`, `_normalise_point`, `_normalise_due_date`, `MeetingNotesWorker`; client notes views. **Verification gates: 2/3 passed (66.7%).** API action-item normalization and worker persistence tests pass in current-main CI. Remaining: human-reviewed owner attribution and due-date accuracy evaluation against a golden transcript set, including ambiguous/relative dates. |
| P1-13 | Open questions | Implemented | 100% | Partially verified | 66.7% | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | **Implementation gates: 4/4 present (100%).** Typed `open_questions` collection exists; generation prompt directs the model not to invent questions and to use empty arrays when none exist; service normalizes question/text aliases and empty values; Android, iOS and Web render the shared persisted notes artifact. Evidence: API `MeetingNotes`, `SYSTEM_PROMPT`, `_normalise_point`; client notes views. **Verification gates: 2/3 passed (66.7%).** API schema/normalization and worker persistence tests pass in current-main CI. Remaining: golden-set evaluation of question extraction precision/recall and false questions inferred from statements. |
| P1-14 | Risks and blockers | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Extraction quality validation. |
| P1-15 | Next steps | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Extraction quality validation. |
| P1-31 | Generalised notes contract | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Schema regression validation. |
| P2-19 | Built-in summary templates | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Template quality evaluation. |
| P2-20 | Multiple summaries per recording | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Regression testing. |
| P2-21 | User-created templates | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Owner-scoped custom notes template create, update/save and delete are merged in API PR #10 (4020594) and Web PR #9 (5b1efcf). Added accessible delete confirmation and authenticated Playwright CRUD coverage in Web PR #20 (40a37db). Built-in… |
| P2-22 | Template auto-detection with override | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-android | None identified from current row | Local deterministic template recommendation rules, explicit user override and ambiguity handling are implemented. |
| P2-23 | 1:1, sales, interview and project templates | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Scenario quality evaluation. |
| P2-24 | Stand-up, lecture, SOAP, customer and leadership templates | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Scenario quality evaluation. |
| P2-25 | Human notes combined with AI notes | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | None identified from current row | Output-quality testing. |
| P2-26 | Automatic transcription-to-summary pipeline | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-local-agent; meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligenc… | Real GPU E2E. |
| P2-28 | Follow-up email and message drafts | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Content-quality testing. |
| P2-29 | Tone and language selection | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Merged API #28 (027edc7), Android #25 (83e7238), iOS #23 (337d39f) and Web #31 (0813040); CI passed on each PR. Tone/language is persisted with notes jobs and applied to generation/retrieval across clients. Cross-client authenticated output acceptance remains; migration is committed but not applied to hosted Supabase. |

### Meeting library, sharing & export

Manage meetings, search/filter the library, organise content, share and export artefacts.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent No

| Feature ID | Feature | Code status | Implementation % | Verified? | Verification % | Primary code owner | Depends on | Evidence / next action |
|---|---|---:|---:|---|---:|---|---|---|
| P1-21 | Rename and delete meeting | Implemented | 100% | Partially verified | 75% | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web; External dependency: Supabase | **Implementation gates: 4/4 present (100%).** API exposes owner-scoped rename/delete operations; Android updates cloud and local-only records; iOS exposes meeting rename/delete actions; Web exposes the corresponding meeting actions. API PR #22, iOS PR #22 and Web PR #30 are all merged to their respective main branches. **Verification gates: 3/4 passed (75%).** All three PR CI suites passed; current-main builds/tests pass. Remaining: authenticated two-owner end-to-end acceptance proving rename/delete visibility and isolation across Android, iOS and Web, including associated audio/transcript/derived-data deletion behavior. |
| P1-22 | Basic sharing of notes | Implemented | 100% | Partially verified | 50% | meeting-intelligence-android | None identified from current row | **Implementation gates: 3/3 present (100%).** Android builds a canonical export document containing notes and transcript; it exposes the system share sheet using `Intent.ACTION_SEND` with a plain-text payload and subject; long content is guarded with a save-file fallback. Evidence: `TranscriptExport.kt`, `MeetingTools.kt` (`shareText`, `MeetingActionBar`). **Verification gates: 1/2 passed (50%).** Export rendering tests cover notes content in Markdown/plain text/JSON and current Android CI passes. Remaining: device-level share-sheet acceptance with representative notes, empty notes and long-document fallback across target Android versions. |
| P1-23 | Export transcript and notes | Implemented | 100% | Partially verified | 66.7% | meeting-intelligence-android | None identified from current row | **Implementation gates: 3/3 present (100%).** Android builds one canonical `ExportDocument` from a cloud meeting or local transcript; includes executive summary, key points, decisions, actions, questions, speaker labels and transcript; supports sharing/copying and saving through the system document picker. Evidence: `TranscriptExport.kt`, `MeetingTools.kt`, `TranscriptPdfExport.kt`. **Verification gates: 2/3 passed (66.7%).** `TranscriptExportTest.kt` validates structured content and Markdown/plain/JSON output; `TranscriptExportEdgeCasesTest.kt` covers empty transcript/title and missing-ID cases; current Android unit CI passes. Remaining: large-document and physical-device export/share acceptance, including destination-provider failures. |
| P1-24 | Markdown, PDF and JSON export | Implemented | 100% | Partially verified | 75% | meeting-intelligence-android | None identified from current row | **Implementation gates: 4/4 present (100%).** Markdown rendering, machine-readable JSON with schema version/speaker turns/notes, paginated PDF rendering and system document-provider file saving are implemented. Evidence: `TranscriptExport.kt`, `TranscriptPdfExport.kt`, `MeetingTools.kt`. **Verification gates: 3/4 passed (75%).** Markdown/plain/JSON output and export edge cases are covered by current Android unit tests and CI passes; PDF pagination/wrapping code is present. Remaining: render and inspect multi-page PDF on physical devices, including long URLs, long tokens, Unicode and page-break boundaries. |
| P2-01 | Global meeting search | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-web; meeting-intelligence-ios | Broader acceptance. |
| P2-02 | Topic, participant, customer and project search | Implemented | Not assessed | Partially verified | Not assessed | Cross-platform / owner not explicit | None identified from current row | Global meeting search supports participant, customer, project and topic filters using active owner-scoped person/account/project/topic entities linked through owner-reviewed confirmed or corrected observations. Suggested/rejected AI extrac… |
| P2-03 | Date, speaker and meeting filters | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web; meeting-intelligence-android; meeting-intelligence-ios | Cross-client date, speaker and meeting filters are merged: Android timezone-aware local-date/speaker/meeting filters, Web date/meeting/speaker query filters and iOS date/meeting/speaker search. API supports inclusive from/to dates, meeting… |
| P2-07 | Folders, tags and categories | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Full acceptance. |
| P2-08 | Audio export and shareable clips | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-web; meeting-intelligence-ios | Owner-scoped WAV/M4A clip storage, signed upload sessions, upload completion verification, clip listing, 15-minute signed download links and deletion are merged across API, Android, Web and iOS. The original source recording remains immuta… |
| P2-30 | Share-sheet handoff | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-android | meeting-intelligence-ios; meeting-intelligence-web | Platform acceptance. |
| P2-36 | Search indexing foundation | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | External dependency: Supabase | Semantic indexing is Phase 3. |

### Runtime operations & job orchestration

Queue, schedule, cancel and monitor processing jobs, workers, progress and notifications.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent Yes

| Feature ID | Feature | Code status | Implementation % | Verified? | Verification % | Primary code owner | Depends on | Evidence / next action |
|---|---|---:|---:|---|---:|---|---|---|
| P0-05 | GPU worker processing and recovery | Partial | 100% | Partially verified | 66.7% | meeting-intelligence-api | meeting-intelligence-local-agent | **Implementation gates: 5/5 present (100%).** API broker owns queue eligibility, leases, heartbeats, retry state and persistence; Local Agent claims work using the dedicated API token and signed audio URL; Faster-Whisper processor performs GPU inference; queue workers renew leases and retry transient result-delivery failures; scheduler prioritizes live/interactive work, bounds starvation and serializes GPU inference with VRAM admission control. Evidence: API `app/worker/runner.py`, `app/worker/scheduler.py`; Local Agent `worker/loop.py`, `worker/queue_worker.py`, `worker/live_processor.py`. **Verification gates: 2/3 passed (66.7%).** Current API main CI run 47760231620 passed worker/lease/scheduler tests; current Local Agent main CI run 47796251272 passed unit tests, Ruff and Windows launcher parsing. Remaining gate: run large-v3 on the target GPU with concurrent interactive work and record VRAM headroom, queue latency, throughput, worker interruption and recovery. |
| P0-07 | PC/GPU agent online-offline status | Partial | 100% | Partially verified | 75% | meeting-intelligence-api | meeting-intelligence-local-agent; meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | **Implementation gates: 4/4 present (100%).** API persists worker heartbeat records and computes fresh-online/stale-offline/unknown states; Local Agent publishes online, periodic and shutdown status; API exposes authenticated broker health/status; clients consume and display worker availability. Evidence: API `worker_heartbeat_repository.py` and `app/api/local_worker.py`; Local Agent `worker/runner.py`; Web `WorkerStatusBanner.tsx`. **Verification gates: 3/4 passed (75%).** API heartbeat tests cover upsert, no-heartbeat, fresh/stale, multi-instance and invalid-threshold behavior; API and Local Agent current-main CI pass; client CI/build evidence exists. The live Whisper query on 3 December returned zero heartbeat rows; a live worker heartbeat and online→offline transition on the owner-controlled workstation remain unverified. |
| P0-08 | Processing progress and job visibility | Implemented | 100% | Partially verified | 80% | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-web; meeting-intelligence-ios; meeting-intelligence-local-agent | **Implementation gates: 5/5 present (100%).** API job states and heartbeat/progress contract are implemented; Android maps states and avoids inventing a percentage; Web maps states and renders job progress; iOS client consumes the job state/progress contract; Local Agent/API worker heartbeat and lease state are available to the status flow. Evidence: API job/status schemas, Android `WorkspaceProgressContractTest.kt`, Web `src/app/page.tsx`. **Verification gates: 4/5 passed (80%).** API current-main tests pass; Android progress contract tests pass; iOS simulator build/contract checks pass; Web lint/typecheck/build and Phase 6 browser acceptance pass. Remaining gate: validate live worker heartbeat freshness and stale/offline transitions through an integrated client session. |
| P0-18 | Scheduler v2 and VRAM measurement | Partial | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-local-agent | Run scripts/measure_gpu_vram.py on target workstation with large-v3 plus interactive model; capture metrics and test priority behavior. |
| P1-34 | Client job cancellation | Implemented | 100% | Partially verified | 66.7% | meeting-intelligence-api | meeting-intelligence-android | **Implementation gates: 4/4 present (100%).** API exposes authenticated owner-scoped job cancellation; cancellation is idempotent for already-cancelled jobs; Android exposes cancellation during upload/processing and sends cancellation to the API; worker/job state handles cancellation as terminal. Evidence: API `app/api/transcriptions.py`, `tests/test_transcription_jobs.py`; Android `WorkspaceBackend.cancelCloudJob` and `ViewModels.kt`. **Verification gates: 2/3 passed (66.7%).** API tests cover queued cancellation and repeat cancellation; current API pytest and Android CI pass. Remaining: race-condition acceptance for cancel-vs-claim, cancel-vs-complete, upload-in-progress and worker lease expiry, including confirmation no orphaned audio/job state remains. |
| P2-27 | Completion and failure notifications | Partial | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | API enqueues deduplicated owner-scoped notifications only for terminal transcription success/failure; retryable failures do not notify. iOS exposes an authenticated notification inbox with mark-read/dismiss. Remaining: validate terminal ev… |

### Privacy, security & platform controls

Identity, isolation, RLS, consent, retention, processing-mode controls and secure data handling.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent No

| Feature ID | Feature | Code status | Implementation % | Verified? | Verification % | Primary code owner | Depends on | Evidence / next action |
|---|---|---:|---:|---|---:|---|---|---|
| P0-03 | Migrations, RLS and storage policies | Implemented | 100% | Partially verified | 80% | meeting-intelligence-api | External dependency: Supabase | **Implementation gates: 5/5 complete (100%).** Current API main contains the versioned migrations, owner-scoped RLS policies, private `meeting-audio` bucket provisioning, signed-upload URL flow and least-privilege Storage/database boundaries. **Verification gates: 4/5 passed (80%).** API main CI run 47760231620 passed migration-version uniqueness, local Supabase Phase 0 security/RLS acceptance, two-owner isolation and signed-upload URL contract checks. The dedicated two-hour signed-upload expiry/cleanup soak was skipped on that run; retain this as the outstanding verification gate before treating the full upload-expiry lifecycle as closed. |
| P0-14 | Privacy copy matches processing | Implemented | 100% | Partially verified | 75% | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-ios; meeting-intelligence-api | **Implementation gates: 4/4 present (100%).** Android Shared GPU upload disclosure, Web transfer-consent checkbox, iOS upload-consent dialog and cross-client notes-transfer disclosure are present in current main. Evidence: Android `TranscribeScreen.kt`; Web `src/app/page.tsx`; iOS `RecordingView.swift` and `MeetingDetailView.swift`. **Verification gates: 3/4 passed (75%).** Android `SensitiveLoggingContractTest.kt` is present and current Android unit CI passed; iOS simulator build/contract checks and Web production build/browser CI passed. Remaining gate: authenticated cross-client E2E proving cancel means no transfer and accept triggers only the disclosed transfer; Android emulator acceptance is still queued. |
| P0-15 | Feature flags and release configuration | Implemented | 100% | Partially verified | 66.7% | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | **Implementation gates: 5/5 present (100%).** API defines optional feature flags and enforces them at protected endpoints; it fails closed when notes/assistant inference dependencies or owner configuration are missing; Android, iOS and Web fetch and apply the shared flags; cloud inference remains disabled unless explicitly enabled. Evidence: API `tests/test_feature_flags.py`, `tests/test_feature_flag_enforcement.py`, and client flag consumers. **Verification gates: 2/3 passed (66.7%).** Current API main run 47760231620 passed the full pytest suite, including fail-closed flag enforcement; current Android/iOS/Web CI validates the client builds/contracts. Remaining gate: authenticated runtime acceptance proving each disabled feature is inaccessible through every client and direct API path. |
| P0-22 | Port hardening fixes to iOS | Partial | Not assessed | Partially verified | Not assessed | meeting-intelligence-ios | None identified from current row | Run device-lock/reboot, session restore/refresh/logout, interrupted recording recovery and secure-storage checks on a physical iPhone; compare the same flows with Android. Automated source-level security guard is now on main. Keep Keychain… |

### Privacy, security & processing controls

Identity, isolation, RLS, consent, retention, processing-mode controls and secure data handling.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent Yes

| Feature ID | Feature | Code status | Implementation % | Verified? | Verification % | Primary code owner | Depends on | Evidence / next action |
|---|---|---:|---:|---|---:|---|---|---|
| P1-25 | Local-only processing | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-android | None identified from current row | Network-level privacy verification. |
| P1-26 | Optional Shared GPU processing | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-android | meeting-intelligence-api; meeting-intelligence-local-agent | End-to-end privacy validation. |
| P1-27 | Optional cloud processing with consent | Partial | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android | Keep cloud inference disabled until owner approval; define provider, data sent, retention, region and fallback policy; implement explicit consent and negative tests before enabling. |
| P1-28 | Authentication, isolation, encryption and RLS | Partial | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; External dependency: Supabase | API PR https://github.com/SaurabhT2/meeting-intelligence-api/pull/26. CI run 47355092802 passed all configured jobs. Local synthetic acceptance covers owner isolation and signed-URL-only Storage access; no production database, object, key … |
| P1-29 | Retention and live-chunk cleanup | Partial | Not assessed | Not verified | Not assessed | meeting-intelligence-api | External dependency: Supabase | Server-side live-chunk retention worker, repository queries, guarded terminal-session deletion and orphan cleanup are implemented; non-production retention acceptance remains. |
| P2-31 | Privacy centre and data-flow view | Pending | Not assessed | Not verified | Not assessed | Cross-platform / owner not explicit | meeting-intelligence-api | User-facing privacy centre. |
| P2-32 | Consent kit and participant notification | Partial | Not assessed | Partially verified | Not assessed | meeting-intelligence (central governance) | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Participant consent kit and legal review. |
| P2-33 | Independent audio/transcript/embedding retention | Pending | Not assessed | Not verified | Not assessed | meeting-intelligence-api | External dependency: Supabase | Independent policies and cleanup. |
| P2-34 | Export-all and delete-all | Pending | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Account-wide operations. |
| P2-35 | Explicit local-only mode UX | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-android | meeting-intelligence-api | Android PR #25 merged (83e7238), with persistent local-only choice, sync exclusion, local history visibility and live-chunk streaming disabled; PR CI passed. Main-branch build passed in run 47729804265; its emulator-acceptance job was cancelled. Cross-platform privacy acceptance remains open. |

### Quality, evaluation & acceptance

Golden datasets, test harnesses, quality measurement and acceptance evidence.

**Platform support:** Android No · iOS No · Web No · API Yes · Local Agent Yes

| Feature ID | Feature | Code status | Implementation % | Verified? | Verification % | Primary code owner | Depends on | Evidence / next action |
|---|---|---:|---:|---|---:|---|---|---|
| P0-20 | Golden-meeting evaluation set | Partial | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-local-agent | Add consent-cleared or synthetic audio, approve language coverage, add human reference transcripts/annotations and execute ASR evaluation. |

### AI assistant, retrieval & evaluation

Meeting Q&A, cross-meeting search, grounded answers, retrieval, abstention, evaluation and assistant governance.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent Yes

| Feature ID | Feature | Code status | Implementation % | Verified? | Verification % | Primary code owner | Depends on | Evidence / next action |
|---|---|---:|---:|---|---:|---|---|---|
| P3-01 | Ask questions about one meeting | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web; meeting-intelligence-local-… | Full client-to-local-GPU E2E. |
| P3-02 | Ask across permitted meetings | Partial | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | External dependency: Supabase; meeting-intelligence-local-agent | Full-library Ask now enumerates owner-scoped meeting IDs using bounded PostgREST pages. A durable index-only job can be queued through `POST /api/v1/assistant/index` for up to 1,000 meetings; the worker embeds changed chunks without invoki… |
| P3-03 | Evidence-linked answers | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Citation precision evaluation. |
| P3-04 | Click evidence to play source audio | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-ios | Physical-device E2E. |
| P3-05 | Abstain without sufficient evidence | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | None identified from current row | Broader hallucination evaluation. |
| P3-06 | Save answers as notes/reports | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Regression testing. |
| P3-07 | Reports from selected meetings | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web; meeting-intelligence-android; meeting-intelligence-ios | Selected-meeting report flow is implemented across Web, Android and iOS (1–20 meeting selection, report generation, citations and share/save behavior); API `POST /api/v1/assistant/reports` builds owner-scoped evidence for each selected meeting and returns grounded citations. iOS WorkspaceView now includes the selected-meeting report panel and calls the report API. Keep Partially verified pending authenticated 1/5/20-meeting local-model E2E, citation review and device/browser acceptance. |
| P3-08 | Semantic search | Partial | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | External dependency: Supabase; meeting-intelligence-local-agent | API PR https://github.com/SaurabhT2/meeting-intelligence-api/pull/27. Run 47354475047 passed the added index endpoint, 1,000-meeting bound, index-worker and unchanged-content idempotency tests. Next gate is local Ollama indexing and retrie… |
| P3-09 | Hybrid lexical/vector retrieval | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | External dependency: Supabase | Retrieval quality evaluation. |
| P3-10 | Multilingual semantic retrieval | Pending | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-local-agent | Multilingual embedding validation. |
| P3-11 | Real-time meeting Q&A | Deferred | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Future capability. |
| P3-12 | Ask while recording | Deferred | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Future capability. |
| P3-13 | Detect unanswered questions | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web; meeting-intelligence-android; meeting-intelligence-ios | API analysis now retains backward-compatible unanswered-question strings and returns structured per-finding evidence references, validating at least one known evidence ID per finding. Web and Android surface unanswered questions; iOS selected-meeting analysis is implemented in PR #27 and displays unanswered questions with supporting citations. API PR #41 merged as `37f75519a26ee6fb06629836da727115626d6e0a`; CI run 47780671312 passed Ruff/pytest, browser acceptance, P6 location acceptance and Phase 0 security acceptance. Remaining verification: human-reviewed meeting corpus, local-model quality and per-finding evidence navigation acceptance. |
| P3-14 | Contradiction detection | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web; meeting-intelligence-android; meeting-intelligence-ios | API analysis now returns backward-compatible contradiction strings plus structured evidence pairs requiring at least two distinct known evidence IDs. Web and Android already surface potential contradictions; iOS now displays contradiction findings alongside unanswered questions and supporting citations (PR #29 merged as `7315ef9fa9af9598fc7beb20ce98c4322d514e2f`). API PR #41 merged as `37f75519a26ee6fb06629836da727115626d6e0a`; CI run 47780671312 passed quality/tests, browser, P6 and Phase 0 security acceptance. Remaining verification: human-reviewed conflict corpus, local-model precision/recall and physical-device acceptance. |
| P3-15 | Retrieval permissions and isolation | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | External dependency: Supabase | Cross-owner retrieval isolation tests now cover per-meeting Q&A, assistant job lookup, vector chunk search and saved assistant answer list/delete operations. Foreign-owner evidence is not returned and the Q&A service is not invoked with fo… |
| P3-16 | Evaluation harness | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | None identified from current row | Evaluation scores citation provenance precision and annotated citation recall, contradiction evidence-pair precision/recall/F1, category precision/recall/F1, abstention and p50/p95 latency. Added configurable quality/latency gates and a local OpenAI-compatible model prediction runner defaulting to localhost Ollama. API PR #36 merged as `14fc28f407bfb568a2779560581f0a32de7a66b7`; CI run 47779279189 passed quality/tests, browser acceptance, P6 location acceptance and Phase 0 security acceptance. Golden fixtures remain synthetic and human-review-required. Remaining verification: run on a human-reviewed meeting corpus and approve thresholds. |
| P3-17 | Prompt versioning and output validation | Implemented | Not assessed | Verified | Not assessed | meeting-intelligence-api | None identified from current row | Current API main: app/services/meeting_qa.py exposes PROMPT_VERSION; tests/test_meeting_qa.py includes test_qa_prompt_version_is_returned_with_verified_response and rejects unknown/mismatched citations. Both are included in API main run 47760231620, whose Quality and tests job passed. Human-reviewed model-quality evaluation remains separately tracked under P3-16. |
| P3-18 | Interactive job priority | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-local-agent | API scheduler retains interactive assistant priority but now bounds a continuously busy assistant streak to 3 successful jobs before giving lower-priority notes/batch queues first claim; lower queues rotate after service and assistant work resumes if they are empty. Local Agent scheduler continues to prioritize live chunks and bounds batch starvation with a 3-job priority streak. These remain separate execution pools, not a single global cross-process queue. API PR #38 and fairness fix PR #46 merged; PR #46 merge commit `cd3394a8a33fe06ba1c9c50f13b89947f3f853d4`, CI run [47796470413](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/47796470413) passed (633 tests, Ruff lint/format, Web browser acceptance, Supabase location and Phase 0 security acceptance). Local Agent PR #2/#3 and sustained-contention test PR #7 merged; PR #7 merge commit `b33ca74339ca3ccfb8ebe5d42a65d0ae038ea9f6`, CI run [47796251272](https://github.com/SaurabhT2/meeting-intelligence-local-agent/actions/runs/47796251272) passed. Its deterministic 80-dispatch test with both live and batch queues backlogged verifies 60 live and 20 batch dispatches (batch gets a turn every fourth dispatch). Remaining verification: run both actual workloads concurrently on the target workstation and record cross-pool queue wait, p50/p95 latency, VRAM headroom and priority behavior under load; unit/synthetic contention tests do not establish real-device performance or cross-process GPU arbitration. |
| P3-19 | Optional cloud model | Pending | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Explicit Phase 0 decision and consent model. |

### Personal, people & relationship memory

Longitudinal memory about the user, people, customers, projects and interaction history.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent No

| Feature ID | Feature | Code status | Implementation % | Verified? | Verification % | Primary code owner | Depends on | Evidence / next action |
|---|---|---:|---:|---|---:|---|---|---|
| P4-01 | Personal Executive Memory | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web; meeting-intelligence-android; meeting-intelligence-ios | Full workflow validation. |
| P4-02 | People Memory | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Broader extraction evaluation. |
| P4-03 | Customer and Account Memory | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Entity matching improvements. |
| P4-04 | Project Memory | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Project-context validation. |
| P4-05 | Relationship Graph | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Relationship quality evaluation. |
| P4-06 | Interaction Timeline | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Full ingestion E2E. |
| P4-17 | Historical context retrieval | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Retrieval quality evaluation. |
| P4-18 | Daily and weekly briefings | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Real-data quality validation. |
| P4-19 | Customer and account briefing | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Customer scenario testing. |
| P4-20 | Meeting preparation assistant | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | End-to-end acceptance. |

### Decision, commitment & action intelligence

Decision and commitment ledgers, ownership, lifecycle, actions, reminders and follow-through.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent No

| Feature ID | Feature | Code status | Implementation % | Verified? | Verification % | Primary code owner | Depends on | Evidence / next action |
|---|---|---:|---:|---|---:|---|---|---|
| P2-37 | My Actions with reminders | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Cross-client reminder acceptance. |
| P4-07 | Decision Ledger | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web; meeting-intelligence-android; meeting-intelligence-ios | End-to-end user acceptance. |
| P4-08 | Decision ownership and approval | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Workflow acceptance. |
| P4-09 | Decision lifecycle | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Lifecycle regression tests. |
| P4-10 | Decision revision/reversal history | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Full UI acceptance. |
| P4-11 | Decision contradiction detection | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Current API main implements detect_decision_conflict in app/services/executive_insights.py; tests/test_executive_insights_service.py covers antonym, negation and value-mismatch candidates and passed in run 47760231620. Web conflict inbox exists, but current Web CI runs only Phase 6 browser acceptance; full authenticated Phase 4 UI acceptance has not run. |
| P4-12 | Commitment Ledger | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Full application E2E. |
| P4-13 | Commitment owner, recipient and due date | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Extraction quality testing. |
| P4-14 | Commitment status and carry-forward | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Cross-meeting acceptance. |
| P4-15 | Commitment closure verification | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Real-meeting validation. |
| P4-16 | Pending decision dashboard | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-web | meeting-intelligence-api | Current API main exposes the owner-scoped decision dashboard and tests it in tests/test_executive_insights_api.py; Web memory UI includes the Pending decision dashboard. API main pytest passed in run 47760231620. The authenticated Phase 4 Playwright scenario exists but is not selected by the Web main CI workflow, so full UI acceptance remains open. |
| P4-21 | Strategic priority tracking | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Current API main implements priority lifecycle and status history in app/api/executive_insights.py and repository/service layers; tests/test_executive_insights_api.py and tests/test_executive_insights_service.py run in API main CI 47760231620. Web priorities UI exists; authenticated Phase 4 browser acceptance is not run by current Web CI. |
| P4-22 | Promise-to-delivery tracking | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Current API main implements promise-to-delivery analytics in app/services/executive_insights.py and app/api/executive_insights.py; service/API tests run in API main CI 47760231620. Web /delivery UI exists; current browser CI does not execute the authenticated Phase 4 delivery scenario. |
| P4-23 | Cross-meeting risk detection | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Current API main implements cross-meeting risk detection and review persistence in app/services/executive_insights.py and app/api/executive_insights.py; tests run in API main CI 47760231620. Web risk-review UI exists; authenticated Phase 4 browser acceptance is not part of the current Web CI selection. |
| P4-24 | Commitment escalation suggestions | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Current API main implements escalation suggestions and review-only state in app/services/executive_insights.py and app/api/executive_insights.py; tests run in API main CI 47760231620. Web escalation UI exists; authenticated Phase 4 browser acceptance is not part of current Web CI. |
| P4-25 | Memory correction, export and deletion | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Final privacy UX and retention acceptance. |
| P4-26 | Persistent speaker voiceprints | Not implemented | Not assessed | Not verified | Not assessed | meeting-intelligence (central governance) | meeting-intelligence-api; meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Separate opt-in, consent, deletion and legal review. |

### Agentic workflows & integrations

Specialist agents, orchestration, external systems, approved execution, MCP, webhooks and audit/rollback.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent No

| Feature ID | Feature | Code status | Implementation % | Verified? | Verification % | Primary code owner | Depends on | Evidence / next action |
|---|---|---:|---:|---|---:|---|---|---|
| P5-01 | Meeting Agent | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation and workflow acceptance. |
| P5-02 | Executive Agent | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation and workflow acceptance. |
| P5-03 | Account Agent | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation and workflow acceptance. |
| P5-04 | Project Agent | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation and workflow acceptance. |
| P5-05 | Decision Agent | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation and workflow acceptance. |
| P5-06 | Commitment Agent | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation and workflow acceptance. |
| P5-07 | Follow-up Agent | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation and workflow acceptance. |
| P5-08 | Briefing Agent | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation and workflow acceptance. |
| P5-09 | Research Agent | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation and workflow acceptance. |
| P5-10 | Workflow and Escalation Agents | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation, tool-permission tests and complete agent workflow acceptance. |
| P5-11 | My Actions dashboard | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | API provides the owner-scoped dashboard and action/approval lifecycle; Web and Android dashboards are implemented. iOS now refreshes the unified dashboard on bootstrap, magic-link sign-in, manual refresh and pull-to-refresh via `WorkspaceStore.reload()`. The refresh fix merged as iOS PR #26 (commit `292e92ff8d9a3cdc19f82a92ef8d65ba176cceca`); iOS CI run 47775789896 passed Swift syntax, security/contract checks, DST test and simulator build. Keep Partially verified pending authenticated two-user cross-client lifecycle and physical-device acceptance. |
| P5-12 | Due-date reminders and push notifications | Partial | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Android includes notification preferences, FCM token registration/rotation/unregister and permission flow. API includes optional Firebase HTTP v1 sender, owner push-preference/subscription checks and terminal-event delivery; iOS includes i… |
| P5-13 | Calendar integration | Partial | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Real Calendar OAuth integration. |
| P5-14 | Email integration | Partial | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Provider OAuth and approved email sending. |
| P5-15 | Task manager integration | Partial | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | None identified from current row | Working task/project provider adapters. |
| P5-16 | CRM integration | Partial | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | One working CRM connector. |
| P5-17 | Approved follow-up execution | Partial | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android | Android expiry-aware approve/reject UI, optional rejection reason and server-authoritative decisions are implemented; authenticated live API execution acceptance remains. |
| P5-18 | Automatic commitment carry-forward | Partial | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | meeting-intelligence-web | Current API main exposes an explicit user-triggered carry-forward operation in the commitments API/repository; Web Commitment Ledger provides a Carry forward action. This is reviewed/manual carry-forward, not automatic carry-forward. API commitment and repository tests are included in main CI run 47760231620; unattended automatic carry-forward remains unimplemented. |
| P5-19 | ICS export and reminders | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | External calendar sync. |
| P5-20 | Webhooks and external API | Partial | Not assessed | Partially verified | Not assessed | meeting-intelligence-api | External dependency: Supabase | DNS-pinned HTTPS webhook delivery, TLS verification, HMAC signing, stable idempotency, retry classification and local TLS/SSRF acceptance tests are implemented and merged. Public DNS/TLS/external delivery acceptance remains. |
| P5-21 | MCP server | Implemented | Not assessed | Not verified | Not assessed | meeting-intelligence-api | None identified from current row | External MCP client integration and security acceptance. |
| P5-22 | Approval, audit and rollback | Partial | Not assessed | Not verified | Not assessed | meeting-intelligence-api | meeting-intelligence-android | Android per-action audit and execution-attempt history, rollback proposal with required reason and idempotency key are implemented; live rollback/failure-recovery acceptance remains. |

### Location & contextual intelligence

Consent-based location, venue, meeting context, travel timeline and location data lifecycle.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent No

| Feature ID | Feature | Code status | Implementation % | Verified? | Verification % | Primary code owner | Depends on | Evidence / next action |
|---|---|---:|---:|---|---:|---|---|---|
| P6-01 | Optional recording location tagging | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-api | Complete cross-platform acceptance and map the 590-scenario QA cases to the final integrated build. |
| P6-02 | Exact GPS or approximate locality | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-api | Complete Android/browser permission matrix and negative tests proving exact coordinates are never sent without both consent layers. |
| P6-03 | Venue identification | Partial | Not assessed | Partially verified | Not assessed | meeting-intelligence-android | meeting-intelligence-ios; meeting-intelligence-web; meeting-intelligence-api | Saved owner-scoped venue library, proximity suggestions and explicit user application are implemented on Android, iOS, Web and API. Manual/user-confirmed venue identification is the current scope; automatic reverse geocoding remains intent… |
| P6-04 | Location map on meeting record | Partial | Not assessed | Partially verified | Not assessed | meeting-intelligence-android | meeting-intelligence-ios; meeting-intelligence-web; meeting-intelligence-api | Provider-free in-record map plotting and explicitly disclosed external-map handoff are implemented on Android, iOS, Web and API. The plot loads no third-party basemap tiles. API local location acceptance and platform CI pass. Physical-devi… |
| P6-05 | Start/end location snapshots | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-api | Complete device/browser end-to-end tests, including denied permission, timeout and duplicate/idempotency behavior. |
| P6-06 | Location-based meeting search/history | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-api | Run authenticated cross-user search isolation and client acceptance tests. |
| P6-07 | Associate location with customer/project | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-api | Complete two-user association isolation and unlink edge-case acceptance. |
| P6-08 | Location-aware briefing and conference/offsite mode | Partial | Not assessed | Partially verified | Not assessed | meeting-intelligence-android | meeting-intelligence-ios; meeting-intelligence-web; meeting-intelligence-api | Conference/offsite event creation, explicit meeting attach/detach and per-day event-time-zone briefing are implemented across Android, iOS, Web and API. API and Android regression tests cover spring-forward/fall-back DST boundaries; iOS pr… |
| P6-09 | Travel meeting timeline | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-api | Validate ordering/time-zone behavior and user-facing timeline on integrated clients. |
| P6-10 | Export and delete location metadata independently | Implemented | Not assessed | Partially verified | Not assessed | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-api | Complete authenticated client E2E and verify deletion leaves meeting audio, transcript, notes and commitments untouched. |

## 5. Current implementation roll-up

| Code status | Feature count |
|---|---:|
| Implemented | 125 |
| Partial | 36 |
| Pending | 9 |
| Deferred | 2 |
| Not implemented | 1 |
| **Total** | **173** |

These are code/inventory states, not a release-readiness score. The verification column in each capability section is the separate evidence view.

### Fresh verification roll-up

| Verification status | Feature count |
|---|---:|
| Verified | 3 |
| Partially verified | 71 |
| Not verified | 99 |
| **Total** | **173** |

The verification bar is deliberately stricter than “PR merged” or “repository CI green.” Verified means current-main, feature-specific evidence exists at the layer the feature claims. A passing API unit test can support partial verification when client integration or acceptance remains open.

## 6. Fresh 173-feature reconciliation — 7 December 2026

All 173 feature rows above were re-read against the current `main` source trees of the six repositories listed above. The previous roll-up (113 Implemented / 48 Partial / 9 Pending / 2 Deferred / 1 Not implemented) did not match the 173 feature rows on central `main`; the row-level counts before this audit were 118 / 43 / 9 / 2 / 1. The row-level status was recalculated rather than copying the old roll-up.

The following implementation-status corrections were made after inspecting current code and contracts:
- **P0-17 Documentation matches code:** downgraded to Partial. The current parity-scorecard documents disagree about whether the starting score is approved; the score remains provisional.
- **P0-21 Parity scorecard baseline:** downgraded to Partial / Not verified. Owner approval of the weights is recorded, but the feature × client evidence matrix and approved starting score are not complete.
- **P1-16 Timestamp-linked notes:** upgraded to Implemented. Current Android, iOS and Web clients all contain timestamp-to-source-audio navigation, backed by API timestamped-note data. Verification remains Partial because the full authenticated, physical-device cross-client acceptance is incomplete.
- **P1-35 Split MainActivity into per-screen files:** upgraded to Implemented after re-reading Android main. `MainActivity.kt` is 52 lines; PR #27 is merged and current-main unit tests/lint/APK/alignment passed. Emulator acceptance remains queued, so verification stays Partially verified.
- **P5-11 My Actions dashboard:** upgraded to Implemented after merging the iOS initial-load refresh fix (PR #26, commit `292e92ff8d9a3cdc19f82a92ef8d65ba176cceca`). iOS CI run 47775789896 passed; authenticated two-user cross-client acceptance remains open, so verification stays Partially verified.
- **P3-07 Reports from selected meetings:** upgraded to Implemented after re-reading current API, Web, Android and iOS main. The iOS selected-meeting report panel is present and calls the owner-scoped report API; 1–20 meeting selection and citations are implemented across clients. Local-model end-to-end, citation-quality and device/browser acceptance remain open, so verification stays Partially verified.
- **P5-18 Automatic commitment carry-forward:** downgraded to Partial. Current implementation is an explicit, user-triggered carry-forward action; it is not unattended automatic carry-forward.

Verification corrections:
- **P0-03** now cites current API main run 47760231620. Migration reset, local security/RLS, storage provisioning and signed-upload URL contract passed; the separate two-hour expiry soak was skipped.
- **P0-14 and P0-15** are Partially verified, not Verified: source code and API/client contracts exist, but full cross-client authenticated acceptance is absent.
- **P0-16** is Verified from the explicit approval record for all 11 owner decisions in `docs/decisions/phase0-owner-decisions.md`.
- **P0-21** is Not verified.
- **P3-17** remains Verified at the API prompt-version/output-validation contract layer; human-reviewed model-quality evaluation remains separate.
- **P4-11, P4-16, P4-21, P4-22, P4-23 and P4-24** are Partially verified. API/service tests pass on current main, but the Web CI workflow does not execute the authenticated Phase 4 browser suite.

### Test-traceability audit (supporting evidence, not a status source)

The current `trackers/test-traceability.csv` contains 590 scenario rows. Reconciliation against current main trees found:
- 156 scenario rows point to test file paths present on current main.
- 22 rows are marked `REMAP_REQUIRED`.
- 412 rows have `NO_TEST_MAPPING`.
- 413 rows carry `NOT_RUN` in the execution-status field; the other execution labels refer to older run IDs and are not accepted as current-main CI evidence without rechecking.
- Four current feature IDs are absent from the scenario inventory: P3-11, P3-12, P3-13 and P3-14.
- Two IDs appear in the scenario inventory but not in the canonical 173-feature register: P5-23 and P5-24.

This means the 590-scenario file is not yet a complete, reliable 173-feature coverage map. It has not been used to infer that an unmapped feature is unimplemented; it is treated as a test-mapping debt register. The next QA task is to remap the 412 unmapped and 22 stale-path scenarios, add the four missing feature IDs, and resolve the two extra IDs.

## 7. Known system-level acceptance gates

These cross-cutting dependencies must remain visible even when individual code rows are marked Implemented:

1. **Production API and release configuration:** approved API endpoint, production health and signed client smoke tests remain a release gate. No Vercel preview or production deployment is authorized by this tracker.
2. **Live transcription:** authenticated consent-cleared audio plus a live GPU worker run is required for full live-chunk end-to-end acceptance.
3. **Local Agent runtime:** API broker configuration and deployment, worker token, enabled feature flags, reachable host and fresh heartbeat are required before live worker acceptance.
4. **GPU performance:** large-model inference, VRAM headroom, concurrency and contention need target-workstation measurements.
5. **Multilingual ASR and diarisation:** reviewed real-audio benchmarks and speaker-attribution accuracy remain distinct from unit tests.
6. **Retention:** retention cleanup must remain disabled until terminal-chunk and final-transcript-marker acceptance is complete; do not promise a fixed retention period unless enforced.
7. **Security:** local two-owner RLS/Storage tests are evidence, but provider-level encryption/key-management evidence and the outstanding Auth hardening owner decision remain separate.
8. **Cross-client acceptance:** CI/build evidence does not replace authenticated multi-user browser acceptance or signed physical-device acceptance.

## 8. Maintenance rules

- This file is the **single operational source of truth** for product, platform, capability and feature status.
- The former `partial-feature-acceptance-matrix.md` is superseded and is not a live status source. Acceptance criteria, evidence, blockers and next actions must be maintained in the relevant feature row in this register.
- Never publish a separate feature total, implementation percentage or phase summary unless it is derived from these 173 rows at the time of reporting.
- Update the capability mapping and feature row in the same change whenever scope, ownership, dependencies, code status or acceptance evidence changes.
- Keep **Code status**, **Verified?**, and **Depends on** as independent fields.
- Do not mark a platform Yes merely because an API exists; record an explicit client repository mapping or a verified client integration.
- Do not mark a feature Verified solely because it is merged or CI passed. Use the acceptance definition above.
- The 590-scenario automation register, parity rationale and dated reports are supporting evidence only; they do not override this register.
- Any feature that does not fit a capability must be assigned to an existing capability or trigger an explicit capability taxonomy change. Do not leave orphan feature IDs.
- Refresh the repository HEAD baseline when the six repository heads are audited again.

## 9. Source and mapping caveats

- The 173 feature IDs and descriptions remain the canonical scope. Their Code status and Verified? values were re-evaluated against the current-main source trees and the current CI evidence listed in section 3; old PR merge labels and old test-run IDs were not treated as current acceptance proof.
- Capability groupings are a product taxonomy layer added for this top-down view. They are mappings of the existing features, not a claim that a new feature was implemented.
- Platform Yes/No is based on explicit client repository ownership/dependency in the inventory. No is a mapping gap unless the feature evidence explicitly establishes non-support.
- Verification is based on current-main, feature-specific evidence. Repository-wide build/test success is supporting evidence only; missing client/device, authenticated UI, real-model, production or human-reviewed acceptance keeps the feature Partially verified or Not verified.
