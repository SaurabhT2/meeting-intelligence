# Meeting Intelligence

**Project-wide documentation, roadmap, feature inventory and test governance.**

This repository is the central documentation hub for the five Meeting Intelligence implementation repositories. It is currently public, as explicitly requested by the project owner. Do not place credentials, secrets, private recordings, transcripts, customer data or personal data here.

## Start here

- [Combined Product Plan and Roadmap v3.0](docs/product/combined-product-plan-v3.md)
- [Repository map and active branch snapshot](docs/architecture/repository-map.md)
- [Platform repository and feature dependency map](trackers/platform-repository-dependency-map.md)
- [System architecture](docs/architecture/system-architecture.md)
- [API contracts](docs/architecture/api-contracts.md)
- [Data flows and privacy](docs/architecture/data-flows-and-privacy.md)
- [Master feature inventory — 173 features](trackers/master-feature-inventory.csv)
- [Phase-wise feature status dashboard](trackers/phase-wise-status.md)
- [Main-branch reconciliation — 3 December 2026](trackers/main-branch-reconciliation-2026-12-03.md)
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

Snapshot date: **2026-12-05**. Counts verified directly against all 173 rows in `trackers/master-feature-inventory.csv`; these are implementation-status counts, not a claim that all work has passed acceptance.

| Inventory | Count / status |
|---|---:|
| Roadmap features, Phases 0–6 | 173 |
| Feature status: Implemented | 113 |
| Feature status: Partial | 48 |
| Feature status: Pending | 9 |
| Feature status: Unverified | 0 |
| Feature status: Deferred | 2 |
| Feature status: Not implemented | 1 |
| Distinct test scenario IDs | 590 |
| Test scenarios: Automated | 30 |
| Test scenarios: Being automated | 148 |
| Test scenarios: Not automated | 412 |
| Test scenarios: Cannot be automated | 0 |

**Important reconciliation note:** an older workbook summary tab reports 23 Automated / 34 Being automated / 533 Not automated. The row-level 590-scenario CSV imported here contains 30 / 148 / 412. The row-level CSV is preserved unchanged and the discrepancy is recorded in [tracker notes](trackers/README.md). Reconcile the workbook summary before using its aggregate counts.

## Main-branch CI snapshot — 3 December 2026

| Platform | Main commit | Latest main CI | Result |
|---|---|---|---|
| Android | `9fefcc269caf4f68b1c118cf275eac84a8cc2c48` | [46868137068](https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/46868137068) | Hosted build passed; trusted emulator acceptance remains queued |
| iOS | `c449ce9277968961af2d05cf8a1ac6c228901d9d` | [46891269015](https://github.com/SaurabhT2/meeting-intelligence-ios/actions/runs/46891269015) | Build passed |
| Web | `76f0d7846f6174d7b0de14d2febaff28b986a8b3` | [46865456461](https://github.com/SaurabhT2/meeting-intelligence-web/actions/runs/46865456461) | Lint, typecheck, production build and Playwright passed |
| API | `c6e1308e0b5859404940c7b58c80b8b0db70e0ba` | [46865840329](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/46865840329) | Quality/tests, local Supabase Phase 0/P6 and Web browser acceptance passed; optional two-hour expiry soak skipped on this push |

Android's latest main workflow is not fully complete until the queued emulator job runs. CI results are scoped to their configured checks and do not replace physical-device, production or real-data acceptance.

## Governance rules

1. One project-wide feature inventory and one 590-scenario traceability register live here.
2. Implementation status and verification status are separate. Implemented does not mean accepted or release-ready.
3. A test mapped to source code is not automatically a passing test. Execution status must cite a concrete run and commit.
4. Do not mark a scenario "Cannot be automated" until feasibility has been reviewed and documented.
5. Do not delete or retire source documentation in the four code repositories until it has been compared and reconciled with this hub.
6. Keep platform-specific implementation details in their owning code repository; keep cross-platform plans, status, decisions and governance here.
7. No Vercel deployment is part of this documentation workflow.

## Code repositories

The five active implementation repositories are [Android](https://github.com/SaurabhT2/meeting-intelligence-android), [iOS](https://github.com/SaurabhT2/meeting-intelligence-ios), [Web](https://github.com/SaurabhT2/meeting-intelligence-web), [API](https://github.com/SaurabhT2/meeting-intelligence-api) and [Windows Local Agent](https://github.com/SaurabhT2/meeting-intelligence-local-agent). The central documentation repository is this repository. All six repositories currently have only `main`; see the [verified repository map](docs/architecture/repository-map.md) and [feature dependency map](trackers/platform-repository-dependency-map.md).
