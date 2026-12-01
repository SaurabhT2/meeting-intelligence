# P0-21 — Platform parity scorecard proposal

**PROPOSED — NOT APPROVED**

**Purpose:** establish an evidence-backed baseline of functional parity across Android, Web and iOS for the 173-feature Meeting Intelligence inventory. This proposal does not record a score or declare any platform release-ready. Dimensions, weights and thresholds require product-owner approval.

## 1. Proposed dimensions and weights

| Dimension | Proposed weight | What is measured |
|---|---:|---|
| Capability coverage | 30% | Whether each applicable client exposes and supports the intended capability, including supported user flows and feature-flag state |
| Behavioral / workflow equivalence | 25% | Whether the same user intent produces equivalent outcomes, state transitions, validation and error handling across clients |
| Data and API-contract parity | 15% | Consistency of request/response contracts, persisted state, ownership, timestamps, sync semantics and cross-client visibility |
| Security, privacy and permissions | 15% | Authentication, owner isolation, RLS alignment, consent, data disclosure, secure storage and least-privilege behavior |
| Reliability and recovery | 10% | Offline behavior, retries, idempotency, cancellation, process-death recovery and observable failure states |
| UX and accessibility consistency | 5% | Discoverability, terminology, interaction feedback, accessibility semantics and platform-appropriate usability |

**Total: 100%.** API/backend is treated as the shared contract and evidence source, not as a fourth client platform.

## 2. Proposed evidence scale

Score each applicable feature × client × dimension on a 0–4 scale:

| Score | Evidence standard | Interpretation |
|---:|---|---|
| 0 | No implementation or capability unavailable | Absent |
| 1 | Scaffold, partial implementation, feature disabled, or no credible test evidence | Partial |
| 2 | Implementation present and focused unit/component tests pass | Implemented, locally verified |
| 3 | Relevant integration/contract/CI acceptance passes | Integration verified |
| 4 | End-to-end browser or physical-device acceptance passes with retained evidence | Operationally verified |

A merged PR or successful compile alone cannot score 3 or 4. Mocked tests cannot establish a live integration or physical-device score of 4.

## 3. Calculation

For each applicable cell:

weighted points = (evidence score / 4) × dimension weight

- Exclude a dimension only when it is genuinely not applicable to that feature/client, and record the reason.
- Do not convert missing evidence to N/A; missing evidence scores 0 or 1 according to the scale.
- Calculate a weighted score per client and per phase.
- Calculate a feature-level parity gap as the difference between the highest and lowest applicable client scores.
- Report the number of applicable cells and evidence coverage beside every percentage; do not publish a percentage without its denominator.

## 4. Proposed status bands — approval required

| Band | Proposed rule |
|---|---|
| Green | Overall score ≥90%, maximum applicable client gap ≤0.5, and no critical security/privacy dimension below 3 |
| Amber | Overall score 75–89.9%, or maximum gap >0.5 and ≤1.0 |
| Red | Overall score <75%, maximum gap >1.0, or a critical P0 security/privacy capability is absent or unverified |

These bands are proposals only. A score band must never override an individual P0 security or data-loss blocker.

## 5. Baseline output

Once approved, publish:
1. Feature × client evidence matrix (Android / Web / iOS).
2. Per-phase weighted scores and evidence coverage.
3. Cross-client parity gaps, with the specific feature IDs causing each gap.
4. Critical security/privacy and reliability exceptions.
5. Dependency owner, next acceptance action and target evidence for each gap.
6. Snapshot date, source inventory commit, client commit SHAs and CI/device run references.

The source of truth remains trackers/master-feature-inventory.csv. Scores must be derived from its feature IDs and linked test/evidence references; do not maintain a second feature inventory.

## 6. Decisions required from product owner

Please approve or amend:
- The six dimensions and their weights.
- The 0–4 evidence scale.
- The Green / Amber / Red thresholds.
- Whether any additional critical P0 override rules are required.

**Current state:** no baseline has been scored. P0-21 remains open until these decisions are approved and the first evidence-backed matrix is produced.
