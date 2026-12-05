# Meeting Intelligence — Tracker operating model

**Last reconciled:** 5 December 2026  
**Branch policy:** `main` only.  
**Operational source of truth:** [master-engineering-tracker.csv](master-engineering-tracker.csv).

## Five canonical tracking domains

There are five canonical tracking domains. The Platform Parity Register is a paired methodology/dashboard document plus its row-level CSV matrix. The repository inventory explicitly covers all six Meeting Intelligence repositories: five implementation repositories and this central governance repository.

1. **[Master Engineering Tracker](master-engineering-tracker.csv)** — the only operational feature inventory. One row per feature ID; combines the 173-row feature inventory, the full 173-row classification data, and available delivery-stage records. Owns phase, wave, implementation status, dependencies, repository ownership, test/acceptance evidence, merge/deployment gates and next actions.
2. **[Automation Traceability Register](automation-traceability-register.csv)** — independent 590-scenario catalogue, with automation status, execution status and current-main test-file mapping.
3. **[Platform Parity Register](platform-parity-register.md)** — approved scoring methodology and baseline interpretation; its companion [519-row matrix](platform-parity-register.csv) contains feature × client × dimension scores and evidence.
4. **[Security and Compliance Register](security-compliance-register.md)** — consolidated privacy disclosure, authentication, isolation, encryption and RLS assessment.
5. **[Repository Inventory](repository-inventory.csv)** — complete six-repository register covering Android, iOS, Web, API, Local Agent and central governance, including role, responsibility, branch and verified HEAD snapshot.

## Current feature inventory — 5 December 2026

The Master Engineering Tracker contains **173 unique feature IDs** across Phases 0–6. Counts below are calculated from the canonical CSV:

| Implementation status | Features |
|---|---:|
| Implemented | 113 |
| Partial | 48 |
| Pending | 9 |
| Deferred | 2 |
| Unverified | 0 |
| Not implemented | 1 |
| **Total** | **173** |

The Phase 0–6 view in [phase-wise-status.md](phase-wise-status.md) is a generated/read-only dashboard. Update the Master Engineering Tracker first; never maintain feature status independently in the dashboard or wave reports.

## Automation register

The Automation Traceability Register contains **590 unique scenario IDs**:
- AUTOMATED: 30
- BEING_AUTOMATED: 148
- NOT_AUTOMATED: 412

Current-main mapping audit:
- 156 rows: all mapped test paths present on current `main`
- 22 rows: remap/review required (23 missing path references across 8 unique paths)
- 412 rows: no test-file mapping

The 590 scenarios are a separate denominator; they must never be added to the 173-feature implementation count.

## Delivery-stage coverage warning

The imported `partial-feature-delivery-status.csv` currently contains **36 unique feature records**, not the 65-feature cohort described in an older README snapshot. The Master Engineering Tracker carries those 36 stage records and explicitly marks the other **137 features** as having no delivery-stage record in that source. Blank delivery-stage fields mean “not present in the imported stage register”, not “not started” or “failed”. Reconcile the missing 137 stage records only when fresh evidence is available; do not infer them from implementation status.

The classification register joined to the master inventory with **173/173 exact feature-ID matches**, no missing IDs and no duplicate inventory IDs. Its fields are preserved as additional classification columns in the Master Engineering Tracker.

## Repository and runtime boundaries

The project has six repositories in total: five implementation repositories plus this central governance repository. All six are explicitly listed in [repository-inventory.csv](repository-inventory.csv):
- Android: `meeting-intelligence-android`
- iOS: `meeting-intelligence-ios`
- Web: `meeting-intelligence-web`
- API: `meeting-intelligence-api`
- Local inference runtime: `meeting-intelligence-local-agent`
- Governance: `meeting-intelligence`

All six repositories were recorded on `main` in the 5 December repository map. See [platform-repository-dependency-map.md](platform-repository-dependency-map.md) for runtime topology and dependency ownership. The dependency map is architecture documentation, not a competing feature tracker.

## CI and release evidence

[ci-validation-matrix.md](archive/ci-validation-matrix.md) is retained as a dated evidence snapshot, including the 5 December Local Agent/API broker cutover CI evidence. Feature-level test and acceptance evidence belongs in the Master Engineering Tracker. CI passing is not equivalent to production deployment, physical-device acceptance or release sign-off.

No Vercel preview or production deployment is authorized by tracker consolidation. This reconciliation changes documentation and tracker files only.

## Historical source files

Superseded tracker inputs and dated execution reports are retained under [archive/](archive/README.md) for auditability. They are historical evidence, not live sources of truth. Do not update archived files; update the five canonical registers and regenerate derived views instead.
