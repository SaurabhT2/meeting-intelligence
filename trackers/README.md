# Tracker definitions and source lineage

## Canonical trackers

- `master-feature-inventory.csv`: 173 feature rows (Phases 0–6), initially sourced from API repository `docs/phase0-6-feature-inventory.csv`, branch `feature/phase0-foundation-closure`, commit `6084ca3fd645f8e9f69054bbef75b270cf3dd8bf`, blob `20afe2e9bc3cb71f29e942b505cb6959f213072b`. Reconciled on 1 Dec 2026 against the `whisper-consolidated.zip` Android/API/Web patches and their documented acceptance limits.
- `automation-590-scenario-traceability.csv`: 590 scenario rows, copied without semantic edits from Android repository `docs/android-p0-6-590-scenario-traceability.csv`, branch `test/android-phase-wise-feature-coverage`, commit `7d0014a1181777be4cf9da93e1bdea6cd87551eb`, blob `0e6b5d7168c7eb90a86e99529c1b617c2da9796c`.

## Current row-level counts

Feature inventory: 173 rows (reconciled against the 1 Dec consolidated ZIP).
- Partial: 69
- Implemented: 88
- Pending: 13
- Unverified: 0
- Deferred: 2
- Not implemented: 1

590-scenario traceability: 590 rows and 590 unique IDs.
- BEING_AUTOMATED: 148
- NOT_AUTOMATED: 412
- AUTOMATED: 30

## Consolidated handover integration status

The three code changes in the 1 December consolidated handover have been merged into the corresponding Phase 6 development branches in the new repositories. **None has been merged into `main`.** The uploaded bundle contains no iOS patch.

| Repository | Consolidated branch | Integration target | Result |
| --- | --- | --- | --- |
| Android | `feature/phase1-6-consolidated` | `feature/phase6-contextual-location-intelligence` | Merged by PR #1; merge commit `ff7f31c`. Hosted unit tests, lint, debug APK assembly and 16 KB native-library alignment passed on PR run 46643246788 and post-merge run 46644202951. The post-merge build job passed; self-hosted emulator acceptance remains queued/not verified. |
| API | `feature/phase4-6-consolidated` | `feature/phase6-location-intelligence` | Merged by PR #1; merge commit `44979b0`. Ruff, format, pytest and local Supabase Phase 6 location/venue/event acceptance passed on PR and post-merge CI. Browser acceptance was skipped because `PHASE5_CROSS_REPO_TOKEN` was unavailable. |
| Web | `feature/phase6-consolidated` | `feature/phase6-location-intelligence` | Merged by PR #1; merge commit `19e0850`. ESLint, TypeScript, production build and Playwright browser acceptance passed on validation run `46643582372`; post-merge push CI also completed successfully (run `46644037094`). Temporary validation-only PR #2 was closed without merging. |
| API tracker patch | `docs/tracker-phase4-status` | `feature/phase0-foundation-closure` | Not merged. The branch is 2 commits ahead and 2 behind; keep the central tracker in this repository authoritative rather than merging the divergent API source copy. |

### ZIP feature-level changes reflected in the canonical inventory

The 1 Dec `whisper-consolidated.zip` contains 4 Android commits, 3 API commits, 1 Web commit and a separate API Phase 4 tracker patch. The canonical inventory now records the impact across 23 feature IDs:

| Phase | Feature IDs | What the ZIP adds | Tracker treatment |
| --- | --- | --- | --- |
| 1 | P1-32 | Android notice when speaker labels are unavailable | Partial; Android implementation/test added, cross-client parity remains |
| 2 | P2-02, P2-03 | Android entity/date/speaker/meeting filter logic | Partial; UI wiring and synced-data facets remain |
| 2 | P2-04, P2-05 | True silence detection/skip toggle; decoded waveform, tap-to-seek and trim shading | **Implemented**; physical-device/UI acceptance remains |
| 2 | P2-06, P2-08 | Non-destructive trim and WAV export of selected range | Partial; highlight UI/server clip support remains |
| 3 | P3-07 | Android multi-meeting report mode with evidence citations, source playback, save/copy/Markdown share | Partial; iOS report UI and live GPU validation remain |
| 3 | P3-13, P3-14 | Android Analyze/Ask displays model-flagged unanswered questions and possible contradictions | Partial; live quality evaluation remains; this is not ingestion-time contradiction detection |
| 4 | P4-11, P4-16, P4-21–P4-24 | API decision conflicts/dashboard, priorities, promise-to-delivery, risks and escalation suggestions | Partial; merged-branch local shim harness is documented passing (37 SQL + 33 API E2E checks); hosted Supabase/PostgREST migration validation, Web UI and real-data evaluation remain |
| 5 | P5-11, P5-12, P5-17, P5-22 | Android My Actions, notification/push client, approval controls, audit and rollback proposals | Partial; live API, Firebase sender/configuration and actual rollback/delivery remain |
| 6 | P6-03, P6-04, P6-08 | Saved venues, tile-free in-record map and conference/offsite events with per-day briefing across Android/API/Web | Partial; device and integrated cross-platform acceptance remain |

Only P2-04 and P2-05 moved from Partial to Implemented. P1-32 moved from Unverified to Partial. The remaining ZIP-affected rows stay Partial because the ZIP's own handover explicitly lists incomplete UI, provider configuration, migrations, device or real-data acceptance. This is an implementation-status tracker, not a claim that all acceptance is complete.

### Remaining validation and integration constraints

- Android's hosted build gates passed on PR #1 and post-merge run 46644202951 (unit tests, lint, debug APK, 16 KB alignment). Emulator acceptance uses the self-hosted Windows runner and remains queued; real-device acceptance remains outstanding.
- API's Phase 4 local harness reported 37 SQL checks and 33 API end-to-end checks passing in the supplied handover. This used a shimmed local stack; hosted Supabase/PostgREST migration validation remains outstanding. The API CI browser job was skipped, not passed.
- Web PR validation passed ESLint, TypeScript, production build and Playwright. The post-merge push workflow completed successfully (run `46644037094`).
- No real-meeting cross-platform end-to-end acceptance has been evidenced.
- The API Phase 0 and Phase 6 histories remain separate. The handover records conflicts in CI configuration, `supabase/seed.sql` and five Phase 5 migrations. Do not merge those histories or promote any of these branches to `main` until separately reconciled and approved.

Feature statuses remain evidence-based: merging code does not automatically change Partial to Implemented. In particular, Phase 4 rows P4-11, P4-16, P4-21, P4-22, P4-23 and P4-24, and Phase 6 rows P6-03, P6-04 and P6-08 remain Partial until their remaining acceptance and hosted validation work is closed.

## Known aggregate discrepancy

The 30 November Excel workbook's summary tab reports 23 Automated / 34 Being automated / 533 Not automated. The CSV it cites has 30 / 148 / 412 when counted row by row. The workbook summary is therefore not synchronized with the imported scenario CSV. This hub preserves the row-level CSV and reports counts recomputed from its rows. Do not copy the old summary counts into new dashboards without reconciliation.

## Historical workbook exports

The 30 November workbook's eight sheets are preserved under [source-workbook-snapshot](../source-workbook-snapshot/README.md). These are audit snapshots, not competing live trackers. The workbook's Android QA Snapshot counts are stale relative to the row-level 590-scenario CSV; see the explicit discrepancy above.

## Additional phase-summary discrepancies


The same workbook also contains phase-summary discrepancies against the imported row-level feature inventory: Phase 0 is 1 Implemented / 21 Partial in the workbook summary versus 2 / 20 in the canonical feature CSV; Phase 6 is 7 / 3 in the workbook summary versus 9 / 1 in the canonical feature CSV. The phase-wise dashboard is recomputed from the canonical 173-row feature CSV. The workbook sheets remain unchanged historical snapshots until a reviewed workbook refresh is prepared.

## Update rules

1. Update the canonical CSV in this repository first.
2. Validate row counts, unique feature IDs/case IDs, required columns and allowed status values before committing.
3. Record the source branch/commit and the new evidence for every status change.
4. Never bulk-convert Partial to Implemented based only on code presence.
5. Never change automation status based only on a CI pass; automation status describes mapping, execution status describes run outcome.
6. Preserve scenario IDs across edits. Add new IDs only through a reviewed catalogue change.
7. Keep historical source copies in their original repositories until migration/reconciliation is explicitly approved.

## Feature-by-feature audit of the 23 consolidated IDs (1 Dec 2026)

This audit inspected the merged Phase 6 development branches, implementation files, focused tests and the recorded CI runs. It does not treat a code merge or a green build as end-to-end acceptance. **No additional status was promoted during this audit**; P2-04 and P2-05 remain the only ZIP-affected rows already marked Implemented. The other 21 rows remain Partial because the specific product, platform, hosted-environment or acceptance gaps below are still open.

| Feature IDs | Code and test evidence verified | Remaining gap / status rationale |
| --- | --- | --- |
| P1-32 | Android DisplayTranscript.kt exposes the unavailable-speaker notice and MeetingTools.kt renders it in TimedTranscript; SpeakersUnavailableNoticeTest covers present/empty transcript cases. Android PR and post-merge hosted unit-test/build runs passed. | Web/iOS parity and cross-client UI acceptance are not evidenced. Partial. |
| P2-02, P2-03 | HistoryFilters.kt implements entity facets, folder, date, speaker and meeting criteria; HistoryFiltersTest covers filtering and date-zone behavior. | Recordings-list UI wiring and live synced-workspace facet source remain absent. Partial. |
| P2-04, P2-05 | AudioAnalysis.kt, AudioPlayerController.kt and MeetingTools.kt implement RMS silence analysis/skip, decoded-audio waveform and waveform interactions; AudioAnalysisTest covers silence, chunking, skip targets and waveform normalization. | These remain Implemented under the tracker definition (implementation present); physical-device playback and dedicated Compose interaction acceptance remain open. |
| P2-06, P2-08 | AudioClips.kt implements non-destructive sidecar trim, clip data structures and WAV slicing/encoding; AudioClipsTest covers trim bounds, persistence parsing, playback window and WAV output. | Named highlight-clip UI/server synchronization and server-side clip storage/share workflow remain. Partial. |
| P3-07 | AssistantWorkspace.kt provides Report mode; AssistantReports.kt and AssistantReportsTest cover meeting eligibility/cap, request construction, response parsing, evidence and export behavior. | Live local-GPU workflow, real-meeting evaluation, Compose UI automation and iOS report UI remain. Partial. |
| P3-13, P3-14 | Android Ask/Analyze UI renders unanswered questions and possible contradictions from model output with cited-evidence warning; parser tests are present. | This is model-flagged selected-meeting analysis, not ingestion-time detection. Live GPU and real-meeting quality evaluation and Compose UI automation remain. Partial. |
| P4-11, P4-16, P4-21, P4-22, P4-23, P4-24 | API service/repository/routes, regression tests and additive migration are present on feature/phase6-location-intelligence. tests/test_executive_insights_service.py, API/repository tests and the merged-branch status doc cover conflicts, dashboard, priorities, promise delivery, risks and escalation. API Ruff/format/pytest passed on PR and post-merge CI. The branch status doc records 37 SQL + 33 API E2E checks passing on a local 62-migration Postgres/PostgREST shim. | The local harness is shimmed and documented, not hosted Supabase validation; the new Phase 4 migration is not applied to the target hosted project. Web review/dashboard/priorities/analytics/risk/escalation UI and real-meeting precision/recall evaluation remain. P4-11 uses conservative rules and can miss subtler contradictions; P4-24 creates suggestions only and sends no external message. Partial. |
| P5-11, P5-17, P5-22 | API workflow routes/repository and Android WorkflowScreen.kt/workflow client implement My Actions, approval decisions, audit and rollback proposals; Phase5WorkflowTest covers response parsing, ordering, approval expiry and rollback rules. Android hosted unit tests and build passed post-merge. | Live staging API execution and cross-client acceptance remain; rollback is a proposal requiring approval, not demonstrated rollback execution. Partial. |
| P5-12 | Android PushRegistration.kt implements FCM token registration/rotation/unregister, messaging service and permission handling; workflow tests cover push endpoint/text/preferences. | Push is deliberately unavailable until Firebase google-services.json is supplied and API-side FCM HTTP v1 sender/credentials are configured. Actual delivery is not tested. Partial. |
| P6-03, P6-04, P6-08 | Android location models/UI/card, API locations/events services/routes/migrations, and Web /locations/venue/events/map panels are present. API local Supabase transactional acceptance passed on PR and post-merge runs; Web lint, typecheck, production build and Playwright passed on validation and post-merge runs; Android unit tests/lint/APK/16 KB alignment passed on PR and post-merge runs. | Android self-hosted emulator acceptance remains queued; physical-device and integrated real-user cross-platform acceptance/time-zone scenarios remain. Partial. |

CI evidence checked in this audit: Android 46643246788 and 46644202951; API 46643256409 and 46643642142; Web 46643582372 and 46644037094. API browser functional acceptance was skipped because the cross-repository token was unavailable; it is not counted as passed. No Vercel deployment was run.
