# Meeting Intelligence beta — 173-feature verification method audit

**Audit date:** 8 December 2026  
**Scope:** Core beta, with Android, iOS, Web, API and Windows Local Agent coverage assessed. All 173 canonical feature records are included in the audit; the scope label distinguishes core beta from extended/optional capability.  
**Change policy:** Verification planning and evidence mapping only. No product feature or production implementation changes.

## 1. Audit artefacts

- `beta-verification-method-matrix.csv` — one row for each of the 173 canonical features, including scope disposition, code/verification status, platform applicability, required verification methods, automation readiness, human/environment prerequisites, and existing scenario/mapping counts.
- `beta-verification-audit-173.csv` — feature-level audit ledger with evidence/next actions, candidate mapping disposition and platform applicability review.
- `beta-verification-candidate-mappings-p0-p1.csv`, `beta-verification-candidate-mappings-p2-p3.csv`, and `beta-verification-candidate-mappings-p4-p6.csv` — crosswalks of existing current-main test assets and the remaining acceptance gaps for features not linked in the original traceability inventory.
- `test-traceability.csv` — existing 590-scenario inventory; remains the source for scenario-level execution/mapping status.
- `product-status-register.md` — remains the sole source of feature-level Code status, Verified? and Verification %.

## 2. Beta scope classification

| Disposition | Features | Meaning |
|---|---:|---|
| Core foundation | 22 | Identity, platform, service, CI, privacy and release foundations |
| Core meeting workflow | 35 | Capture, transcription, notes and core meeting operations |
| Core workspace | 30 | Search, playback, editing, templates and meeting workspace |
| Core privacy and control | 5 | Consent, retention and data-control foundations |
| Core action management | 2 | My Actions dashboard and reminders |
| Core workflow governance | 1 | Approval, audit and rollback controls |
| Optional extension | 4 | Translation, noise reduction, photo attachment and default-on diarization |
| Extended intelligence | 19 | Meeting Q&A, retrieval, evidence and related intelligence |
| Extended memory and execution | 26 | Executive memory, decision and commitment intelligence |
| Agentic workflows | 10 | Specialist agents and workflow orchestration |
| Extended workflow execution | 2 | Approved follow-up execution and commitment carry-forward |
| External integrations | 7 | Calendar, email, task manager, CRM, ICS, webhooks and MCP |
| Optional location intelligence | 10 | Location tagging, maps, timelines and location-aware workflows |
| **Total** | **173** | |

**Interpretation:** The core beta candidate set is **95 features** (22 foundation, 35 meeting workflow, 30 workspace, 5 privacy/control, 2 action management and 1 workflow-governance feature). Four optional extensions and 74 extended/optional capabilities remain visible in the audit but are not silently included in the core beta acceptance gate. This is a verification prioritization, not a deletion or implementation change to the roadmap.

## 3. Existing test traceability baseline

The 590 scenario records reconcile as follows:

| Mapping status | Scenarios |
|---|---:|
| Test paths present on current main | 173 |
| Remapping required | 19 |
| No test mapping / not run | 398 |
| **Total** | **590** |

Additional inventory integrity findings:
- 169 canonical feature IDs have at least one linked scenario; four do not. 86 features now have at least one current-main mapped path; 87 still have none.
- Missing canonical scenario coverage: P3-11 and P3-12 (deferred), P3-13 and P3-14 (implemented).
- Thirteen Phase 3 scenario records (AND-P3-S01–S13) have generic IDs and no canonical feature linkage.
- Feature-linked scenario counts in the 173-row feature matrix total 574: 159 mapped to current-main paths, 19 require remapping and 396 have no test mapping. The remaining 16 rows in the 590-row catalogue are the 13 generic Phase 3 records and three out-of-catalogue P5-23/P5-24 records; they are not assigned to any canonical feature.
- Three scenario records refer to out-of-catalogue IDs P5-23 and P5-24.
- Existing traceability assignments name Android (86 scenarios) and API (92 scenarios) only. Web, iOS and Windows Local Agent have test assets, but need explicit feature-level traceability and current-main execution evidence.
- Of the 19 remap rows, 17 have no referenced test file present on current main; two have at least one path present but still need mapping review.

## 3.1 Core beta verification snapshot

The 95 core features currently have 386 feature-to-scenario links (a scenario may link to more than one feature):
- 87 Implemented, 5 Partial and 3 Pending.
- 2 Verified, 80 Partially verified and 13 Not verified.
- 103 scenario links point to current-main test files; 19 require remapping; 264 have no test mapping.
- 44 of the 95 features have at least one current-main mapped test path; 51 have none.

The feature matrix contains 591 feature-to-scenario links across all 173 features because three generic Phase 3 scenarios map to two canonical features each. This is not a count of unique scenario records: the unique traceability catalogue remains 590 rows. Of those, 173 have current-main test paths, 19 require remapping and 398 remain unmapped/not run.

## 4. Verification method taxonomy

Each feature is assigned one or more methods. Counts overlap because a single feature often requires multiple layers.

- **Static/build/unit/contract:** source invariants, compilation, unit tests, API schemas and error contracts.
- **API/database/storage/worker integration:** authenticated API behavior, ownership/RLS, migrations, signed URLs, job state, retry, retention and worker recovery.
- **Authenticated UI/E2E:** actual user flows on Web, Android and iOS, including multi-owner isolation and cross-client parity.
- **Emulator/physical-device:** recording lifecycle, permissions, interruptions, offline/reboot recovery, audio playback, GPS and push behavior. Emulator passes do not replace physical-device acceptance where hardware behavior matters.
- **Golden-data/AI evaluation:** reviewed reference audio, transcripts, diarization, summaries, decisions, actions, Q&A and retrieval relevance. Automated scoring must be supplemented by human review of sampled outputs.
- **Security/privacy/lifecycle:** negative authorization tests, consent boundaries, local-only isolation, export/delete propagation, retention and secret handling.
- **Provider sandbox:** non-production OAuth/provider credentials, test accounts, explicit user consent, idempotency and external side-effect/recovery checks.
- **Governance/manual sign-off:** policy, documentation, product decisions and release approval evidence.

## 5. Automation and human dependencies

The CSV records existing scenario feasibility labels and inferred requirements. Automation labels are not exclusive: the same feature can be CI-automatable and still require a physical device, provider sandbox or human quality review.

Autonomous execution is appropriate for deterministic unit, contract, API, DB, RLS, worker, UI regression and seeded golden-set tests when the environment and fixtures are available. Human time is required only for specific gates:
- Supplying or approving non-production credentials and test identities.
- Providing consent-cleared real audio and device access.
- Creating/reviewing golden reference transcripts and expected semantic outputs.
- Reviewing privacy, security, UX and release-signoff decisions.
- Accepting actual external provider side effects such as email delivery or calendar changes.

No production credentials, production data mutation or live external sends are part of this audit.

## 6. Platform coverage rule

For every feature, the matrix lists the platforms inferred from its recorded owner, dependencies and implementation evidence. This is the **verification target**, not a claim that the feature is already implemented on every platform. If a platform is not applicable, record the reason (e.g. native recording is Android/iOS, not Web). If it is expected but absent, record a parity gap rather than treating it as a passing test.

The beta-wide platform acceptance set is:
1. Android app
2. iOS app
3. Web client
4. API and Supabase services
5. Windows Local Agent

## 7. Execution order

1. Repair traceability first: map P3-13/P3-14, link the 13 generic Phase 3 scenarios, resolve P5-23/P5-24 and remap the 19 stale records.
2. Run current-main deterministic suites autonomously across all five runtime repositories and attach commit SHA + run URL + test result.
3. Complete the core end-to-end journeys: sign-in/session, recording/import, offline recovery, upload, transcription, notes, playback, search, actions, export/delete and owner isolation.
4. Run Android/iOS device acceptance for capture, interruptions, permissions, playback and recovery; use physical devices for hardware-dependent checks.
5. Run Local Agent GPU/audio acceptance and shared-GPU pipeline tests using consent-cleared fixtures.
6. Run AI-quality evaluation against a reviewed golden set; human-review a statistically useful sample before beta sign-off.
7. Keep extended/optional features separately reported; do not block core beta on a deferred feature unless it is a security/privacy dependency.

## 8. Evidence acceptance rule

A feature is not verified merely because:
- a test file exists;
- a repository-wide CI run is green;
- an implementation PR merged;
- a simulator build succeeds; or
- a synthetic test passes where the requirement is real-device, real-audio, cross-owner or provider behavior.

A passing feature-level gate must identify the test, current-main commit, run/result, applicable platform, fixture/environment and any manual sign-off. The canonical feature status register is updated only after those gates are satisfied.


## 9. Candidate test crosswalk completion — 8 December 2026

The detailed 173-feature inventory is in [`beta-verification-audit-173.csv`](beta-verification-audit-173.csv). Candidate evidence for the 96 features without a current-main test path in the original traceability catalogue is split into:
- [P0/P1 candidate crosswalk — 29 features](beta-verification-candidate-mappings-p0-p1.csv)
- [P2/P3 candidate crosswalk — 43 features](beta-verification-candidate-mappings-p2-p3.csv)
- [P4/P5/P6 candidate crosswalk — 24 features](beta-verification-candidate-mappings-p4-p6.csv)

These crosswalks review all 96 features that had no current-main test path linked in the original traceability CSV: 29 P0/P1 features, 43 P2/P3 features and 24 P4–P6 features. Fourteen scenario-to-test links have since been reconciled across nine feature IDs, leaving 87 features without any current-main mapped test path. This is a review of existing test assets and evidence gaps; it does not imply 96 missing tests and does not promote any feature verification status.

The complete scope classification contains **95 core features** (22 foundation, 35 meeting workflow, 30 workspace, 5 privacy/control, 2 action management and 1 workflow governance) and **78 optional/extended features** (4 optional extensions, 19 extended intelligence, 26 extended memory/execution, 10 agentic workflows, 2 extended workflow execution, 7 external integrations and 10 optional location-intelligence features). All 173 feature IDs are present exactly once in the repaired method matrix.
