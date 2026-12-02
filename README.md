# Meeting Intelligence

**Project-wide documentation, roadmap, feature inventory and test governance.**

This repository is the central documentation hub for the four Meeting Intelligence codebases. It is currently public, as explicitly requested by the project owner. Do not place credentials, secrets, private recordings, transcripts, customer data or personal data here.

## Start here

- [Combined Product Plan and Roadmap v3.0](docs/product/combined-product-plan-v3.md)
- [Repository map and active branch snapshot](docs/architecture/repository-map.md)
- [System architecture](docs/architecture/system-architecture.md)
- [API contracts](docs/architecture/api-contracts.md)
- [Data flows and privacy](docs/architecture/data-flows-and-privacy.md)
- [Master feature inventory — 173 features](trackers/master-feature-inventory.csv)
- [Phase-wise feature status dashboard](trackers/phase-wise-status.md)
- [Wave 1 execution status](trackers/wave-1-execution-status.md)
- [Wave 2 execution status](trackers/wave-2-execution-status.md)
- [590-scenario automation traceability](trackers/automation-590-scenario-traceability.csv)
- [Tracker definitions and status rules](trackers/README.md)
- [Test strategy](docs/testing/test-strategy.md)
- [Acceptance criteria](docs/testing/acceptance-criteria.md)
- [CI validation matrix](trackers/ci-validation-matrix.md)
- [Historical workbook sheet exports](source-workbook-snapshot/README.md)
- [Decision register](docs/decisions/phase0-owner-decisions.md)
- [Release and validation history](docs/releases/release-history.md)

## Current tracker snapshot

Snapshot date: **2026-12-02**. Counts verified directly against all 173 rows in `trackers/master-feature-inventory.csv`; these are implementation-status counts, not a claim that all work has passed acceptance.

| Inventory | Count / status |
|---|---:|
| Roadmap features, Phases 0–6 | 173 |
| Feature status: Implemented | 92 |
| Feature status: Partial | 65 |
| Feature status: Pending | 13 |
| Feature status: Unverified | 1 |
| Feature status: Deferred | 2 |
| Feature status: Not implemented | 1 |
| Distinct test scenario IDs | 590 |
| Test scenarios: Automated | 30 |
| Test scenarios: Being automated | 148 |
| Test scenarios: Not automated | 412 |
| Test scenarios: Cannot be automated | 0 |

**Important reconciliation note:** an older workbook summary tab reports 23 Automated / 34 Being automated / 533 Not automated. The row-level 590-scenario CSV imported here contains 30 / 148 / 412. The row-level CSV is preserved unchanged and the discrepancy is recorded in [tracker notes](trackers/README.md). Reconcile the workbook summary before using its aggregate counts.

## Governance rules

1. One project-wide feature inventory and one 590-scenario traceability register live here.
2. Implementation status and verification status are separate. Implemented does not mean accepted or release-ready.
3. A test mapped to source code is not automatically a passing test. Execution status must cite a concrete run and commit.
4. Do not mark a scenario "Cannot be automated" until feasibility has been reviewed and documented.
5. Do not delete or retire source documentation in the four code repositories until it has been compared and reconciled with this hub.
6. Keep platform-specific implementation details in their owning code repository; keep cross-platform plans, status, decisions and governance here.
7. No Vercel deployment is part of this documentation workflow.

## Code repositories

See [Repository map](docs/architecture/repository-map.md) for current names, branch heads and the approved-but-not-yet-executed rename plan.
