# Platform Parity Register

**Canonical data:** [platform-parity-register.csv](platform-parity-register.csv) — 519 feature/client rows, 173 feature IDs × Android / Web / iOS.

## Approved scoring standard

**OWNER APPROVED — 2026-12-02**

**Purpose:** establish an evidence-backed baseline of functional parity across Android, Web and iOS for the 173-feature Meeting Intelligence inventory. This scorecard records the approved scoring standard; it does not itself assert a score or declare any platform release-ready.

## 1. Approved dimensions and weights

| Dimension | Weight | What is measured |
|---|---:|---|
| Capability coverage | 30% | Whether each applicable client exposes and supports the intended capability, including supported user flows and feature-flag state |
| Behavioral / workflow equivalence | 25% | Whether the same user intent produces equivalent outcomes, state transitions, validation and error handling across clients |
| Data and API-contract parity | 15% | Consistency of request/response contracts, persisted state, ownership, timestamps, sync semantics and cross-client visibility |
| Security, privacy and permissions | 15% | Authentication, owner isolation, RLS alignment, consent, data disclosure, secure storage and least-privilege behavior |
| Reliability and recovery | 10% | Offline behavior, retries, idempotency, cancellation, process-death recovery and observable failure states |
| UX and accessibility consistency | 5% | Discoverability, terminology, interaction feedback, accessibility semantics and platform-appropriate usability |

**Total: 100%.** API/backend is treated as the shared contract and evidence source, not as a fourth client platform.

## 2. Approved evidence scale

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

`weighted points = (evidence score / 4) × dimension weight`

- Exclude a dimension only when it is genuinely not applicable to that feature/client, and record the reason.
- Do not convert missing evidence to N/A; missing evidence scores 0 or 1 according to the scale.
- Calculate a weighted score per client and per phase.
- Calculate a feature-level parity gap as the difference between the highest and lowest applicable client scores.
- Report the number of applicable cells and evidence coverage beside every percentage; do not publish a percentage without its denominator.

## 4. Approved status bands and mandatory override

| Band | Rule |
|---|---|
| Green | Overall score ≥90%, maximum applicable client gap ≤0.5, and no critical security/privacy dimension below 3 |
| Amber | Overall score 75–89.9%, or maximum gap >0.5 and ≤1.0 |
| Red | Overall score <75%, maximum gap >1.0, or a critical P0 security/privacy capability is absent or unverified |

**Automatic Red override (explicitly approved by the product owner on 2026-12-02):** any critical P0 security, privacy or data-loss failure forces the overall scorecard status to **Red**, regardless of the weighted score, client gap or otherwise passing dimensions. This is a hard gate, not a deduction or compensating factor. Record the affected feature ID, evidence, severity, owner and remediation/acceptance criteria.

A score band never overrides an individual P0 security, privacy or data-loss blocker.

## 5. Baseline output

Publish:

1. Feature × client evidence matrix (Android / Web / iOS).
2. Per-phase weighted scores and evidence coverage.
3. Cross-client parity gaps, with the specific feature IDs causing each gap.
4. Critical security, privacy and data-loss exceptions.
5. Dependency owner, next acceptance action and target evidence for each gap.
6. Snapshot date, source inventory commit, client commit SHAs and CI/device run references.

The source of truth remains `trackers/master-feature-inventory.csv`. Scores must be derived from its feature IDs and linked test/evidence references; do not maintain a second feature inventory.

## 6. Owner approval record

On **2026-12-02**, the product owner explicitly approved:
- All six dimensions and their weights as listed above.
- The 0–4 evidence scale.
- Green / Amber / Red thresholds.
- The mandatory automatic Red override for any critical P0 security, privacy or data-loss failure.

No amendments were requested.

## 7. Current execution state

**Scoring standard: APPROVED. First evidence-backed baseline: RECORDED.**

The 173-feature × Android/Web/iOS × six-dimension matrix, client/phase weighted scores, evidence coverage and critical P0 exception register are committed in `trackers/parity-scorecard-baseline.csv` and `trackers/parity-scorecard-baseline.md`. P0-21 is complete as a baseline deliverable. The overall scorecard remains Red under the approved critical P0 override until the recorded security/privacy gates are closed.


## Baseline interpretation

**Snapshot:** 2026-12-02  
**Source inventory:** `trackers/master-feature-inventory.csv` blob `86cdbb23f21df249d653edb52b69ef2daf86765e`  
**Scope:** 173 feature IDs × Android / Web / iOS × six approved dimensions.  
**Matrix:** `trackers/parity-scorecard-baseline.csv` — one row per feature/client, six dimension scores and rationales.

## Executive result

**Historical baseline status: RED — automatic P0 override at the time this snapshot was calculated.** Since this baseline was produced, P0-03's two-hour signed-upload expiry/cleanup soak passed and merged, and P0-14's cross-client upload/notes disclosures were completed and merged. Those two automatic Red overrides are now closed. The numeric scores below are a historical snapshot based on legacy repository commits; they are not a current readiness score and must be recalculated against the active repositories before a release decision. P0-15 implementation and direct API-bypass tests are now complete; authenticated client runtime smoke remains optional release verification. P0-19 24-hour retention/runtime acceptance remains open.

| Client | Weighted evidence score | Applicable dimension cells | Cells scoring ≥2 | Evidence coverage |
|---|---:|---:|---:|---:|
| Android | 25.36% | 1014 | 37 | 3.6% |
| Web | 26.86% | 1014 | 46 | 4.5% |
| iOS | 25% | 1038 | 18 | 1.7% |

These are evidence scores, not feature-completion or release-readiness percentages. Low coverage reflects missing client-attributable test traceability as well as incomplete implementation.

## Phase scores

### Android

| Phase | Weighted evidence score |
|---|---:|
| Phase 0 | 31.18% |
| Phase 1 | 24.57% |
| Phase 2 | 24.68% |
| Phase 3 | 23.22% |
| Phase 4 | 25% |
| Phase 5 | 25.51% |
| Phase 6 | 25% |

### Web

| Phase | Weighted evidence score |
|---|---:|
| Phase 0 | 26.25% |
| Phase 1 | 24.57% |
| Phase 2 | 29.42% |
| Phase 3 | 23.22% |
| Phase 4 | 31.06% |
| Phase 5 | 25.51% |
| Phase 6 | 25% |

### iOS

| Phase | Weighted evidence score |
|---|---:|
| Phase 0 | 26.02% |
| Phase 1 | 24.57% |
| Phase 2 | 25.38% |
| Phase 3 | 23.22% |
| Phase 4 | 25% |
| Phase 5 | 25.51% |
| Phase 6 | 25% |

## Critical P0 exception register

| Feature | Current evidence / gap | Closure action |
|---|---|---|
| P0-03 — Migrations, RLS and storage policies | Two-hour local Supabase expiry soak passed in API PR #7 CI run `46842448160`; PR #7 merged as `24eaae9`. | Closed. Retain the merged isolated soak workflow for regression. |
| P0-14 — Privacy copy matches processing | iOS upload/manual/automatic notes disclosures, Android upload/live-chunk/notes disclosures and Web upload/notes disclosures are present. iOS PR #13 merged as `d53b520`; Android PR #14 and Web PR #26 are merged. | Closed for current client flows. Keep copy synchronized with future processing/retention changes. |
| P0-15 — Feature flags and release configuration | API fail-closed enforcement, Android/Web wiring and iOS PR #12 (`f6e8c1d`) are merged; API direct-bypass tests and iOS build passed. | Implementation closed. Optional authenticated cross-client runtime flag-flip smoke remains a release check. |
| P0-19 — Server-side live-chunk retention | Owner-validated API marker and Android local-session association are merged (API PR #18 `a0ebe91`; Android PR #13 `184c311`). Cleanup remains disabled; no data-loss event is evidenced. | Complete 24-hour retention/terminal-chunk and production runtime acceptance before enabling cleanup. |

P0-03 and P0-14 trigger automatic Red. P0-15 implementation is closed; optional client runtime smoke remains a release check. P0-19 remains a critical retention-control gap, but is not classified as an observed data-loss event because cleanup is disabled and the system fails closed.

## Largest cross-client evidence-score gaps

| Feature ID | Feature | Gap (0–100 feature score points) |
|---|---|---:|
| P4-21 | Strategic priority tracking | 60.0 |
| P2-10 | Rename and correct speaker labels | 56.3 |
| P4-16 | Pending decision dashboard | 56.3 |
| P2-17 | Bookmarks and timestamped highlights | 41.3 |
| P2-18 | Human text notes during recording | 41.3 |
| P4-23 | Cross-meeting risk detection | 41.3 |
| P2-06 | Trim recording and audio highlights | 37.5 |
| P2-08 | Audio export and shareable clips | 37.5 |
| P0-09 | Structured error reporting | 18.8 |
| P0-14 | Privacy copy matches processing | 18.8 |
| P0-17 | Documentation matches code | 18.8 |
| P0-04 | Offline recording and upload recovery | 16.3 |

## Source snapshots used (historical; superseded by current active repositories)

| Layer | Repository | Main-branch commit snapshot |
|---|---|---|
| Android | `voice-transcriber-android` | `1406e42f503a492789ffabcd609322e33faf2c52` |
| iOS | `meeting-workspace-ios` | `3e50c03d2ab604b8143a66426f47c8bc1e3f50e4` |
| Web | `whisper-platform-web` | `de0b57970d003d373588dfc7d79ea7aef0639ebd` |
| API | `whisper-platform-api` | `b67128e102bd46dcc4c9e7e432c195302823f47a` |

These are the latest commit snapshots returned by repository history lookup during this baseline run; recheck before subsequent implementation or release decisions.

## Scoring controls

- Approved weights: capability 30%, workflow 25%, API/data 15%, security/privacy 15%, reliability 10%, UX/accessibility 5%.
- 0: inventory explicitly marks a capability Pending, Deferred or Not implemented.
- 1: no completed passing evidence attributable to the client/dimension; implementation status alone is capped at 1.
- 2: focused unit/component tests or shared API/data focused tests pass.
- 3: relevant client integration/contract/CI acceptance passes.
- 4: explicit authenticated browser or physical-device E2E acceptance passes with retained evidence.
- N/A is used only where the feature title explicitly scopes the capability to another client. Missing client evidence is not N/A.
- Shared API/SQL evidence may support API/data parity and limited shared security evidence, but does not prove client UX or end-to-end workflow parity.
- Only completed positive test-execution sentences are credited. Pending, skipped, running, queued and "remains open" statements are not passes.
- Phase/client scores use the approved weighted formula. Evidence coverage is the proportion of applicable dimension cells scoring 2 or above.
- The master feature inventory remains the only feature inventory; this matrix is its scoring/evidence view.

## Limitations and next evidence actions

This is the first inventory-backed baseline, not yet a full source-code/test-artifact audit. The central inventory does not consistently include exact source-file paths, individual test names, artifact URLs or per-feature commit SHAs. Such cells remain at 1 rather than being inferred as passed.

Next refinement:
1. Attach exact source paths, test names and CI run/job URLs to every score ≥2.
2. Confirm feature-to-client applicability against current branch code where the inventory is ambiguous.
3. Close P0-03 expiry/security, P0-14 iOS/privacy, P0-15 server enforcement/runtime bypass and P0-19 marker-wiring gates.
4. Recalculate after accepted evidence is added.

No Vercel deployment, production database mutation or paid service was used.


## Source of truth

Feature identity and implementation status come from [master-engineering-tracker.csv](master-engineering-tracker.csv). The parity CSV is an evidence/scoring view, not a second feature inventory. Recalculate its inventory status and scores against the current master tracker and current main-branch evidence before using it for a release decision.
