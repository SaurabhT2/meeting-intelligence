# P0-21 — First evidence-backed parity baseline

**Snapshot date:** 2026-12-02  
**Source inventory:** `trackers/master-feature-inventory.csv` at blob `86cdbb23f21df249d653edb52b69ef2daf86765e`  
**Scope:** 173 feature IDs × Android / Web / iOS × six approved dimensions.  
**Matrix:** `trackers/parity-scorecard-baseline.csv` (one row per feature × client × dimension).

## Executive result

**Overall status: RED — automatic P0 override.**

The weighted evidence scores are low because this is a strict evidence audit, not an implementation percentage. A feature marked Implemented without dimension-specific client evidence is capped at 1. Scores 2–4 require passing tests of the corresponding dimension; score 4 requires explicit retained browser/physical-device E2E acceptance. No evidence has been invented or promoted from a compile/build alone.

| Client | Weighted evidence score | Dimension cells assessed | Cells scoring ≥2 | Evidence coverage |
|---|---:|---:|---:|---:|
| Android | 26.86% | 1014 | 112 | 11% |
| Web | 29.83% | 1014 | 145 | 14.3% |
| iOS | 26.51% | 1038 | 95 | 9.2% |

These are evidence scores, not release-readiness percentages. They must be read alongside the evidence coverage denominator. A low score can reflect missing traceability as well as missing implementation.

## Phase scores by client

### Android

| Phase | Weighted evidence score |
|---|---:|
| Phase 0 | 32.01% |
| Phase 1 | 23.57% |
| Phase 2 | 25.64% |
| Phase 3 | 21.25% |
| Phase 4 | 24.47% |
| Phase 5 | 29.32% |
| Phase 6 | 45.38% |

### Web

| Phase | Weighted evidence score |
|---|---:|
| Phase 0 | 31.74% |
| Phase 1 | 24.04% |
| Phase 2 | 27.79% |
| Phase 3 | 22.76% |
| Phase 4 | 30.48% |
| Phase 5 | 27.39% |
| Phase 6 | 71.75% |

### iOS

| Phase | Weighted evidence score |
|---|---:|
| Phase 0 | 33.07% |
| Phase 1 | 23.82% |
| Phase 2 | 24.49% |
| Phase 3 | 19.8% |
| Phase 4 | 24.47% |
| Phase 5 | 27.39% |
| Phase 6 | 45.5% |

## Critical P0 exception register

| Feature | Current inventory state | Finding | Automatic Red |
|---|---|---|---|
| P0-03 — Migrations, RLS and storage policies | Partial | Short signed-upload contract evidence exists, but the two-hour signed-upload expiry/cleanup acceptance is still running. Critical security acceptance is not yet complete. | **Yes — critical security control remains unverified** |
| P0-14 — Privacy copy matches processing | Partial | Android and Web disclosure work has passing CI evidence; combined iOS disclosure CI remains pending, and live-chunk/retention disclosures still need cross-client verification. | **Yes — critical privacy parity remains unverified** |
| P0-15 — Feature flags and release configuration | Partial | API server-side enforcement CI and iOS build/merge remain outstanding; direct API bypass and all-client runtime flag acceptance remain. | **Critical security/release control gap; tracked as an additional P0 exception** |
| P0-19 — Server-side live-chunk retention | Partial | Final-transcript marker RPC exists and is catalog-verified, but final-transcript completion is not wired to it. Cleanup remains disabled and missing markers fail closed; no data-loss event is evidenced. | **Not independently triggered on current evidence; critical data-retention gate remains open** |

The scorecard is **Red** regardless of the weighted scores because P0-03 and P0-14 meet the approved critical-security/privacy-unverified override. P0-19 is explicitly not described as an observed data-loss event: the cleanup gate remains disabled, which is the safe fail-closed behavior.

## Largest observed cross-client score gaps

| Feature ID | Feature | Gap (0–100 feature score points) |
|---|---|---:|
| P4-23 | Cross-meeting risk detection | 63.8 |
| P2-21 | User-created templates | 56.3 |
| P3-17 | Prompt versioning and output validation | 56.3 |
| P4-16 | Pending decision dashboard | 56.3 |
| P6-01 | Optional recording location tagging | 56.3 |
| P2-18 | Human text notes during recording | 45.0 |
| P0-14 | Privacy copy matches processing | 37.5 |
| P6-02 | Exact GPS or approximate locality | 37.5 |
| P6-06 | Location-based meeting search/history | 37.5 |
| P6-10 | Export and delete location metadata independently | 37.5 |
| P6-05 | Start/end location snapshots | 35.0 |
| P6-07 | Associate location with customer/project | 30.0 |
| P6-09 | Travel meeting timeline | 30.0 |
| P5-11 | My Actions dashboard | 25.0 |
| P4-21 | Strategic priority tracking | 20.0 |

## Scoring method and controls

- Weights: capability 30%, workflow 25%, API/data 15%, security/privacy 15%, reliability 10%, UX/accessibility 5%.
- Score 0: inventory explicitly says Pending, Deferred or Not implemented.
- Score 1: partial/implemented status but no completed, dimension-specific passing evidence; or client-specific evidence is absent.
- Score 2: focused client/unit/component or API/data tests pass.
- Score 3: relevant integration/contract/CI acceptance passes.
- Score 4: explicit end-to-end browser or physical-device acceptance passes with retained evidence.
- N/A is used only when the feature title explicitly scopes the capability to another platform. Missing client evidence is not N/A.
- Shared API/SQL evidence may support API/data and limited security dimensions, but is not treated as proof of client UX or end-to-end workflow parity.
- Client-specific evidence is extracted from the inventory's test execution and acceptance fields. Evidence not clearly attributable to a client is not promoted to a client score.
- Phase scores use the same weighted formula, excluding only explicitly N/A cells. Evidence coverage is the proportion of applicable dimension cells with score ≥2.
- The source inventory remains authoritative. This matrix is an evidence view, not a second feature inventory.

## Baseline limitations and next evidence actions

This is the first inventory-backed baseline, not yet a full source-code/test-artifact audit. The inventory does not consistently carry client-specific test IDs, artifact links or exact commit SHAs for every feature. Those cells are conservatively scored 1 rather than inferred as passed. The next refinement should:
1. Verify the 173 feature-to-client applicability map against the current platform branches.
2. Attach exact source file paths, test names, CI run/job URLs and client commit SHAs to every score ≥2.
3. Resolve P0-03 expiry/security acceptance, P0-14 iOS/live-chunk/retention disclosure acceptance and P0-15 server enforcement/runtime bypass gates.
4. Wire P0-19 final-transcript completion to the marker RPC and only enable cleanup after the full retention gate passes.
5. Recalculate the weighted scores and parity gaps after those evidence updates.

No Vercel deployment, production database mutation, or paid service was used for this baseline.
