# Meeting Intelligence — Implemented Feature Testability Audit

**Audit date:** 26 December 2026  
**Scope:** Follow-on 118-feature cohort; only rows whose detailed status is `Implemented`  
**Working baseline:** central repository `main` at `df771b2e646a7eb85cbc19512c3c68bcd067270a`  
**Sources:** [Product Status Register](https://github.com/SaurabhT2/meeting-intelligence/blob/main/trackers/product-status-register.md) (blob `faa4fc480d1286e9b4bda2d053bffabe9d44e060`) and [590-scenario traceability](https://github.com/SaurabhT2/meeting-intelligence/blob/main/trackers/test-traceability.csv) (blob `5357203f4707407433b38d06d0def2dd2b7499a2`).

## 1. Scope reconciliation

The 173-row register defines the follow-on cohort as the 118 IDs outside the original 55-feature cohort. Recounting the detailed feature rows gives:

| Status | Count |
|---|---:|
| Implemented | 106 |
| Partial | 6 |
| Pending | 2 |
| Deferred | 3 |
| Not implemented | 1 |
| **Total** | **118** |

The prose summary in the register/README still contains older 103/104 implementation counts. This audit uses the 118 detailed feature rows as the row-level source and records the mismatch for correction after review.

## 2. Scenario-to-feature mapping baseline

The 590-row traceability CSV maps cases to feature IDs through the `case_id` prefix (`AND-Px-yy-nnn`). The 106 implemented features in this cohort account for **407 scenario rows**.

| Mapping status | Scenario cases |
|---|---:|
| Test file paths present on current main | 104 |
| Remap required | 19 |
| No test mapping | 284 |
| **Total** | **407** |

At feature level:
- **46** features have at least one current-main test-path mapping.
- **5** have every catalogue scenario mapped to a current-main test path.
- **41** have partial current-main mapping.
- **58** have no current-main path mapping yet.
- **2** have no scenario rows in the catalogue.

## 3. Automation inventory (not a pass rate)

| Scenario automation label | Cases |
|---|---:|
| Automated | 28 |
| Being automated | 95 |
| Not automated | 284 |
| **Total** | **407** |

Automation feasibility is a separate field. Most cases are classified as automatable, but that does not mean the test exists, is mapped to main, or has been run. The CSV includes each feature's detailed feasibility categories, test paths, methods and case IDs.

## 4. Source-code test discovery pass

The initial traceability file under-mapped tests. A direct current-main tree and test-source inspection found additional candidate test files beyond the traceability mappings. The updated CSV now records those paths separately from the formal scenario-to-test mapping.

- **100 of 106** implemented features now have at least one traceability or source-discovered test/validator path.
- **6** still have no candidate path in this first source-discovery pass: P1-35, P0-16, P1-33, P1-22, P2-30, P5-21.
- **70** feature rows received additional source-discovered test candidates in this pass.
- **98 of 106** have at least one candidate test file in API, Android, Local Agent or Web repositories whose latest inspected CI suite passed. This means autonomous unit/API/browser rerun is plausible for at least part of those features; it is not full acceptance coverage.
- One additional feature (P0-22) has an iOS static security validator in a passing iOS CI run; one (P0-21) has a central parity-calculator test file, but no current central CI run was found for it.
- **0 of 106** currently have every catalogue scenario labelled `AUTOMATED`; 28 scenario rows are `AUTOMATED`, 95 are `BEING_AUTOMATED`, and 284 are `NOT_AUTOMATED`.
- These are candidate mappings, not a claim that every acceptance scenario is covered. Some tests exercise only supporting logic or contracts; they still need a scenario-by-scenario relevance review.

The source discovery inspected current-main test trees and files in API, Android, Web and Local Agent, plus iOS static validation scripts. The API tree contains dedicated tests for worker scheduling, notes generation/templates, transcription providers, privacy/retention, grounded Q&A, Executive Insights, workflows, webhooks and locations. Android includes recording, audio clips, search filters, transcript export, reports, reminders and location unit tests. Web includes authenticated Phase 4, Phase 5 and Phase 6 browser suites. Local Agent includes Whisper, live-chunk, diarization, Ollama and queue-worker tests.

## 5. Latest inspected repository CI baseline

| Repository | Main SHA | Latest inspected run | Result |
|---|---|---|---|
| API | `c2b87faa31722137ceb04ec7b9826e4b256a5109` | [#1576](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/51949749334) | Quality/tests, browser functional acceptance and Supabase acceptance jobs passed |
| Web | `6e297b3aea06bf063b6e89c47804fa78ccb7c1ad` | [#375](https://github.com/SaurabhT2/meeting-intelligence-web/actions/runs/51795525114) | Lint, typecheck, production build and Playwright acceptance passed |
| Android | `a1318cdce794e00527f2dcca1589aea1f832b04b` | [#388](https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/51883560173) | Unit tests, lint, APK build and alignment passed; emulator acceptance remains queued |
| iOS | `3a75b1cfe9c1aee3d371d3d90afc1c6d66e1813c` | [#229](https://github.com/SaurabhT2/meeting-intelligence-ios/actions/runs/51795972060) | Swift/plist/security checks and simulator build passed |
| Local Agent | `32d0a79598466a1d3624f28811a4ece9ea60a4ba` | [#142](https://github.com/SaurabhT2/meeting-intelligence-local-agent/actions/runs/49196562490) | Unit tests, Ruff and Windows launcher parse passed |
| Central governance | `df771b2e646a7eb85cbc19512c3c68bcd067270a` | No push workflow on inspected commit | Tracker/evidence repository |

Repository-wide CI is supporting evidence only. It does not prove that every one of the 106 features has feature-specific acceptance coverage.

## 6. Classification rules for the next audit pass

- **Autonomous rerun candidate:** current-main test path exists and the test can run in CI/local test infrastructure without a user/device/provider action.
- **Environment-gated autonomous:** test is automatable but needs a disposable non-production DB, authenticated test identity, GPU/Local Agent, golden dataset or device farm.
- **Owner-assisted acceptance:** requires a real account, physical device, human quality judgement, provider consent or production-only evidence.
- **Mapping gap:** no current-main test path; inspect source and repository tests before concluding that no test exists.
- **Scenario gap:** feature has no scenario row; create feature-specific acceptance cases before claiming testability.

No feature is marked accepted by this inventory. This is an initial mapping baseline; current CI runs and live external acceptance must be tied back to each feature row before changing verification status.
