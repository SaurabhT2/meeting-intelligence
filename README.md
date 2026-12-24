# Meeting Intelligence

**Central documentation and governance hub** for the Meeting Intelligence (Meeting Workspace) product: roadmap, architecture, decisions, the one live status register, and test governance.

> This repository is **public** at the owner's explicit request. Never commit credentials, secrets, private recordings, transcripts, customer data or personal data.
> It is documentation only; it is not a runtime service, and no Vercel deployment is part of this workflow.

---

## Start here

| If you want to… | Open |
|---|---|
| Get the whole project on one page | [Consolidated handbook](docs/CONSOLIDATED-HANDBOOK.md) |
| See what is built and what is verified | [Product Status Register](trackers/product-status-register.md) (**the only live status file**) |
| Understand the plan | [Combined Product Plan and Roadmap v3.0](docs/product/combined-product-plan-v3.md) |
| Understand the system | [System architecture](docs/architecture/system-architecture.md) · [Repository map](docs/architecture/repository-map.md) |
| Review unified Teams / Meet / Zoom capture design | [Unified Meeting Capture Platform V1](docs/architecture/unified-meeting-capture-platform-v1.md) |
| Review current capture integration foundations | [Unified Meeting Capture current-state audit](docs/reviews/unified-meeting-capture-current-state-2026-12-15.md) |
| Check the interfaces and privacy | [API contracts](docs/architecture/api-contracts.md) · [Data flows and privacy](docs/architecture/data-flows-and-privacy.md) |
| See what the owner approved | [Phase 0 decisions](docs/decisions/phase0-owner-decisions.md) |
| Read the latest code-repository review | [Code repository review, 6 Dec](docs/reviews/code-repositories-review-2026-12-06.md) |
| Know how we test | [Test strategy](docs/testing/test-strategy.md) · [Acceptance criteria](docs/testing/acceptance-criteria.md) |
| See release and CI history | [Release history](docs/releases/release-history.md) |
| Find the live 590-scenario test register | [trackers/test-traceability.csv](trackers/test-traceability.csv) |
| Find old trackers and evidence | [Tracker archive](trackers/archive/README.md) · [Workbook snapshot](source-workbook-snapshot/README.md) |

---

## Repository layout

```
docs/                       Plan, architecture, decisions, testing, handbook
trackers/                   Product Status Register + live 590-scenario register; archive/ is audit evidence only
source-workbook-snapshot/   Historical 30 Nov 2026 workbook exports, kept unchanged
tools/tracker-validation/   Standard-library validator for the tracker data
```

## Code repositories

| Platform | Repository |
|---|---|
| Android | [meeting-intelligence-android](https://github.com/SaurabhT2/meeting-intelligence-android) |
| iOS | [meeting-intelligence-ios](https://github.com/SaurabhT2/meeting-intelligence-ios) |
| Web | [meeting-intelligence-web](https://github.com/SaurabhT2/meeting-intelligence-web) |
| API | [meeting-intelligence-api](https://github.com/SaurabhT2/meeting-intelligence-api) |
| Windows Local Agent | [meeting-intelligence-local-agent](https://github.com/SaurabhT2/meeting-intelligence-local-agent) |

For unified meeting capture, the provider-neutral foundation and Google Meet organiser-side flow are merged into API `main` (PR #103) and Web `main` (PR #61). The attendee-side Workspace Events path is implemented in the API but remains disabled pending verified billing controls, per-owner Pub/Sub provisioning, scheduled renewal and real-account end-to-end acceptance. The central architecture and dated audits are maintained in this repository. The Windows Local Agent remains inference-only on `main`; Android and iOS are outside the first implementation slice.

---

## Status snapshot, 5 December 2026

These are **implementation** counts. They are not a claim that work has passed acceptance.

### Features (173 across Phases 0–6)

| Code status | Count | | Verification | Count |
|---|---:|---|---:|---:|
| Implemented | 113 | | Verified | 11 |
| Partial | 48 | | Partially verified | 62 |
| Pending | 9 | | Not verified | 100 |
| Deferred | 2 | | | |
| Not implemented | 1 | | | |

### Test scenarios (590)

| Automated | Being automated | Not automated | Cannot be automated |
|---:|---:|---:|---:|
| 30 | 148 | 412 | 0 |

An older workbook summary reports 23 / 34 / 533. The row-level scenario CSV (30 / 148 / 412) is authoritative; see the [handbook](docs/CONSOLIDATED-HANDBOOK.md#g-testing-and-quality).

### Latest `main` CI (re-checked live 6 Dec)

| Platform | Commit | Result |
|---|---|---|
| Android | `5428131` | ✅ Passed on 6 Dec (build + emulator acceptance); the 5 Dec failure was fixed by PR #24 |
| iOS | `5e16fa5` | ✅ Passed |
| Web | `c6bc39e` | ✅ Passed |
| API | `2c0f1a3` | ✅ Passed (P0-03 two-hour soak skipped) |
| Local Agent | `e3a91a5` | ✅ Passed (88 tests) |

CI is commit-specific and does not replace physical-device, production or real-data acceptance. The Local Agent 2.0 API broker is on `main` but **not deployed**; cutover needs the dedicated token, feature flags and an API deployment.

---

## Governance rules

1. The **Product Status Register** is the single live status source. Do not keep separate live feature, phase, parity, security or repository trackers.
2. Implementation status and verification status are separate. *Implemented* does not mean accepted or release-ready.
3. A test mapped to source code is not a passing test. Execution status must cite a concrete run and commit.
4. Do not mark a scenario "Cannot be automated" before a documented feasibility review.
5. Do not delete or retire source documentation in the code repositories until it has been compared and reconciled with this hub.
6. Platform-specific detail stays in the owning repository; cross-platform plans, status, decisions and governance stay here.
7. Archived files are audit evidence. Update the register, not the archive.
8. No Vercel deployment is part of this documentation workflow.
