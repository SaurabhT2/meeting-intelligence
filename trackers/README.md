# Tracker definitions and source lineage

## Canonical trackers

- `phase-wise-status.md`: feature-level Phase 0–6 tables with current status and a concrete **Dependency / blocked on** column for every feature.
- `parity-scorecard-proposal.md`: proposed P0-21 platform parity dimensions, weights, evidence scale and status bands; requires product-owner approval before any baseline is scored.
- `wave-1-execution-status.md`: approved Wave 1 execution order, feature-by-feature progress, explicit dependencies, open acceptance gates and linked implementation PRs.

- `master-feature-inventory.csv`: 173 feature rows (Phases 0–6), including row-level **Dependency / blocked on**, inferred **Primary implementation repository**, inferred **Dependency repositories**, and conservative **End-to-end verification status** fields. Its initial import lineage is API repository `docs/phase0-6-feature-inventory.csv`, historical branch `feature/phase0-foundation-closure`, commit `6084ca3fd645f8e9f69054bbef75b270cf3dd8bf`, blob `20afe2e9bc3cb71f29e942b505cb6959f213072b`. Reconciled on 1–3 Dec 2026 against consolidated platform main branches and recorded acceptance evidence.
- `automation-590-scenario-traceability.csv`: 590 scenario rows, originally imported from Android repository `docs/android-p0-6-590-scenario-traceability.csv`, historical branch `test/android-phase-wise-feature-coverage`, commit `7d0014a1181777be4cf9da93e1bdea6cd87551eb`, blob `0e6b5d7168c7eb90a86e99529c1b617c2da9796c`. Current-main mapping fields were added on 3 Dec 2026; historical source columns are preserved.

The source branches and repository names in these lineage references are historical provenance only; those branches have since been retired in the main-only consolidation. Current code evidence must be checked against the active repository names and main heads in [repository-map.md](../docs/architecture/repository-map.md).

## Current row-level counts — reconciled 5 Dec 2026

Feature inventory: **173 unique feature IDs** across Phases 0–6. The phase-wise table is derived from the row-level CSV and all 173 rows have exactly one valid implementation status.
- Implemented: 113
- Partial: 48
- Pending: 9
- Deferred: 2
- Unverified: 0
- Not implemented: 1

The 590-scenario automation traceability file is a separate catalogue, not the denominator for feature implementation status. It contains 590 rows and 590 unique IDs (recounted from the CSV on 3 Dec 2026):
- BEING_AUTOMATED: 148
- NOT_AUTOMATED: 412
- AUTOMATED: 30


## Four-wave plan — live outstanding counts (3 Dec 2026)

The canonical inventory assigns 69 features to the original four waves. Counts below are derived from its `Wave / priority` and `Implementation status` columns; each row shows **Implemented / Remaining**.

| Wave | Original allocation | Implemented | Remaining |
|---|---:|---:|---:|
| Wave 1 | 15 | 7 | **8** |
| Wave 2 | 16 | 7 | **9** |
| Wave 3 | 18 | 4 | **14** |
| Wave 4 | 20 | 6 | **14** |
| **Total** | **69** | **24** | **45** |

The separate Wave 2 fast-track execution stream contains 15 features and is complete at **15/15 implementation slices accepted**. Those 15 comprise six features from the original Wave 2 allocation, three pulled forward from original Wave 3, and six from original Wave 4. Do not add the 15 fast-track items to the 69-feature denominator or count them as 15 original Wave 2 completions. The live phase-by-wave matrix is in [phase-wise-status.md](phase-wise-status.md).

The stage-level delivery CSV retains the original cohort of 65 features that entered the Partial backlog: 20 have since moved to Implemented, and 45 remain Partial. It is a delivery-stage audit, not a second implementation-status source.

## Main-branch integration and CI status — verified 3 Dec 2026

All five implementation repositories are consolidated to `main` only; the central documentation repository is also `main` only. The following heads and CI runs were checked directly on GitHub on 3 December 2026.

| Repository | Main commit | Latest main CI | Result and remaining validation |
|---|---|---|---|
| Android | `9fefcc269caf4f68b1c118cf275eac84a8cc2c48` | [46868137068](https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/46868137068) | Hosted build job passed; trusted self-hosted emulator-acceptance job remains queued. Physical-device and supported-OS acceptance remain open. |
| iOS | `c449ce9277968961af2d05cf8a1ac6c228901d9d` | [46891269015](https://github.com/SaurabhT2/meeting-intelligence-ios/actions/runs/46891269015) | Xcode build passed. Physical-device acceptance remains open. |
| Web | `76f0d7846f6174d7b0de14d2febaff28b986a8b3` | [46865456461](https://github.com/SaurabhT2/meeting-intelligence-web/actions/runs/46865456461) | Lint, typecheck, production build and Playwright browser acceptance passed. |
| API | `c6e1308e0b5859404940c7b58c80b8b0db70e0ba` | [46865840329](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/46865840329) | Quality/tests, local Supabase Phase 0 security, local P6 acceptance and Web browser functional acceptance passed. The dedicated two-hour expiry soak is skipped on this main push; its separate successful local acceptance evidence remains recorded in the canonical feature inventory. |

The central `meeting-intelligence` documentation repository also has only `main`. The six-repository project set therefore has one branch per repository.

CI evidence is scoped to the jobs shown. Android emulator/device acceptance, iOS physical-device acceptance, production runtime health and real-meeting AI quality are not inferred from green hosted build jobs. No Vercel preview or production deployment was triggered.

### ZIP feature-level changes reflected in the canonical inventory

The 1 Dec `whisper-consolidated.zip` contains 4 Android commits, 3 API commits, 1 Web commit and a separate API Phase 4 tracker patch. The canonical inventory now records the impact across 23 feature IDs:

| Phase | Feature IDs | What the ZIP adds | Tracker treatment |
| --- | --- | --- | --- |
| 1 | P1-32 | Notice when speaker labels are unavailable | **Implemented** after Wave 1 added Web and iOS parity to the original Android implementation; Android unit test, Web Playwright and iOS build CI passed. Physical UI acceptance remains. |
| 2 | P2-02, P2-03 | Android entity/date/speaker/meeting filter logic | **Implemented** across API, Android, Web and iOS; live hosted migration/release and physical-device validation remain separate gates |
| 2 | P2-04, P2-05 | True silence detection/skip toggle; decoded waveform, tap-to-seek and trim shading | **Implemented**; physical-device/UI acceptance remains |
| 2 | P2-06, P2-08 | Non-destructive trim and WAV export of selected range | **Implemented** across API, Android, Web and iOS; physical-device validation and hosted deployment remain separate release gates |
| 3 | P3-07 | Android multi-meeting report mode with evidence citations, source playback, save/copy/Markdown share | Partial; iOS report UI and live GPU validation remain |
| 3 | P3-13, P3-14 | Android Analyze/Ask displays model-flagged unanswered questions and possible contradictions | Partial; live quality evaluation remains; this is not ingestion-time contradiction detection |
| 4 | P4-11, P4-16, P4-21–P4-24 | API decision conflicts/dashboard, priorities, promise-to-delivery, risks and escalation suggestions | **Implemented** in the canonical inventory after API/Web workflows and configured acceptance were completed; real-meeting precision/recall remains a quality/release gate, not an implementation-status blocker |
| 5 | P5-11, P5-12, P5-17, P5-22 | Android My Actions, notification/push client, approval controls, audit and rollback proposals | Partial; live API, Firebase sender/configuration and actual rollback/delivery remain |
| 6 | P6-03, P6-04, P6-08 | Saved venues, tile-free in-record map and conference/offsite events with per-day briefing across Android/API/Web | Partial; device and integrated cross-platform acceptance remain |

At initial ZIP reconciliation, P2-04/P2-05 moved to Implemented and P1-32 moved from Unverified to Partial. Subsequent work completed P1-32 across Android, Web and iOS. Since that initial audit, P2-02/P2-03, P2-06/P2-08 and all six listed Phase 4 features have also advanced to Implemented in the canonical inventory. The remaining ZIP-affected Partial rows are P3-07/P3-13/P3-14, P5-11/P5-12/P5-17/P5-22 and P6-03/P6-04/P6-08. Physical-device, provider, hosted-release and real-data quality gates remain separately recorded; an Implemented status is not a blanket production release sign-off.

### Remaining validation and integration constraints — refreshed 1 Dec 2026

- **Hosted database migrations:** all four outstanding additive migrations were applied to the active Whisper Supabase project and catalog-verified. The seven new tables have RLS enabled and owner-scoped read policies; anon SELECT is absent. This closes the previous migration-not-applied blocker, but it does not by itself prove every application workflow end to end.
- **API:** main CI run 46679536080 passed all four configured jobs. The browser acceptance suite reported 3 passed and 2 skipped; the skipped tests cover authenticated Executive Memory and Commitment Ledger paths because dedicated E2E credentials are not configured.
- **Android:** main CI run 46657419282 passed unit tests, lint, debug APK assembly and 16 KB alignment. Emulator and physical-device recording/recovery acceptance remain outstanding.
- **Web:** main CI run 46660065873 passed lint, typecheck, production build and Playwright browser acceptance.
- **iOS:** Phase 0–6 is merged to main. Post-merge run 46691570760 completed successfully with the build job passing; physical-device acceptance remains open.
- **Real-world acceptance:** no complete authenticated, real-meeting, multi-platform recording-to-intelligence E2E has been evidenced. Physical-device acceptance remains separate from hosted CI.
- **Deployment boundary:** no Vercel deployment was triggered.

Current feature status is governed by the canonical inventory: P4-11, P4-16 and P4-21–P4-24 are Implemented; their real-meeting precision/recall evaluation remains a separate quality gate. P6-03, P6-04 and P6-08 remain Partial because physical-device, visual, time-zone and integrated cross-platform acceptance remain open.

## Known aggregate discrepancy

The 30 November Excel workbook's summary tab reports 23 Automated / 34 Being automated / 533 Not automated. The CSV it cites has 30 / 148 / 412 when counted row by row. The workbook summary is therefore not synchronized with the imported scenario CSV. This hub preserves the row-level CSV and reports counts recomputed from its rows. Do not copy the old summary counts into new dashboards without reconciliation.

## Historical workbook exports

The 30 November workbook's eight sheets are preserved under [source-workbook-snapshot](../source-workbook-snapshot/README.md). These are audit snapshots, not competing live trackers. The workbook's Android QA Snapshot counts are stale relative to the row-level 590-scenario CSV; see the explicit discrepancy above.

## Additional phase-summary discrepancies


The workbook's Phase 0 summary is a historical snapshot (1 Implemented / 21 Partial); the current canonical feature CSV is 5 Implemented / 17 Partial. The workbook's Phase 6 summary is 7 Implemented / 3 Partial, which matches the canonical feature CSV. The phase-wise dashboard is recomputed from the canonical 173-row feature CSV. The workbook sheets remain unchanged historical snapshots until a reviewed workbook refresh is prepared.

## 3 Dec 2026 automation mapping reconciliation

The 590-row scenario catalogue retains historical `test_repo` and `test_branch` provenance from the retired repository names and feature branches. A read-only path audit against the four current `main` trees found 178 rows with one or more mapped test paths and 412 rows without a test-file mapping. Of the 178 mapped rows, 156 have all listed file paths present on the current main tree; 22 rows contain one or more stale/misassigned file paths (23 missing path references across 8 unique paths). Six of those 22 rows are currently labelled `AUTOMATED`, so those mappings need revalidation before their automation status is treated as current-main proof.

The traceability CSV now carries additive `current_test_repo`, `current_test_branch` and `main_branch_mapping_status` columns. The original `test_repo` and `test_branch` columns are retained as historical provenance. `FILE_PATHS_PRESENT_ON_MAIN` confirms path existence only, not method-symbol existence or test execution. `REMAP_REQUIRED` marks rows needing manual path/repository reconciliation; `NO_TEST_MAPPING` marks scenarios without a mapped test file. Do not promote or downgrade automation status solely from this path audit.

See [main-branch reconciliation — 3 Dec 2026](main-branch-reconciliation-2026-12-03.md) for exact heads, CI results, counts and the remaining mapping caveats.

## Update rules

1. Update the canonical CSV in this repository first.
2. Validate row counts, unique feature IDs/case IDs, required columns and allowed status values before committing.
3. Record the source branch/commit and the new evidence for every status change.
4. Never bulk-convert Partial to Implemented based only on code presence.
5. Never change automation status based only on a CI pass; automation status describes mapping, execution status describes run outcome.
6. Preserve scenario IDs across edits. Add new IDs only through a reviewed catalogue change.
7. Keep historical source copies in their original repositories until migration/reconciliation is explicitly approved.

## Feature-by-feature audit of the 23 consolidated IDs (1 Dec 2026)

> Historical audit snapshot. Status conclusions below describe the evidence available on 1 Dec 2026 and are superseded by the live `master-feature-inventory.csv` and `phase-wise-status.md` for current implementation status.

This audit initially inspected the consolidated Phase 6 development branches, implementation files, focused tests and recorded CI runs; the integrations are now on platform main branches. It does not treat a code merge or a green build as end-to-end acceptance. At initial ZIP reconciliation, P2-04/P2-05 were already Implemented and P1-32 was Partial. Subsequent Wave 1 work completed P1-32 across Android, Web and iOS; it is now Implemented. The remaining 20 ZIP-affected rows remain Partial because their product, platform, hosted-environment or acceptance gaps are still open.

| Feature IDs | Code and test evidence verified | Remaining gap / status rationale |
| --- | --- | --- |
| P1-32 | Android DisplayTranscript.kt/MeetingTools.kt plus SpeakersUnavailableNoticeTest; Web accessible status notice merged after Playwright CI; iOS accessible notice merged in combined PR #4 after Xcode build CI. | Implementation is complete across all clients; physical-device/browser visual acceptance remains a separate release check. Implemented. |
| P2-02, P2-03 | HistoryFilters.kt implements entity facets, folder, date, speaker and meeting criteria; HistoryFiltersTest covers filtering and date-zone behavior. | Recordings-list UI wiring and live synced-workspace facet source remain absent. Partial. |
| P2-04, P2-05 | AudioAnalysis.kt, AudioPlayerController.kt and MeetingTools.kt implement RMS silence analysis/skip, decoded-audio waveform and waveform interactions; AudioAnalysisTest covers silence, chunking, skip targets and waveform normalization. | These remain Implemented under the tracker definition (implementation present); physical-device playback and dedicated Compose interaction acceptance remain open. |
| P2-06, P2-08 | AudioClips.kt implements non-destructive sidecar trim, clip data structures and WAV slicing/encoding; AudioClipsTest covers trim bounds, persistence parsing, playback window and WAV output. | Named highlight-clip UI/server synchronization and server-side clip storage/share workflow remain. Partial. |
| P3-07 | AssistantWorkspace.kt provides Report mode; AssistantReports.kt and AssistantReportsTest cover meeting eligibility/cap, request construction, response parsing, evidence and export behavior. | Live local-GPU workflow, real-meeting evaluation, Compose UI automation and iOS report UI remain. Partial. |
| P3-13, P3-14 | Android Ask/Analyze UI renders unanswered questions and possible contradictions from model output with cited-evidence warning; parser tests are present. | This is model-flagged selected-meeting analysis, not ingestion-time detection. Live GPU and real-meeting quality evaluation and Compose UI automation remain. Partial. |
| P4-11, P4-16, P4-21, P4-22, P4-23, P4-24 | API service/repository/routes, regression tests and additive migration are present on API main. tests/test_executive_insights_service.py, API/repository tests and the merged-branch status doc cover conflicts, dashboard, priorities, promise delivery, risks and escalation. API Ruff/format/pytest passed on PR and post-merge CI. The branch status doc records 37 SQL + 33 API E2E checks passing on a local 62-migration Postgres/PostgREST shim. | The local harness is shimmed and documented, not a hosted application-workflow test. The Phase 4 migration is now applied to hosted Whisper and its schema is catalog-verified. Web review/dashboard/priorities/analytics/risk/escalation UI and real-meeting precision/recall evaluation remain. P4-11 uses conservative rules and can miss subtler contradictions; P4-24 creates suggestions only and sends no external message. Partial. |
| P5-11, P5-17, P5-22 | API workflow routes/repository and Android WorkflowScreen.kt/workflow client implement My Actions, approval decisions, audit and rollback proposals; Phase5WorkflowTest covers response parsing, ordering, approval expiry and rollback rules. Android hosted unit tests and build passed post-merge. | Live staging API execution and cross-client acceptance remain; rollback is a proposal requiring approval, not demonstrated rollback execution. Partial. |
| P5-12 | Android PushRegistration.kt implements FCM token registration/rotation/unregister, messaging service and permission handling; workflow tests cover push endpoint/text/preferences. | Push is deliberately unavailable until Firebase google-services.json is supplied and API-side FCM HTTP v1 sender/credentials are configured. Actual delivery is not tested. Partial. |
| P6-03, P6-04, P6-08 | Android location models/UI/card, API locations/events services/routes/migrations, and Web /locations/venue/events/map panels are present. Hosted Phase 6 migration is applied and catalog-verified; API main CI run 46679536080 passed local Supabase location/venue/event acceptance, Web main CI run 46660065873 passed lint/typecheck/build/Playwright, and Android main CI run 46657419282 passed unit tests/lint/APK/16 KB alignment. | Android emulator/physical-device acceptance remains outstanding; visual, time-zone and integrated real-user cross-platform acceptance remain. iOS post-merge main CI run 46691570760 passed its build job; physical-device acceptance remains open. Partial. |

CI evidence checked in this audit: Android 46643246788 and 46644202951; API 46643256409 and 46643642142; Web 46643582372 and 46644037094. API browser functional acceptance was skipped because the cross-repository token was unavailable; it is not counted as passed. No Vercel deployment was run.


## Partial-feature delivery stage tracker

The stage-level breakdown in [`partial-feature-delivery-status.csv`](partial-feature-delivery-status.csv) retains the original cohort of 65 features that entered the Partial backlog. Twenty of those features have since moved to Implemented and 45 remain Partial in the canonical inventory. The CSV tracks development, merge-to-main, automated testing, deployment, acceptance, an explicit **Dependency / blocked on** column and next action/evidence. It is a delivery-stage audit, not an independent source for implementation status. `Not verified` means the tracker does not yet contain sufficient evidence; it must not be interpreted as completed. A passing CI job is scoped to the tests it actually ran and does not imply device, live-service, production deployment, or user acceptance. No Vercel deployment is implied by this tracker.


### Phase 0 delivery-stage audit

The 13 Phase 0 features currently marked `Partial` have now been individually classified in `partial-feature-delivery-status.csv` across development, merge, automated testing, deployment and acceptance. This is a stage-level evidence audit, not a blanket release sign-off. In particular, no application production deployment is claimed; hosted schema migrations are called out separately, and device/GPU/live-workflow acceptance remains open where not executed. P0-08 remains an evidence gap requiring deeper implementation inspection. P0-14's cross-client disclosure implementation is now marked Implemented; retention wording remains configuration-dependent and is not a claim of a fixed retention duration. P0-13 has been closed after reconciling per-client data flows, worker/inference boundaries and retention behavior with current code; P0-17 has been closed after the cross-repository documentation/config audit. iOS post-merge CI run 46691570760 passed its build job; physical-device acceptance remains open.


The historical Phase 0 deep audit found that P0-08 has lifecycle-state polling on all three clients but no shared processing-progress metric; P0-14 has Android/Web upload-consent coverage, Android/Web notes-endpoint disclosure merged, and combined iOS PR #4 passed Xcode build and merged. P0-17's cross-repository audit found and corrected the iOS/Android API-host wording, the Web `.env.example` preview API URL, and stale API contract retention/M2 branch statements. The API data-flow map and API contract docs now match the hosted final-transcript marker schema and worker gate. P0-13, P0-17, P0-09 and P1-32 are now marked Implemented. API main CI 46701943567 passed quality/tests and worker-artifact packaging; its P6 local Supabase acceptance hit a transient port-54322 conflict and the failed job was queued for retry; Web main CI 46701586428 passed lint/typecheck/build/Playwright. The iOS main build run 46691570760 passed; combined Wave 1 iOS PR #4 run 46700747226 also passed Xcode build. Physical-device acceptance remains open. See `partial-feature-delivery-status.csv` for per-feature stage evidence.


### Phase 1 delivery-stage audit

The eight Phase 1 features currently marked `Partial` have been classified in `partial-feature-delivery-status.csv`. Key distinctions: P1-03 has offline persistence/idempotent sync and retry code but still needs device interruption acceptance; P1-07/P1-08 have language-detection and optional diarization code but need representative quality evaluation; P1-16 preserves note timestamps but cross-client source-audio navigation is incomplete; P1-17 currently provides signed remote audio download links, not proven cross-device in-app playback; P1-21 deletes database rows from Android but explicitly does not remove Storage audio objects and lacks API/Web/iOS deletion parity; P1-27 cloud inference remains disabled with no separate consented routing path; P1-28 has an auth/RLS baseline but needs broader adversarial and encryption evidence; P1-32 is now Implemented across Android/Web/iOS: Web PR #3 passed Playwright, and combined iOS PR #4 passed Xcode build and merged. No production application deployment is claimed by this audit.


### Phase 2 delivery-stage audit — refreshed 1 Dec 2026

All 14 Phase 2 features marked Partial have now been individually reviewed against API/Android source, implementation notes, available tests, and platform-main CI. Their development, merge, automated-test, deployment and acceptance stages are recorded in `partial-feature-delivery-status.csv`. No implementation statuses were bulk-promoted.

Key findings:
- **P2-02/P2-03:** Android filter logic is implemented and unit-tested; API search/filter primitives exist. Recordings-list UI wiring, synced facet integration and complete cross-platform parity remain.
- **P2-06/P2-08:** Android non-destructive trim and WAV export are implemented/tested. Named clip authoring, server-side clip storage/sync and cross-client share workflows remain.
- **P2-10:** Android speaker display-name overrides exist; cross-device synchronization and Web/iOS editing parity remain.
- **P2-13:** API provider interface/registry exist, but no concrete alternative ASR provider is registered. This remains an abstraction, not an additional usable provider.
- **P2-15:** Word timestamps and probability metadata are requested/persisted by the API; word-level UI and confidence evaluation remain.
- **P2-17/P2-18:** Bookmark and human-note persistence exists in API/Android scope; Web/iOS bookmark parity, active-recording note capture and integrated acceptance remain.
- **P2-21:** Custom template list/create/delete API exists; update/edit endpoint and complete client CRUD are not evidenced.
- **P2-27:** Notification inbox/preferences/push-subscription APIs exist, but transcription completion/failure event generation and actual push delivery are not evidenced.
- **P2-29:** Draft tone choices exist; output-language selection and translation remain.
- **P2-32:** Shared-GPU upload confirmation is not a participant consent kit. Participant notification, acknowledgement/evidence and legal review remain.
- **P2-35:** Existing local-versus-Shared-GPU choice does not yet prove a persistent, enforced local-only mode. Network-level negative tests remain.

Latest configured main CI evidence checked during this audit:
- API run [46691560843](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/46691560843): all four configured jobs passed.
- Android run [46657419282](https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/46657419282): build passed; emulator acceptance was skipped.
- Web run [46660065873](https://github.com/SaurabhT2/meeting-intelligence-web/actions/runs/46660065873): lint/typecheck/build and Playwright browser acceptance passed.
- iOS run [46691570760](https://github.com/SaurabhT2/meeting-intelligence-ios/actions/runs/46691570760): post-merge build passed. This is build evidence, not physical-device or Phase 2 UI acceptance.

No production application deployment is claimed. No Vercel deployment was triggered.


## Full Phase 3–6 partial-feature audit — 1 Dec 2026

> Historical audit snapshot. The 26-feature count and phase breakdown below are as of 1 Dec 2026; use the current canonical inventory for today's status (18 Partial features across Phases 3, 5 and 6; Phase 4 has no Partial features).

The historical audit covered **26 Partial features** across Phases 3–6. The current canonical inventory has 18 Partial features in those phases and no Phase 4 Partial features. The delivery-stage details are retained in `partial-feature-delivery-status.csv`; the master inventory remains the source of implementation status.

### Phase 3 — 8 Partial features

- **P3-02 Ask across permitted meetings:** hybrid lexical/vector retrieval is bounded to up to 20 candidates; full-library indexing/candidate coverage and recall benchmarking remain.
- **P3-07 Reports from selected meetings:** durable report jobs and Android report workflow exist; iOS report UI, live local-GPU acceptance and automated UI tests remain.
- **P3-08 Semantic search:** local Ollama embeddings and pgvector retrieval exist; full-library background indexing and local-worker E2E remain.
- **P3-13/P3-14 unanswered questions and contradictions:** selected-meeting model analysis and Android display exist; reviewed quality datasets and precision/recall remain. P3-14 is not the same as deterministic P4-11 Decision Ledger conflict scanning.
- **P3-15 retrieval isolation:** owner filtering and service-role-only vector/queue tables exist; dedicated adversarial two-owner leakage tests remain.
- **P3-16 evaluation harness:** component unit tests exist; versioned golden-meeting evaluation runner and baseline metrics remain.
- **P3-17 prompt versioning/output validation:** initial prompt version and exact-quote/evidence validation exist; broader version lifecycle and golden-set regression remain.

### Phase 4 — 6 Partial features

- **P4-11:** decision conflict scan/list/review API exists; Web conflict-review UI and real-meeting quality evaluation remain.
- **P4-16:** pending-decision dashboard aggregation API exists; dedicated Web dashboard and authenticated browser acceptance remain.
- **P4-21:** owner-scoped priority lifecycle and append-only events exist in API; Web UI and evidence-backed extraction/evaluation remain.
- **P4-22:** promise-to-delivery analytics API exists; Web analytics UI and validation against reviewed real commitment data remain.
- **P4-23:** cross-meeting risk aggregation API exists; Web review surface and measured risk quality remain.
- **P4-24:** suggestion-only escalation lifecycle exists; Web review UI and approval-gated external delivery design remain. No external message is sent.

### Phase 5 — 9 Partial features

- **P5-11:** My Actions API and Android Workflow screen exist; complete Web/iOS parity and live authenticated acceptance remain.
- **P5-12:** notification inbox/preferences, Android token registration and client plumbing exist; FCM sender credentials, processing terminal events and physical-device push delivery remain.
- **P5-13:** ICS calendar export exists; Google/Microsoft OAuth and provider synchronization do not.
- **P5-14:** Gmail/Outlook are catalogue placeholders; no working email OAuth/draft/send adapter is evidenced.
- **P5-15:** Notion/Asana/Trello/Jira are catalogue placeholders; no task-manager adapter is evidenced.
- **P5-16:** HubSpot/Salesforce are catalogue placeholders; no CRM adapter is evidenced.
- **P5-17:** approval-bound internal follow-up draft execution exists; provider-backed external send is not implemented.
- **P5-20:** HMAC-signed HTTPS webhook worker and subscription management exist; receiver tests are mocked, not live third-party acceptance.
- **P5-22:** approval hash binding, immutable proposals, append-only audit and rollback proposals exist; compensation execution is not supported by the current worker.

### Phase 6 — 3 Partial features

- **P6-03:** saved/manual venue labels and venue suggestions exist across Android/Web/API; iOS manual labels exist but full venue-library parity is not evidenced. Automatic reverse geocoding is not implemented.
- **P6-04:** Android/Web tile-free in-record map plots exist; iOS currently has coordinate/map-app handoff rather than equivalent in-record plot UI.
- **P6-08:** event persistence and Android/Web conference/offsite briefing flows exist; equivalent iOS event-mode workflow, timezone validation and device acceptance remain.

### Main-branch CI evidence checked

- API [46691560843](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/46691560843): four configured jobs passed, including quality/tests and local Supabase acceptance.
- Android [46657419282](https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/46657419282): build passed; emulator acceptance was skipped.
- Web [46660065873](https://github.com/SaurabhT2/meeting-intelligence-web/actions/runs/46660065873): lint, typecheck, production build and Playwright passed.
- iOS [46691570760](https://github.com/SaurabhT2/meeting-intelligence-ios/actions/runs/46691570760): post-merge build passed; this is not physical-device acceptance.

No application production deployment is claimed. Hosted Supabase schema migration status is recorded separately from application deployment. No Vercel deployment was triggered.

## 5 Dec 2026 Local Agent reconciliation

The Windows Local Agent is now included as the fifth implementation repository alongside Android, iOS, Web and API. The central documentation repository remains the sixth project repository. All six were checked on GitHub and each currently has only `main`. The Local Agent is the durable queue-processing runtime for Faster-Whisper GPU transcription and optional diarization/notes processing; the Samvad GitHub Actions runner installed under the same host directory is separate CI infrastructure. See [platform-repository-dependency-map.md](platform-repository-dependency-map.md) for the feature-level dependency matrix, current compatibility gaps and explicit unconfirmed mappings.
