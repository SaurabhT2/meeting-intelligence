# Main-branch reconciliation — 3 December 2026

**Scope:** Central feature tracker reconciled against the current `main` trees of Android, iOS, Web and API, plus the central documentation repository. This is a source and CI evidence audit, not a production release sign-off.

## Repository heads and CI

| Platform | Repository | Branches | Main HEAD | Latest main CI | Result |
|---|---|---:|---|---|---|
| Android | [meeting-intelligence-android](https://github.com/SaurabhT2/meeting-intelligence-android) | 1 (`main`) | `9fefcc269caf4f68b1c118cf275eac84a8cc2c48` | [46868137068](https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/46868137068) | Build job passed; trusted self-hosted emulator acceptance is queued. |
| iOS | [meeting-intelligence-ios](https://github.com/SaurabhT2/meeting-intelligence-ios) | 1 (`main`) | `c449ce9277968961af2d05cf8a1ac6c228901d9d` | [46891269015](https://github.com/SaurabhT2/meeting-intelligence-ios/actions/runs/46891269015) | Xcode build passed. |
| Web | [meeting-intelligence-web](https://github.com/SaurabhT2/meeting-intelligence-web) | 1 (`main`) | `76f0d7846f6174d7b0de14d2febaff28b986a8b3` | [46865456461](https://github.com/SaurabhT2/meeting-intelligence-web/actions/runs/46865456461) | Lint, typecheck, production build and Playwright passed. |
| API | [meeting-intelligence-api](https://github.com/SaurabhT2/meeting-intelligence-api) | 1 (`main`) | `c6e1308e0b5859404940c7b58c80b8b0db70e0ba` | [46865840329](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/46865840329) | Quality/tests, local Supabase Phase 0 security, P6 location and Web browser acceptance passed; optional two-hour expiry soak skipped on this main push. |

The central [meeting-intelligence](https://github.com/SaurabhT2/meeting-intelligence) repository also has only `main`. The four platform repositories and central tracker therefore have five branches total across five repositories.

## Canonical feature inventory

The 173-row `trackers/master-feature-inventory.csv` was parsed row by row. Its current status totals are:

| Status | Features |
|---|---:|
| Implemented | 112 |
| Partial | 45 |
| Pending | 13 |
| Deferred | 2 |
| Unverified | 0 |
| Not implemented | 1 |
| **Total** | **173** |

The per-phase totals in `phase-wise-status.md` reconcile to this CSV. The live original four-wave allocation is:

| Wave | Allocation | Implemented | Remaining |
|---|---:|---:|---:|
| Wave 1 | 15 | 7 | 8 |
| Wave 2 | 16 | 7 | 9 |
| Wave 3 | 18 | 4 | 14 |
| Wave 4 | 20 | 6 | 14 |
| **Total** | **69** | **24** | **45** |

The stage-level delivery CSV contains the original cohort of 65 Partial features. Cross-checking its IDs against the current master inventory shows 20 now Implemented and 45 still Partial; no IDs are missing from the master inventory.

## 590-scenario traceability audit

The 590-scenario CSV has 590 rows and 590 unique case IDs. Current automation-status labels remain:

| Automation status | Scenarios |
|---|---:|
| AUTOMATED | 30 |
| BEING_AUTOMATED | 148 |
| NOT_AUTOMATED | 412 |
| CANNOT_BE_AUTOMATED | 0 |
| **Total** | **590** |

A read-only path-existence audit against current platform `main` trees found:

- 178 scenario rows have one or more mapped `test_file` paths; 412 have no mapped test file.
- 156 mapped rows have all listed file paths present in the corresponding current `main` tree.
- 22 mapped rows contain one or more stale or misassigned paths: 23 missing path references across 8 unique paths.
- Six of those 22 affected rows are currently labelled `AUTOMATED`. Their automation labels are retained pending a method-level remap and execution review; path absence alone is not used to silently change scenario status.
- The original `test_repo` and `test_branch` columns are retained as historical provenance. Additive `current_test_repo`, `current_test_branch` and `main_branch_mapping_status` columns identify current targets and flag path-level remap work.
- `FILE_PATHS_PRESENT_ON_MAIN` means the file path exists; it does not prove that the named method still exists or that the test passed. `REMAP_REQUIRED` identifies rows needing path/repository correction; `NO_TEST_MAPPING` identifies rows without a mapped test file.

The 8 missing/misassigned paths are:
- Android: `RecordingLifecycleTest.kt`, `MediaUtilsTest.kt`, `RecordingImportValidationTest.kt`, `ActionRemindersTimeTest.kt`, `WorkspaceModelsTest.kt`.
- Cross-repository/misassigned entries: Android `WorkspaceBackend.kt` referenced under API, and API `test_meeting_notes.py` / `test_meeting_qa.py` referenced under Android.

## Tracker corrections committed with this reconciliation

- Corrected the central README's feature totals from 92/65 to 112/45 and Unverified from 1 to 0.
- Replaced the obsolete repository map (old repo names, old branch heads and rename plan) with the verified four repo names, current main SHAs and current CI outcomes.
- Reconciled tracker definitions' feature totals, wave counts, 65-row delivery-cohort split and current CI table.
- Rewrote the Wave 1 execution page to mirror the 15 canonical Wave 1 rows: 7 Implemented and 8 Partial.
- Updated the Wave 2 snapshot totals and renamed stale "Active feature" headings for already accepted implementation slices.
- Added current-main mapping fields to the 590-scenario CSV without changing its historical source mapping or automation-status labels.

## Boundaries

- No implementation-status values in the canonical 173-feature inventory were changed by this documentation reconciliation.
- No automation-status values were changed; 22 path-level remaps and method-level verification remain open.
- No production database migration, application deployment, Vercel preview or production deployment was triggered.
- Physical-device, authenticated runtime, real GPU, real-meeting quality and release acceptance remain distinct from green CI.
