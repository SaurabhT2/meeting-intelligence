# Historical workbook sheet exports

These CSVs preserve the sheet-level content of the source workbook **Meeting_Intelligence_Phase_0_to_6_Master_Tracker_Updated(1).xlsx**, dated 30 November 2026.

They are retained as a historical audit snapshot, not as independent live trackers. The canonical active files are:
- `../trackers/master-feature-inventory.csv`
- `../trackers/automation-590-scenario-traceability.csv`

The workbook's Android QA Snapshot tab reported 23 Automated / 34 Being automated / 533 Not automated. A row-level recount of the 590-scenario CSV imported from Android branch `test/android-phase-wise-feature-coverage` at commit `7d0014a1181777be4cf9da93e1bdea6cd87551eb` yields 30 / 148 / 412. The historic sheet is preserved unchanged to retain provenance; use the canonical row-level CSV and the recomputed counts in the root README for current traceability.

The workbook's Phase Summary tab also differs from the canonical feature CSV for Phase 0 (1 Implemented / 21 Partial versus 2 / 20) and Phase 6 (7 / 3 versus 9 / 1). Use the derived [phase-wise status dashboard](../trackers/phase-wise-status.md) for current row-level counts.

Exports:
- `master-tracker-2026-11-30.csv`
- `phase-summary-2026-11-30.csv`
- `phase-wise-feature-status-2026-11-30.csv`
- `p0-p1-test-register-2026-11-30.csv`
- `read-me-2026-11-30.csv`
- `p6-platform-matrix-2026-11-30.csv`
- `evidence-register-2026-11-30.csv`
- `android-qa-snapshot-2026-11-30.csv`
