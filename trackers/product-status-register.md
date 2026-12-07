# Meeting Intelligence — Product Status Register

**Single operational source of truth**  
**Branch:** `main`  
**Baseline:** 5 December 2026  
**Scope:** Product → platforms → capabilities → features → code / verification / dependencies

> This file replaces the separate live feature, phase, parity and security status views. Feature-level status must be maintained here. Supporting historical evidence may remain archived, but it must not become a competing status source.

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

### Repository baseline

All six repositories were recorded on `main` in the 5 December 2026 repository audit. These SHAs are the recorded baseline, not a fresh CI or production-health certification.

**Re-checked 6 December 2026:** only Android's HEAD had moved (`bf4934f` → `5428131`, PR #24). Its latest `main` CI run (47656940586) passed both `build` and the self-hosted `emulator-acceptance` job, replacing the failed run 47490167713 recorded on 5 December. No feature status or verification value was changed by this re-check. See the [code repository review](../docs/reviews/code-repositories-review-2026-12-06.md).

| Repository | Branch | Recorded HEAD |
|---|---|---|
| meeting-intelligence-android | main | `5428131e38febae89319f076a9f65ee05e5ffe53` |
| meeting-intelligence-ios | main | `5e16fa5f8af06be9c9d2eaf4c64ddf1b6caaff49` |
| meeting-intelligence-web | main | `c6bc39ee4e0f7d34205c72453c7a6460030290a8` |
| meeting-intelligence-api | main | `2c0f1a360edc7c8571ac7f2918eb790bd7872f44` |
| meeting-intelligence-local-agent | main | `e3a91a5fb5ba5588c981801231539119dec54867` |
| meeting-intelligence | main | Central governance repository |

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

| Feature ID | Feature | Code status | Verified? | Primary code owner | Depends on | Evidence / next action |
|---|---|---|---|---|---|---|
| P0-06 | Production API configuration | Partial | Not verified | meeting-intelligence-api | meeting-intelligence-web; meeting-intelligence-android; meeting-intelligence-ios; External dependency: Vercel | Approve a non-preview API hostname, configure release environments, and validate connectivity on all clients without enabling Vercel preview deployments. |
| P0-09 | Structured error reporting | Implemented | Partially verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | API structured error envelope is parsed by Android, Web and iOS clients with stable code, safe message, retryability, request ID and HTTP status preserved. Failure-path recovery and end-to-end support workflow validation remain acceptance … |
| P0-10 | Android CI, lint, unit tests, APK and alignment | Implemented | Partially verified | meeting-intelligence-android | None identified from current row | Run final Phase 0-5 acceptance and instrumentation on the frozen branch head. |
| P0-11 | iOS and Web integration verification | Partial | Partially verified | meeting-intelligence-web | meeting-intelligence-ios | Re-run the credential-gated Playwright suite with two isolated test users and execute sign-in, upload, transcript and owner-isolation flows against an approved test API; complete the matching signed iPhone smoke test. |
| P0-13 | Document processing data flows | Implemented | Partially verified | Cross-platform / owner not explicit | Cross-platform; no single repository owner | Per-client Android local/Shared GPU, Web upload, iOS upload, local worker, notes/assistant inference endpoint and live-chunk retention flows are documented and reconciled with current main code. Private worker endpoint location is explicit… |
| P0-17 | Documentation matches code | Implemented | Partially verified | Cross-platform / owner not explicit | Cross-platform; no single repository owner | Cross-repository API contract, environment, migration, README and native-build consistency audit completed on 1 Dec 2026. Runtime endpoint health/release approval is separately tracked under P0-06. |
| P1-35 | Split MainActivity into per-screen files | Partial | Partially verified | meeting-intelligence-android | None identified from current row | Sign-in, brand mark, overview/live transcript, transcription, History, Ask meetings, workspace navigation and the 313-line workspace root composable are extracted into dedicated Kotlin files. `MainActivity.kt` is reduced to 308 lines and r… |

### Product governance & parity

Product decisions, product-wide parity baselines and governance artefacts.

**Platform support:** Android No · iOS No · Web No · API No · Local Agent No

| Feature ID | Feature | Code status | Verified? | Primary code owner | Depends on | Evidence / next action |
|---|---|---|---|---|---|---|
| P0-16 | Record Phase 0 decisions | Implemented | Not verified | meeting-intelligence (central governance) | None identified from current row | All 11 owner decisions approved and recorded in docs/decisions/phase0-owner-decisions.md; use approved constraints for downstream work. |
| P0-21 | Parity scorecard baseline | Implemented | Verified | Cross-platform / owner not explicit | None identified from current row | Proposal: https://github.com/SaurabhT2/meeting-intelligence/blob/main/trackers/archive/parity-scorecard-proposal.md. After approval, produce the feature × client evidence matrix using the canonical 173-feature inventory, CI/device evidence and sou… |

### Meeting capture, live sessions & recovery

Create or import recordings, capture live audio, preserve work offline and recover/synchronise sessions.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent Yes

| Feature ID | Feature | Code status | Verified? | Primary code owner | Depends on | Evidence / next action |
|---|---|---|---|---|---|---|
| P0-01 | Android live transcription V1 | Partial | Partially verified | meeting-intelligence-android | meeting-intelligence-api | Run live transcription on supported Android versions and at least two device classes; validate capture, chunk upload, live text and final transcript. |
| P0-02 | Live-chunk backend E2E | Partial | Partially verified | meeting-intelligence-api | External dependency: Supabase; meeting-intelligence-android; meeting-intelligence-local-agent | Run scripts/accept_live_chunk_pipeline.py and verify session closure, language, all chunks succeeded with non-empty text, and Android final transcript. |
| P0-04 | Offline recording and upload recovery | Partial | Partially verified | meeting-intelligence-android | meeting-intelligence-api | Exercise process death, offline/online transition, retry exhaustion, cancellation and imported content URI persistence on devices. |
| P0-12 | Crash reporting and recording recovery | Implemented | Partially verified | meeting-intelligence-android | meeting-intelligence-api | Android PR #29 merged (ab285dc); PR CI 47730219770 passed and the main build job in run 47730595370 passed. A durable active-recording marker is cleared on normal service teardown and detected on next launch; potentially incomplete audio is preserved and never auto-uploaded. The emulator-acceptance job was cancelled; physical force-stop/kill and MediaRecorder file-integrity acceptance remains. |
| P0-19 | Server-side live-chunk retention | Partial | Partially verified | meeting-intelligence-api | External dependency: Supabase | Run non-production marker-to-retention acceptance; keep cleanup disabled until acceptance and approval. |
| P1-01 | Native recording, pause/resume/background capture | Implemented | Not verified | meeting-intelligence-android | None identified from current row | Real-device acceptance matrix. |
| P1-02 | Import existing audio | Implemented | Not verified | meeting-intelligence-android | None identified from current row | Format and file-size acceptance. |
| P1-03 | Offline recording and reliable upload/sync | Partial | Partially verified | meeting-intelligence-android | meeting-intelligence-api | Code and CI are complete. After the Samvad hold is lifted, exercise airplane-mode recording, process death, reconnect, retry/backoff, duplicate sync, cancellation and imported content-URI persistence. |
| P1-04 | Live transcription beta | Implemented | Not verified | meeting-intelligence-android | meeting-intelligence-api | Phase 0 live E2E/release gates. |
| P1-30 | Recording integrity and idempotent sync | Implemented | Not verified | meeting-intelligence-android | meeting-intelligence-api | Full recovery and duplicate-prevention acceptance. |
| P2-39 | Photos attached to recording | Pending | Not verified | meeting-intelligence-android | meeting-intelligence-ios; meeting-intelligence-web; meeting-intelligence-api | Photo attachment support. |

### Transcription & speaker intelligence

On-device/shared-GPU ASR, language handling, diarisation, transcript quality and speaker attribution.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent Yes

| Feature ID | Feature | Code status | Verified? | Primary code owner | Depends on | Evidence / next action |
|---|---|---|---|---|---|---|
| P1-05 | Whisper and on-device transcription | Implemented | Not verified | meeting-intelligence-android | meeting-intelligence-local-agent | Quality and device-performance benchmarks. |
| P1-06 | Shared GPU transcription | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-web; meeting-intelligence-local-agent | GPU availability and recovery acceptance. |
| P1-07 | Multilingual transcription and language detection | Partial | Not verified | meeting-intelligence-android | meeting-intelligence-api; meeting-intelligence-local-agent | Run scripts/evaluate_multilingual_asr.py against the supplied manifest; compare CPU/GPU paths and review language accuracy and WER. |
| P1-08 | Speaker diarisation | Partial | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Run scripts/evaluate_diarization.py with consent-cleared audio and human-annotated RTTM references after configuring authorized HF_TOKEN; review DER, overlap and speaker attribution across clients. |
| P1-32 | Speakers unavailable message | Implemented | Partially verified | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-ios | Android, Web and iOS all show an accessible notice when transcript segments exist but speaker metadata is unavailable. Complete visual/accessibility acceptance on physical devices and browser with representative meetings. |
| P1-33 | Language-picker limitation | Implemented | Not verified | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-ios | Confirm consistent UX across platforms. |
| P2-11 | Custom vocabulary and jargon | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Quality benchmarks. |
| P2-12 | Language-specific model selection | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Language-specific evaluation. |
| P2-13 | Alternative ASR adapters | Partial | Partially verified | meeting-intelligence-api | None identified from current row | A concrete local whisper.cpp provider is registered and selectable alongside Faster-Whisper, with a worker adapter and normalized output. Remaining: validate on a workstation with the local binary/model and benchmark output quality/perform… |
| P2-14 | Transcript translation | Pending | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Translation pipeline and UX. |
| P2-15 | Word-level timestamps and confidence | Partial | Partially verified | meeting-intelligence-api | meeting-intelligence-android | API persists word-level timestamps and optional probability metadata; Android PR #19 now renders expandable word-level intervals at millisecond precision, shows optional ASR confidence and supports seeking to a word start when local audio … |
| P2-16 | Noise reduction and audio-quality checks | Pending | Not verified | meeting-intelligence-api | meeting-intelligence-android | Audio enhancement and quality analysis. |
| P2-38 | Default-on shared-GPU diarization | Pending | Not verified | meeting-intelligence-api | meeting-intelligence-local-agent | Accuracy measurement before default activation. |

### Playback & transcript workspace

Listen, navigate, search, edit and annotate transcripts and audio.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent No

| Feature ID | Feature | Code status | Verified? | Primary code owner | Depends on | Evidence / next action |
|---|---|---|---|---|---|---|
| P1-16 | Timestamp-linked notes | Partial | Partially verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | iOS PR #16 is merged (CI 47352695508); Android PR #30 is merged (1067e81; PR CI 47732334945 and main build job 47732745622 passed; emulator acceptance is queued). Android now loads the owner-scoped signed audio URL on note tap and seeks once the player is ready. Web PR #34 adds the equivalent timestamped-note controls; lint, typecheck and build passed in run 47731282180, but its authenticated browser scenarios were skipped. Remaining acceptance: exercise note tap → signed audio load → seek with an authenticated timestamped recording on Android, iOS and Web.
| P1-17 | Full audio playback | Implemented | Partially verified | meeting-intelligence-android | meeting-intelligence-api | Android #20 (2cd7287), iOS #17 (ef21257) and Web #28 (1fb6024) are merged; CI runs 47331792833, 47387946578 and 47331807038 passed. Remaining acceptance: signed playback, seek, URL refresh and owner isolation on physical devices/browser.
| P1-18 | Timestamp-to-audio seeking | Implemented | Not verified | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-ios | Device-level acceptance. |
| P1-19 | Highlight active transcript segment | Implemented | Not verified | meeting-intelligence-android | None identified from current row | Device-level acceptance. |
| P1-20 | Search within current transcript | Implemented | Not verified | meeting-intelligence-android | None identified from current row | Edge-case acceptance. |
| P2-04 | Playback speed and skip silence | Implemented | Partially verified | meeting-intelligence-android | None identified from current row | True audio-RMS silence detection and the Skip silence toggle are implemented. Physical-device playback behavior and acceptance remain. |
| P2-05 | Speaker navigation and waveform | Implemented | Partially verified | meeting-intelligence-android | None identified from current row | Decoded-audio waveform, tap-to-seek and played/trimmed-out shading are implemented. Compose interaction and physical-device acceptance remain. |
| P2-06 | Trim recording and audio highlights | Implemented | Partially verified | meeting-intelligence-android | meeting-intelligence-api; meeting-intelligence-web; meeting-intelligence-ios | Named highlight authoring, exact-range WAV/M4A export and cloud sync are merged across API, Android, Web and iOS. API PR #14 supports owner-scoped clip metadata, private upload sessions, object-existence completion checks, 15-minute signed… |
| P2-09 | Editable transcript | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Cross-platform regression. |
| P2-10 | Rename and correct speaker labels | Implemented | Partially verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-web; meeting-intelligence-ios | API, Android, Web and iOS speaker correction/reset flows merged; original diarization IDs, provider labels and transcript segments remain unchanged. Hosted release/runtime verification remains separate. |
| P2-17 | Bookmarks and timestamped highlights | Implemented | Partially verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-web; meeting-intelligence-ios | Owner-scoped bookmark create/list/delete and timestamp-to-source navigation are implemented across API, Android, Web and iOS. Physical-device and live cross-client source-audio acceptance remain separate release checks. |
| P2-18 | Human text notes during recording | Implemented | Partially verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-web; meeting-intelligence-ios | Timestamped note capture is implemented during active Android/iOS recordings and browser microphone recording; notes persist locally or by transcription job and sync after a meeting is created. Playback-position note entry is also supporte… |

### Meeting notes & summaries

Generate structured notes, summaries, templates, follow-up drafts and combined human/AI notes.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent Yes

| Feature ID | Feature | Code status | Verified? | Primary code owner | Depends on | Evidence / next action |
|---|---|---|---|---|---|---|
| P1-09 | Executive Summary | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Factuality and quality evaluation. |
| P1-10 | Key discussion points | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Golden-set validation. |
| P1-11 | Decisions | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Proposed-versus-confirmed accuracy validation. |
| P1-12 | Action items | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Owner and due-date accuracy validation. |
| P1-13 | Open questions | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Extraction quality validation. |
| P1-14 | Risks and blockers | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Extraction quality validation. |
| P1-15 | Next steps | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Extraction quality validation. |
| P1-31 | Generalised notes contract | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Schema regression validation. |
| P2-19 | Built-in summary templates | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Template quality evaluation. |
| P2-20 | Multiple summaries per recording | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Regression testing. |
| P2-21 | User-created templates | Implemented | Partially verified | meeting-intelligence-api | meeting-intelligence-web | Owner-scoped custom notes template create, update/save and delete are merged in API PR #10 (4020594) and Web PR #9 (5b1efcf). Added accessible delete confirmation and authenticated Playwright CRUD coverage in Web PR #20 (40a37db). Built-in… |
| P2-22 | Template auto-detection with override | Implemented | Partially verified | meeting-intelligence-android | None identified from current row | Local deterministic template recommendation rules, explicit user override and ambiguity handling are implemented. |
| P2-23 | 1:1, sales, interview and project templates | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Scenario quality evaluation. |
| P2-24 | Stand-up, lecture, SOAP, customer and leadership templates | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Scenario quality evaluation. |
| P2-25 | Human notes combined with AI notes | Implemented | Not verified | meeting-intelligence-api | None identified from current row | Output-quality testing. |
| P2-26 | Automatic transcription-to-summary pipeline | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-local-agent; meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligenc… | Real GPU E2E. |
| P2-28 | Follow-up email and message drafts | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Content-quality testing. |
| P2-29 | Tone and language selection | Implemented | Partially verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Merged API #28 (027edc7), Android #25 (83e7238), iOS #23 (337d39f) and Web #31 (0813040); CI passed on each PR. Tone/language is persisted with notes jobs and applied to generation/retrieval across clients. Cross-client authenticated output acceptance remains; migration is committed but not applied to hosted Supabase. |

### Meeting library, sharing & export

Manage meetings, search/filter the library, organise content, share and export artefacts.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent No

| Feature ID | Feature | Code status | Verified? | Primary code owner | Depends on | Evidence / next action |
|---|---|---|---|---|---|---|
| P1-21 | Rename and delete meeting | Partial | Partially verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web; External dependency: Supaba… | API PR https://github.com/SaurabhT2/meeting-intelligence-api/pull/22; iOS PR https://github.com/SaurabhT2/meeting-intelligence-ios/pull/22; Web PR https://github.com/SaurabhT2/meeting-intelligence-web/pull/30. All configured CI passed; per… |
| P1-22 | Basic sharing of notes | Implemented | Not verified | meeting-intelligence-android | None identified from current row | Cross-platform acceptance. |
| P1-23 | Export transcript and notes | Implemented | Not verified | meeting-intelligence-android | None identified from current row | Large-document acceptance. |
| P1-24 | Markdown, PDF and JSON export | Implemented | Not verified | meeting-intelligence-android | None identified from current row | Physical-device rendering validation. |
| P2-01 | Global meeting search | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-web; meeting-intelligence-ios | Broader acceptance. |
| P2-02 | Topic, participant, customer and project search | Implemented | Partially verified | Cross-platform / owner not explicit | None identified from current row | Global meeting search supports participant, customer, project and topic filters using active owner-scoped person/account/project/topic entities linked through owner-reviewed confirmed or corrected observations. Suggested/rejected AI extrac… |
| P2-03 | Date, speaker and meeting filters | Implemented | Partially verified | meeting-intelligence-api | meeting-intelligence-web; meeting-intelligence-android; meeting-intelligence-ios | Cross-client date, speaker and meeting filters are merged: Android timezone-aware local-date/speaker/meeting filters, Web date/meeting/speaker query filters and iOS date/meeting/speaker search. API supports inclusive from/to dates, meeting… |
| P2-07 | Folders, tags and categories | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Full acceptance. |
| P2-08 | Audio export and shareable clips | Implemented | Partially verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-web; meeting-intelligence-ios | Owner-scoped WAV/M4A clip storage, signed upload sessions, upload completion verification, clip listing, 15-minute signed download links and deletion are merged across API, Android, Web and iOS. The original source recording remains immuta… |
| P2-30 | Share-sheet handoff | Implemented | Not verified | meeting-intelligence-android | meeting-intelligence-ios; meeting-intelligence-web | Platform acceptance. |
| P2-36 | Search indexing foundation | Implemented | Not verified | meeting-intelligence-api | External dependency: Supabase | Semantic indexing is Phase 3. |

### Runtime operations & job orchestration

Queue, schedule, cancel and monitor processing jobs, workers, progress and notifications.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent Yes

| Feature ID | Feature | Code status | Verified? | Primary code owner | Depends on | Evidence / next action |
|---|---|---|---|---|---|---|
| P0-05 | GPU worker processing and recovery | Partial | Partially verified | meeting-intelligence-api | meeting-intelligence-local-agent | Run large-v3 inference with interactive workload; record VRAM headroom, queue wait, concurrency and recovery behavior. |
| P0-07 | PC/GPU agent online-offline status | Partial | Partially verified | meeting-intelligence-api | meeting-intelligence-local-agent; meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligenc… | Code and automated acceptance are complete. Live Whisper query on 3 Dec returned 0 heartbeat rows. Start the current main-branch meeting-workspace-local-agent on the owner-controlled workstation, then verify fresh heartbeat and online→offl… |
| P0-08 | Processing progress and job visibility | Implemented | Partially verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-web; meeting-intelligence-ios; meeting-intelligence-local-agent | API #24 (6b49d8e), Android #21 (ce6c5ce), iOS #19 (96481ef) and Web #29 (b8029a9) are merged; CI runs 47339312697, 47339889804, 47340188202 and 47339874027 passed. Remaining acceptance: validate heartbeat freshness and stale/offline transitions against a live worker; no production deployment.
| P0-18 | Scheduler v2 and VRAM measurement | Partial | Not verified | meeting-intelligence-api | meeting-intelligence-local-agent | Run scripts/measure_gpu_vram.py on target workstation with large-v3 plus interactive model; capture metrics and test priority behavior. |
| P1-34 | Client job cancellation | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android | Cancellation race-condition testing. |
| P2-27 | Completion and failure notifications | Partial | Partially verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | API enqueues deduplicated owner-scoped notifications only for terminal transcription success/failure; retryable failures do not notify. iOS exposes an authenticated notification inbox with mark-read/dismiss. Remaining: validate terminal ev… |

### Privacy, security & platform controls

Identity, isolation, RLS, consent, retention, processing-mode controls and secure data handling.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent No

| Feature ID | Feature | Code status | Verified? | Primary code owner | Depends on | Evidence / next action |
|---|---|---|---|---|---|---|
| P0-03 | Migrations, RLS and storage policies | Implemented | Verified | meeting-intelligence-api | External dependency: Supabase | GitHub Actions run 46716580246; failed job 142890178619. Other jobs in the run passed. No hosted Supabase URL was used for this expiry-soak job. |
| P0-14 | Privacy copy matches processing | Implemented | Verified | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-ios; meeting-intelligence-api | Complete combined iOS PR #4 CI and merge. Verify cancel sends no audio, accepted upload transfers only the selected file, and notes-generation disclosure identifies transcript transfer plus endpoint-location/retention configuration. |
| P0-15 | Feature flags and release configuration | Implemented | Verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | API PR #9 CI run 46720085210 is green across all four jobs; iOS PR #5 CI run 46706163049 build is green. PR merge state not independently verified in this reconciliation. API enforcement returns 403 FEATURE_DISABLED for new Shared GPU uplo… |
| P0-22 | Port hardening fixes to iOS | Partial | Partially verified | meeting-intelligence-ios | None identified from current row | Run device-lock/reboot, session restore/refresh/logout, interrupted recording recovery and secure-storage checks on a physical iPhone; compare the same flows with Android. Automated source-level security guard is now on main. Keep Keychain… |

### Privacy, security & processing controls

Identity, isolation, RLS, consent, retention, processing-mode controls and secure data handling.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent Yes

| Feature ID | Feature | Code status | Verified? | Primary code owner | Depends on | Evidence / next action |
|---|---|---|---|---|---|---|
| P1-25 | Local-only processing | Implemented | Not verified | meeting-intelligence-android | None identified from current row | Network-level privacy verification. |
| P1-26 | Optional Shared GPU processing | Implemented | Not verified | meeting-intelligence-android | meeting-intelligence-api; meeting-intelligence-local-agent | End-to-end privacy validation. |
| P1-27 | Optional cloud processing with consent | Partial | Not verified | meeting-intelligence-api | meeting-intelligence-android | Keep cloud inference disabled until owner approval; define provider, data sent, retention, region and fallback policy; implement explicit consent and negative tests before enabling. |
| P1-28 | Authentication, isolation, encryption and RLS | Partial | Partially verified | meeting-intelligence-api | meeting-intelligence-android; External dependency: Supabase | API PR https://github.com/SaurabhT2/meeting-intelligence-api/pull/26. CI run 47355092802 passed all configured jobs. Local synthetic acceptance covers owner isolation and signed-URL-only Storage access; no production database, object, key … |
| P1-29 | Retention and live-chunk cleanup | Partial | Not verified | meeting-intelligence-api | External dependency: Supabase | Server-side live-chunk retention worker, repository queries, guarded terminal-session deletion and orphan cleanup are implemented; non-production retention acceptance remains. |
| P2-31 | Privacy centre and data-flow view | Pending | Not verified | Cross-platform / owner not explicit | meeting-intelligence-api | User-facing privacy centre. |
| P2-32 | Consent kit and participant notification | Partial | Partially verified | meeting-intelligence (central governance) | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Participant consent kit and legal review. |
| P2-33 | Independent audio/transcript/embedding retention | Pending | Not verified | meeting-intelligence-api | External dependency: Supabase | Independent policies and cleanup. |
| P2-34 | Export-all and delete-all | Pending | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Account-wide operations. |
| P2-35 | Explicit local-only mode UX | Implemented | Partially verified | meeting-intelligence-android | meeting-intelligence-api | Android PR #25 merged (83e7238), with persistent local-only choice, sync exclusion, local history visibility and live-chunk streaming disabled; PR CI passed. Main-branch build passed in run 47729804265; its emulator-acceptance job was cancelled. Cross-platform privacy acceptance remains open. |

### Quality, evaluation & acceptance

Golden datasets, test harnesses, quality measurement and acceptance evidence.

**Platform support:** Android No · iOS No · Web No · API Yes · Local Agent Yes

| Feature ID | Feature | Code status | Verified? | Primary code owner | Depends on | Evidence / next action |
|---|---|---|---|---|---|---|
| P0-20 | Golden-meeting evaluation set | Partial | Not verified | meeting-intelligence-api | meeting-intelligence-local-agent | Add consent-cleared or synthetic audio, approve language coverage, add human reference transcripts/annotations and execute ASR evaluation. |

### AI assistant, retrieval & evaluation

Meeting Q&A, cross-meeting search, grounded answers, retrieval, abstention, evaluation and assistant governance.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent Yes

| Feature ID | Feature | Code status | Verified? | Primary code owner | Depends on | Evidence / next action |
|---|---|---|---|---|---|---|
| P3-01 | Ask questions about one meeting | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web; meeting-intelligence-local-… | Full client-to-local-GPU E2E. |
| P3-02 | Ask across permitted meetings | Partial | Partially verified | meeting-intelligence-api | External dependency: Supabase; meeting-intelligence-local-agent | Full-library Ask now enumerates owner-scoped meeting IDs using bounded PostgREST pages. A durable index-only job can be queued through `POST /api/v1/assistant/index` for up to 1,000 meetings; the worker embeds changed chunks without invoki… |
| P3-03 | Evidence-linked answers | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Citation precision evaluation. |
| P3-04 | Click evidence to play source audio | Implemented | Not verified | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-ios | Physical-device E2E. |
| P3-05 | Abstain without sufficient evidence | Implemented | Not verified | meeting-intelligence-api | None identified from current row | Broader hallucination evaluation. |
| P3-06 | Save answers as notes/reports | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Regression testing. |
| P3-07 | Reports from selected meetings | Partial | Partially verified | meeting-intelligence-api | meeting-intelligence-web; meeting-intelligence-android; meeting-intelligence-ios | iOS PR https://github.com/SaurabhT2/meeting-intelligence-ios/pull/20. Xcode CI run 47343319968 passed. Next: validate 1–20 selected meetings, citations and saved report behavior with the local worker. |
| P3-08 | Semantic search | Partial | Partially verified | meeting-intelligence-api | External dependency: Supabase; meeting-intelligence-local-agent | API PR https://github.com/SaurabhT2/meeting-intelligence-api/pull/27. Run 47354475047 passed the added index endpoint, 1,000-meeting bound, index-worker and unchanged-content idempotency tests. Next gate is local Ollama indexing and retrie… |
| P3-09 | Hybrid lexical/vector retrieval | Implemented | Not verified | meeting-intelligence-api | External dependency: Supabase | Retrieval quality evaluation. |
| P3-10 | Multilingual semantic retrieval | Pending | Not verified | meeting-intelligence-api | meeting-intelligence-local-agent | Multilingual embedding validation. |
| P3-11 | Real-time meeting Q&A | Deferred | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Future capability. |
| P3-12 | Ask while recording | Deferred | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Future capability. |
| P3-13 | Detect unanswered questions | Partial | Partially verified | meeting-intelligence-api | meeting-intelligence-web; meeting-intelligence-local-agent | Android Ask > Analyze and Ask responses surface evidence-backed unanswered questions. An offline deterministic evaluation runner and synthetic Phase 3 fixtures now score precision/recall/F1, abstention and latency. Human-reviewed meeting q… |
| P3-14 | Contradiction detection | Partial | Partially verified | meeting-intelligence-api | meeting-intelligence-web | API PR https://github.com/SaurabhT2/meeting-intelligence-api/pull/25. Token-boundary citation regression passed in run 47347840655. Next: evaluate reviewed conflict labels with local predictions. |
| P3-15 | Retrieval permissions and isolation | Implemented | Partially verified | meeting-intelligence-api | External dependency: Supabase | Cross-owner retrieval isolation tests now cover per-meeting Q&A, assistant job lookup, vector chunk search and saved assistant answer list/delete operations. Foreign-owner evidence is not returned and the Q&A service is not invoked with fo… |
| P3-16 | Evaluation harness | Partial | Partially verified | meeting-intelligence-api | None identified from current row | Offline evaluation harness and synthetic golden fixtures are implemented for decisions, unanswered questions, contradictions, actions, citation provenance, abstention and p50/p95 latency. Remaining: run against human-reviewed meetings and … |
| P3-17 | Prompt versioning and output validation | Implemented | Verified | meeting-intelligence-api | None identified from current row | API PR: https://github.com/SaurabhT2/meeting-intelligence-api/pull/11 (merged e49e5ad). No hosted data or external model configuration changed. |
| P3-18 | Interactive job priority | Partial | Not verified | meeting-intelligence-api | meeting-intelligence-local-agent | Interactive Q&A is scheduled ahead of notes and batch transcription after latency-sensitive live chunks; strict next-job priority is implemented. |
| P3-19 | Optional cloud model | Pending | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Explicit Phase 0 decision and consent model. |

### Personal, people & relationship memory

Longitudinal memory about the user, people, customers, projects and interaction history.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent No

| Feature ID | Feature | Code status | Verified? | Primary code owner | Depends on | Evidence / next action |
|---|---|---|---|---|---|---|
| P4-01 | Personal Executive Memory | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web; meeting-intelligence-android; meeting-intelligence-ios | Full workflow validation. |
| P4-02 | People Memory | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Broader extraction evaluation. |
| P4-03 | Customer and Account Memory | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Entity matching improvements. |
| P4-04 | Project Memory | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Project-context validation. |
| P4-05 | Relationship Graph | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Relationship quality evaluation. |
| P4-06 | Interaction Timeline | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Full ingestion E2E. |
| P4-17 | Historical context retrieval | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Retrieval quality evaluation. |
| P4-18 | Daily and weekly briefings | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Real-data quality validation. |
| P4-19 | Customer and account briefing | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Customer scenario testing. |
| P4-20 | Meeting preparation assistant | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | End-to-end acceptance. |

### Decision, commitment & action intelligence

Decision and commitment ledgers, ownership, lifecycle, actions, reminders and follow-through.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent No

| Feature ID | Feature | Code status | Verified? | Primary code owner | Depends on | Evidence / next action |
|---|---|---|---|---|---|---|
| P2-37 | My Actions with reminders | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Cross-client reminder acceptance. |
| P4-07 | Decision Ledger | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web; meeting-intelligence-android; meeting-intelligence-ios | End-to-end user acceptance. |
| P4-08 | Decision ownership and approval | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Workflow acceptance. |
| P4-09 | Decision lifecycle | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Lifecycle regression tests. |
| P4-10 | Decision revision/reversal history | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Full UI acceptance. |
| P4-11 | Decision contradiction detection | Implemented | Verified | Cross-platform / owner not explicit | None identified from current row | Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/19 (merged d8bb2b8). Review state does not mutate source decisions. |
| P4-12 | Commitment Ledger | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Full application E2E. |
| P4-13 | Commitment owner, recipient and due date | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Extraction quality testing. |
| P4-14 | Commitment status and carry-forward | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Cross-meeting acceptance. |
| P4-15 | Commitment closure verification | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Real-meeting validation. |
| P4-16 | Pending decision dashboard | Implemented | Verified | meeting-intelligence-web | meeting-intelligence-api | Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/14 (merged d9ed6ca). |
| P4-21 | Strategic priority tracking | Implemented | Verified | meeting-intelligence-api | meeting-intelligence-web | Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/12 (merged 97f3f9b); API lifecycle contracts in tests/test_executive_insights_api.py. |
| P4-22 | Promise-to-delivery tracking | Implemented | Verified | Cross-platform / owner not explicit | None identified from current row | Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/16 (merged 0ef45e1). No Vercel deployment or preview. |
| P4-23 | Cross-meeting risk detection | Implemented | Verified | Cross-platform / owner not explicit | None identified from current row | API PR: https://github.com/SaurabhT2/meeting-intelligence-api/pull/12 (merged b3016e4); Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/18 (merged b1cd1c8). Review state is separate from source records; no source mutatio… |
| P4-24 | Commitment escalation suggestions | Implemented | Verified | Cross-platform / owner not explicit | None identified from current row | Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/15 (merged d5e2762). Review-only; no external message sending. |
| P4-25 | Memory correction, export and deletion | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Final privacy UX and retention acceptance. |
| P4-26 | Persistent speaker voiceprints | Not implemented | Not verified | meeting-intelligence (central governance) | meeting-intelligence-api; meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Separate opt-in, consent, deletion and legal review. |

### Agentic workflows & integrations

Specialist agents, orchestration, external systems, approved execution, MCP, webhooks and audit/rollback.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent No

| Feature ID | Feature | Code status | Verified? | Primary code owner | Depends on | Evidence / next action |
|---|---|---|---|---|---|---|
| P5-01 | Meeting Agent | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation and workflow acceptance. |
| P5-02 | Executive Agent | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation and workflow acceptance. |
| P5-03 | Account Agent | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation and workflow acceptance. |
| P5-04 | Project Agent | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation and workflow acceptance. |
| P5-05 | Decision Agent | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation and workflow acceptance. |
| P5-06 | Commitment Agent | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation and workflow acceptance. |
| P5-07 | Follow-up Agent | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation and workflow acceptance. |
| P5-08 | Briefing Agent | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation and workflow acceptance. |
| P5-09 | Research Agent | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation and workflow acceptance. |
| P5-10 | Workflow and Escalation Agents | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Real-user evaluation, tool-permission tests and complete agent workflow acceptance. |
| P5-11 | My Actions dashboard | Partial | Partially verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | iOS PR #21 is merged; post-fix CI run 47346887106 passed and merge commit is b3dd2da. Web My Actions is already on main. Remaining acceptance: authenticated cross-client action lifecycle; no deployment.
| P5-12 | Due-date reminders and push notifications | Partial | Partially verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Android includes notification preferences, FCM token registration/rotation/unregister and permission flow. API includes optional Firebase HTTP v1 sender, owner push-preference/subscription checks and terminal-event delivery; iOS includes i… |
| P5-13 | Calendar integration | Partial | Partially verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | Real Calendar OAuth integration. |
| P5-14 | Email integration | Partial | Partially verified | meeting-intelligence-api | meeting-intelligence-web | Provider OAuth and approved email sending. |
| P5-15 | Task manager integration | Partial | Partially verified | meeting-intelligence-api | None identified from current row | Working task/project provider adapters. |
| P5-16 | CRM integration | Partial | Partially verified | meeting-intelligence-api | meeting-intelligence-web | One working CRM connector. |
| P5-17 | Approved follow-up execution | Partial | Not verified | meeting-intelligence-api | meeting-intelligence-android | Android expiry-aware approve/reject UI, optional rejection reason and server-authoritative decisions are implemented; authenticated live API execution acceptance remains. |
| P5-18 | Automatic commitment carry-forward | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-web | Cross-meeting operational validation. |
| P5-19 | ICS export and reminders | Implemented | Not verified | meeting-intelligence-api | meeting-intelligence-android; meeting-intelligence-ios; meeting-intelligence-web | External calendar sync. |
| P5-20 | Webhooks and external API | Partial | Partially verified | meeting-intelligence-api | External dependency: Supabase | DNS-pinned HTTPS webhook delivery, TLS verification, HMAC signing, stable idempotency, retry classification and local TLS/SSRF acceptance tests are implemented and merged. Public DNS/TLS/external delivery acceptance remains. |
| P5-21 | MCP server | Implemented | Not verified | meeting-intelligence-api | None identified from current row | External MCP client integration and security acceptance. |
| P5-22 | Approval, audit and rollback | Partial | Not verified | meeting-intelligence-api | meeting-intelligence-android | Android per-action audit and execution-attempt history, rollback proposal with required reason and idempotency key are implemented; live rollback/failure-recovery acceptance remains. |

### Location & contextual intelligence

Consent-based location, venue, meeting context, travel timeline and location data lifecycle.

**Platform support:** Android Yes · iOS Yes · Web Yes · API Yes · Local Agent No

| Feature ID | Feature | Code status | Verified? | Primary code owner | Depends on | Evidence / next action |
|---|---|---|---|---|---|---|
| P6-01 | Optional recording location tagging | Implemented | Partially verified | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-api | Complete cross-platform acceptance and map the 590-scenario QA cases to the final integrated build. |
| P6-02 | Exact GPS or approximate locality | Implemented | Partially verified | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-api | Complete Android/browser permission matrix and negative tests proving exact coordinates are never sent without both consent layers. |
| P6-03 | Venue identification | Partial | Partially verified | meeting-intelligence-android | meeting-intelligence-ios; meeting-intelligence-web; meeting-intelligence-api | Saved owner-scoped venue library, proximity suggestions and explicit user application are implemented on Android, iOS, Web and API. Manual/user-confirmed venue identification is the current scope; automatic reverse geocoding remains intent… |
| P6-04 | Location map on meeting record | Partial | Partially verified | meeting-intelligence-android | meeting-intelligence-ios; meeting-intelligence-web; meeting-intelligence-api | Provider-free in-record map plotting and explicitly disclosed external-map handoff are implemented on Android, iOS, Web and API. The plot loads no third-party basemap tiles. API local location acceptance and platform CI pass. Physical-devi… |
| P6-05 | Start/end location snapshots | Implemented | Partially verified | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-api | Complete device/browser end-to-end tests, including denied permission, timeout and duplicate/idempotency behavior. |
| P6-06 | Location-based meeting search/history | Implemented | Partially verified | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-api | Run authenticated cross-user search isolation and client acceptance tests. |
| P6-07 | Associate location with customer/project | Implemented | Partially verified | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-api | Complete two-user association isolation and unlink edge-case acceptance. |
| P6-08 | Location-aware briefing and conference/offsite mode | Partial | Partially verified | meeting-intelligence-android | meeting-intelligence-ios; meeting-intelligence-web; meeting-intelligence-api | Conference/offsite event creation, explicit meeting attach/detach and per-day event-time-zone briefing are implemented across Android, iOS, Web and API. API and Android regression tests cover spring-forward/fall-back DST boundaries; iOS pr… |
| P6-09 | Travel meeting timeline | Implemented | Partially verified | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-api | Validate ordering/time-zone behavior and user-facing timeline on integrated clients. |
| P6-10 | Export and delete location metadata independently | Implemented | Partially verified | meeting-intelligence-android | meeting-intelligence-web; meeting-intelligence-api | Complete authenticated client E2E and verify deletion leaves meeting audio, transcript, notes and commitments untouched. |

## 5. Current implementation roll-up

| Code status | Feature count |
|---|---:|
| Implemented | 113 |
| Partial | 48 |
| Pending | 9 |
| Deferred | 2 |
| Not implemented | 1 |
| **Total** | **173** |

These are code/inventory states, not a release-readiness score. The verification column in each capability section is the separate evidence view.

## 6. Known system-level acceptance gates

These cross-cutting dependencies must remain visible even when individual code rows are marked Implemented:

1. **Production API and release configuration:** approved API endpoint, production health and signed client smoke tests remain a release gate. No Vercel preview or production deployment is authorized by this tracker.
2. **Live transcription:** authenticated consent-cleared audio plus a live GPU worker run is required for full live-chunk end-to-end acceptance.
3. **Local Agent runtime:** API broker configuration and deployment, worker token, enabled feature flags, reachable host and fresh heartbeat are required before live worker acceptance.
4. **GPU performance:** large-model inference, VRAM headroom, concurrency and contention need target-workstation measurements.
5. **Multilingual ASR and diarisation:** reviewed real-audio benchmarks and speaker-attribution accuracy remain distinct from unit tests.
6. **Retention:** retention cleanup must remain disabled until terminal-chunk and final-transcript-marker acceptance is complete; do not promise a fixed retention period unless enforced.
7. **Security:** local two-owner RLS/Storage tests are evidence, but provider-level encryption/key-management evidence and the outstanding Auth hardening owner decision remain separate.
8. **Cross-client acceptance:** CI/build evidence does not replace authenticated multi-user browser acceptance or signed physical-device acceptance.

## 7. Maintenance rules

- This file is the **single operational source of truth** for product, platform, capability and feature status.
- Update the capability mapping and feature row in the same change whenever scope, ownership, dependencies, code status or acceptance evidence changes.
- Keep **Code status**, **Verified?**, and **Depends on** as independent fields.
- Do not mark a platform Yes merely because an API exists; record an explicit client repository mapping or a verified client integration.
- Do not mark a feature Verified solely because it is merged or CI passed. Use the acceptance definition above.
- The 590-scenario automation register, parity rationale and dated reports are supporting evidence only; they do not override this register.
- Any feature that does not fit a capability must be assigned to an existing capability or trigger an explicit capability taxonomy change. Do not leave orphan feature IDs.
- Refresh the repository HEAD baseline when the six repository heads are audited again.

## 8. Source and mapping caveats

- The feature rows are carried forward from the canonical 173-feature inventory and preserve its current code status, primary owner, dependency mapping and acceptance/next-action descriptions.
- Capability groupings are a product taxonomy layer added for this top-down view. They are mappings of the existing features, not a claim that a new feature was implemented.
- Platform Yes/No is based on explicit client repository ownership/dependency in the inventory. No is a mapping gap unless the feature evidence explicitly establishes non-support.
- Verification is conservatively derived from the existing test execution and delivery acceptance evidence. Where evidence is missing or incomplete, the status remains Partially verified or Not verified.
