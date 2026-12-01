# Tracker definitions and source lineage

## Canonical trackers

- `master-feature-inventory.csv`: 173 feature rows (Phases 0–6), copied without semantic edits from API repository `docs/phase0-6-feature-inventory.csv`, branch `feature/phase0-foundation-closure`, commit `6084ca3fd645f8e9f69054bbef75b270cf3dd8bf`, blob `20afe2e9bc3cb71f29e942b505cb6959f213072b`.
- `automation-590-scenario-traceability.csv`: 590 scenario rows, copied without semantic edits from Android repository `docs/android-p0-6-590-scenario-traceability.csv`, branch `test/android-phase-wise-feature-coverage`, commit `7d0014a1181777be4cf9da93e1bdea6cd87551eb`, blob `0e6b5d7168c7eb90a86e99529c1b617c2da9796c`.

## Current row-level counts

Feature inventory: 173 rows.
- Partial: 70
- Implemented: 86
- Pending: 13
- Unverified: 1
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
| Android | `feature/phase1-6-consolidated` | `feature/phase6-contextual-location-intelligence` | Merged by PR #1; merge commit `ff7f31c`. Hosted unit tests, lint, debug APK assembly and 16 KB native-library alignment passed. Post-merge build is running; self-hosted emulator acceptance remains queued/not verified. |
| API | `feature/phase4-6-consolidated` | `feature/phase6-location-intelligence` | Merged by PR #1; merge commit `44979b0`. Ruff, format, pytest and local Supabase Phase 6 location/venue/event acceptance passed on PR and post-merge CI. Browser acceptance was skipped because `PHASE5_CROSS_REPO_TOKEN` was unavailable. |
| Web | `feature/phase6-consolidated` | `feature/phase6-location-intelligence` | Merged by PR #1; merge commit `19e0850`. ESLint, TypeScript, production build and Playwright browser acceptance passed on validation run `46643582372`; post-merge push CI also completed successfully (run `46644037094`). Temporary validation-only PR #2 was closed without merging. |
| API tracker patch | `docs/tracker-phase4-status` | `feature/phase0-foundation-closure` | Not merged. The branch is 2 commits ahead and 2 behind; keep the central tracker in this repository authoritative rather than merging the divergent API source copy. |

### Remaining validation and integration constraints

- Android's hosted build gates passed on PR #1. Emulator acceptance uses the self-hosted Windows runner and has not yet completed; real-device acceptance remains outstanding.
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
