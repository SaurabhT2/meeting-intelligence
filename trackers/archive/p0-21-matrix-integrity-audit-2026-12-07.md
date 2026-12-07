# P0-21 — Matrix integrity and current evidence audit

**Audit date:** 7 December 2026  
**Branch:** `feature/p0-21-current-parity-evidence-refresh`  
**Purpose:** validate the structure and traceability of the historical parity matrix before any current-main score is published.

## 1. Structural reconciliation

| Check | Result |
|---|---:|
| Canonical inventory features | 173 |
| Matrix feature IDs | 173 |
| Matrix rows | 519 |
| Expected feature × client rows | 519 |
| Clients represented | Android, Web, iOS |
| Duplicate feature/client rows | 0 |
| Missing feature/client rows | 0 |
| Feature ID/name/phase mismatches against inventory | 0 |

The matrix has complete structural coverage: exactly one row for each of the 173 inventory features on each of the three clients. This proves row completeness only; it does not prove that each feature is applicable to every client or that the historical scores reflect current-main evidence.

## 2. Applicability defects found

The historical matrix contains eight feature/client rows with N/A across all six dimensions. Review against the canonical inventory titles shows five row-level applicability errors:

| Feature | Client | Existing classification | Correct treatment from feature scope |
|---|---|---|---|
| P0-01 — Android live transcription V1 | Android | N/A | Applicable; score against Android evidence |
| P0-01 — Android live transcription V1 | iOS | Score 1 | N/A; feature is explicitly Android-scoped |
| P0-10 — Android CI, lint, unit tests, APK and alignment | Android | N/A | Applicable; score against Android CI evidence |
| P0-10 — Android CI, lint, unit tests, APK and alignment | iOS | Score 1 | N/A; feature is explicitly Android-scoped |
| P0-11 — iOS and Web integration verification | Web | N/A | Applicable; feature explicitly includes Web |

The other N/A rows reviewed are consistent with feature scope: P0-01/Web, P0-10/Web, P0-11/Android, and P0-22/Android and Web.

All current N/A rationales repeat “Feature title explicitly scopes it to iOS,” including Android-scoped features. This is a copy/paste defect and is not acceptable applicability evidence.

**Impact:** five feature/client rows need correction before recalculation. Across six dimensions, three rows must move from N/A to evidence scores and two rows from score 1 to N/A. The historical CSV is deliberately not edited in place; it remains a dated baseline. A corrected current evidence matrix must be produced as a distinct artifact after source/test evidence is reconciled.

## 3. Test traceability audit

The current `trackers/test-traceability.csv` contains 590 scenario rows:

| Main-branch mapping status | Rows |
|---|---:|
| File paths present on current main | 159 |
| Paths require remapping | 19 |
| No test mapping | 412 |
| **Total** | **590** |

Execution labels include 412 rows marked `NOT_RUN`. The remaining labels refer to named historical run IDs or pending/script-authored states; they must be rechecked against current-main workflow evidence before being credited to the parity matrix. A path existing on main is not proof that the corresponding test ran or passed.

A fresh recursive Git tree audit was also run against the five current-main SHAs in the companion checkpoint. All five trees were complete (not truncated). Splitting semicolon-separated test paths before checking produced:
- 159 scenario rows where every listed path exists on the named current repository;
- 2 scenario rows with a mixture of existing and missing paths;
- 17 scenario rows where every listed path is missing;
- 20 individual missing path references across those 19 remap-required rows.

This confirms the existing 159 / 19 / 412 row mapping counts, while making clear that 2 of the 19 remap rows contain partial rather than wholly stale path lists. The path audit does not execute tests or validate that the test method named in the CSV still exists.

Six Android scenario rows now cite current-main Android CI run 47831224120, whose unit-test task passed. This refreshes execution evidence for the manifest contract and microphone permission source guard, alongside the three bounded remaps below. The source-level permission tests do not replace runtime permission-dialog or foreground-service device acceptance.

Three rows were remapped to current-main tests with bounded claims: (1) paused elapsed-time behavior to `RecordingStateTest.kt`; (2) pause-time and chunk-sequencing sub-behaviors to `RecordingStateTest.kt` and `LiveChunksTest.kt`; and (3) transient upload retry to `SyncCoordinatorRetryTest.kt`. These are explicitly partial mappings: the test suites do not establish the complete original end-to-end scenarios (physical pause/resume, combined pause/chunk sequencing, or Wi-Fi-to-cellular transport switching).

The traceability file is therefore a useful remediation queue, not a complete current evidence map. It does not yet provide enough verified client × feature × dimension evidence to recalculate all 3,114 score cells.

## 4. Current source and CI snapshot

The companion checkpoint `parity-scorecard-current-evidence-2026-12-07.md` records the audited current-main SHAs and successful CI runs for Android, iOS, Web, API and Local Agent. It explicitly distinguishes repository-level CI from feature-specific evidence. Those runs are inputs for targeted evidence reconciliation, not a basis for bulk score upgrades.

## 5. Controls added to the calculator

The parity calculator now:
- requires the canonical inventory as an input;
- checks all 173 inventory IDs are represented exactly once per client;
- rejects feature ID, title or phase drift against the inventory;
- rejects duplicate or missing feature/client rows;
- rejects blank scores instead of silently treating them as N/A;
- requires a rationale for every numeric score and every N/A cell.

Unit tests cover inventory alignment, feature-title drift, blank-score rejection and rationale enforcement. The PR workflow runs compilation and the unit suite.

## 6. Current conclusion and next gate

**No current parity percentage is published by this audit.** The 2 December weighted scores remain historical because their underlying client evidence is stale and the applicability defects above have not been corrected in a new evidence matrix.

Next:
1. Build a corrected matrix from the canonical inventory without overwriting the historical baseline.
2. Reconcile feature/client test references to current-main source paths and actual workflow/job results.
3. Score each dimension only to the approved 0–4 evidence standard; preserve 0/1 where evidence is absent.
4. Recalculate with the inventory-validating utility and publish denominators, evidence coverage, client/phase results and critical-P0 exceptions together.

No production deployment, production database mutation or paid service is part of this work.


## 7. Critical override reconciliation

The old example command included P0-03, P0-14 and P0-19. Current evidence records P0-03 (RLS/storage expiry acceptance) and P0-14 (privacy disclosure flows) as closed; P0-19 (retention/data-loss acceptance) remains open. The utility example is now aligned to P0-19 only as of this checkpoint. The critical override also excludes N/A clients from its score threshold; it fails if no client is applicable or any applicable client scores below 3.
