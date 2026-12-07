# Meeting Intelligence — Product Status Register

**Single operational source of truth**  
**Branch:** `main`  
**Baseline:** 5 December 2026  
**Scope:** Product → platforms → capabilities → features → code / verification / dependencies

> This file replaces the separate live feature, phase, parity and security status views. Feature-level status must be maintained here. Supporting historical evidence may remain archived, but it must not become a competing status source.

## 0. Canonical status snapshot — 7 December 2026

This is the **only authoritative product/feature status record**. All 173 feature rows below were counted from this file on the audited `main` branch. These counts are a snapshot, not a separate tracker.

| Code status | Features |
|---|---:|
| Implemented | 125 |
| Partial | 36 |
| Pending | 9 |
| Deferred | 2 |
| Not implemented | 1 |
| **Total** | **173** |

| Verification status | Features |
|---|---:|
| Verified | 3 |
| Partially verified | 72 |
| Not verified | 98 |
| **Total** | **173** |

**Interpretation:** Code status and verification status are independent. “Implemented” does not mean accepted; “Partial” does not mean the same percentage across features. Do not use the superseded 48-feature acceptance matrix or any archived tracker to report current counts. Update the relevant feature row here first; update supporting test-traceability evidence separately without creating another feature-status narrative.


## 1. Product definition

**Product:** Meeting Intelligence (user-facing workspace: **Meeting Workspace**).

**Product purpose:** A shared workspace that captures or imports meetings, converts audio into searchable transcripts, produces structured notes and summaries, and turns meeting context into retrievable knowledge, decisions, commitments and approved follow-up workflows.

**Core product characteristics**
- **Multiple processing paths:** Android on-device transcription; explicitly selected Shared GPU transcription through the API and a user-controlled Windows Local Agent; optional processing modes remain consent- and feature-flag-controlled.
- **Shared workspace:** Android, iOS and Web use a common identity and backend for owner-scoped meetings, transcripts, notes and related records.
- **Local inference boundary:** The Local Agent performs Faster-Whisper transcription and optional pyannote diarisation on the Windows host. It authenticates to the API broker and does not hold Supabase credentials.
- **API-owned orchestration:** The API owns authentication/authorization, job creation, queue selection, leases, retries, cancellation, signed URLs, persistence and worker state.
- **Separate assistant runtime:** Meeting notes and assistant Q&A/embedding work use the API-owned local-model worker path (Ollama); this is distinct from the transcription Local Agent.
- **Progressive intelligence:** The product roadmap extends from transcription and notes to cross-meeting retrieval, personal/customer/project memory, decision and commitment intelligence, specialist agents, integrations and consent-based location context.

**Product architecture at a glance**

`Android / iOS / Web → Meeting Intelligence API ↔ Supabase`

`Meeting Intelligence API → authenticated broker → Windows Local Agent (Faster-Whisper / optional pyannote)`

`API-owned local-model worker → Ollama (notes, assistant Q&A and embeddings)`

The Local Agent is a runtime dependency, not a fourth end-user client. The central `meeting-intelligence` repository is governance/documentation, not a runtime service.

## 2. Supported platforms and repository map

| Platform / component | Supported | Repository | Role and current boundary |
|---|---|---|---|
| Android | Yes | [meeting-intelligence-android](https://github.com/SaurabhT2/meeting-intelligence-android) | Native capture, local transcription, Shared GPU flow, workspace, playback and Android device integration |
| iOS | Yes | [meeting-intelligence-ios](https://github.com/SaurabhT2/meeting-intelligence-ios) | Native recording, upload, shared meeting workspace, transcript and notes experience; iOS 17+ |
| Web | Yes | [meeting-intelligence-web](https://github.com/SaurabhT2/meeting-intelligence-web) | Browser workspace and cross-meeting intelligence UI |
| Backend / API | Yes — system component | [meeting-intelligence-api](https://github.com/SaurabhT2/meeting-intelligence-api) | Shared authenticated API, data/queue control plane and API-owned assistant worker |
| Windows Local Agent | Yes — conditional runtime component | [meeting-intelligence-local-agent](https://github.com/SaurabhT2/meeting-intelligence-local-agent) | Owner-controlled Windows GPU inference runtime; availability depends on host, API broker configuration and worker being online |
| Central governance | Yes — non-runtime | [meeting-intelligence](https://github.com/SaurabhT2/meeting-intelligence) | This product register, architecture and release governance; not a product platform |

### Repository baseline — freshly re-read 7 December 2026

The following are the exact `main` HEADs used for this feature reconciliation. They supersede the 5–6 December baseline above. A green repository CI run is not equivalent to full product acceptance.

| Repository | Branch | Audited HEAD |
|---|---|---|
| meeting-intelligence | main | `36a3882b4af89139ceecc90a948f240940486f22` |
| meeting-intelligence-android | main | `1dd9e13f913e3ae315016e6a1e0f22077a75ff1e` |
| meeting-intelligence-ios | main | `337d39f163eef6672d6d9e5e86a7810befafd6c5` |
| meeting-intelligence-web | main | `5af6c3f8376260f5677680c4fb4959198eea11db` |
| meeting-intelligence-api | main | `6a20834ab77fef753b55a33ec4cecbef7f230495` |
| meeting-intelligence-local-agent | main | `82ab16bb66fd90dd57db023a5a4e27dff774b91b` |

### Current main CI evidence used in this audit

| Repository | Run | Result | What it proves / does not prove |
|---|---:|---|---|
| Android | [47734850336](https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/47734850336) | Build, unit tests, lint, APK and 16 KB alignment passed; emulator acceptance queued | Host-side checks passed; no emulator/device acceptance claim |
| iOS | [47729811756](https://github.com/SaurabhT2/meeting-intelligence-ios/actions/runs/47729811756) | Passed | Swift parse, security and Phase 6 contract scripts, DST formatter test and simulator build; no full UI/XCTest suite |
| Web | [47761927745](https://github.com/SaurabhT2/meeting-intelligence-web/actions/runs/47761927745) | Passed | Lint, typecheck, production build and Phase 6 Playwright browser acceptance; workflow explicitly filters browser tests to Phase 6 |
| API | [47760231620](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/47760231620) | Passed, except separate P0-03 two-hour soak skipped | Ruff, full pytest, Phase 0 security, P1-28 owner isolation, signed-upload URL contract, Phase 5 workflow-control-plane SQL acceptance and Phase 6 DB acceptance passed |
| Local Agent | [47724772932](https://github.com/SaurabhT2/meeting-intelligence-local-agent/actions/runs/47724772932) | Passed | Current-main Python unit tests and Ruff passed |
| Central governance | No CI workflow run found | No CI evidence | Documentation repository; feature-status review is manual |

The Web Phase 4 authenticated Playwright file exists but is not selected by the current Web CI command, which runs only the Phase 6 location suite. The API browser job has no E2E identity credentials, so it does not substitute for authenticated Phase 4 UI acceptance.

## 3. Product capability coverage

The matrix below is the product-level view. The client columns indicate whether the capability has an explicitly mapped implementation/dependency in that client repository. API and Local Agent columns show runtime involvement, not end-user platform availability.

**Interpretation:** `Yes` means at least one child feature in that capability is explicitly mapped to the repository. `No` means no such mapping is recorded in the current feature inventory; it does not prove technical impossibility or a product decision not to support it. A capability-level Yes does not mean every child feature is complete or verified.

| Capability | Android | iOS | Web | API | Local Agent |
|---|---:|---:|---:|---:|---:|
| Platform foundation, integration & engineering | Yes | Yes | Yes | Yes | No |
| Product governance & parity | No | No | No | No | No |
| Meeting capture, live sessions & recovery | Yes | Yes | Yes | Yes | Yes |
| Transcription & speaker intelligence | Yes | Yes | Yes | Yes | Yes |
| Playback & transcript workspace | Yes | Yes | Yes | Yes | No |
| Meeting notes & summaries | Yes | Yes | Yes | Yes | Yes |
| Meeting library, sharing & export | Yes | Yes | Yes | Yes | No |
| Runtime operations & job orchestration | Yes | Yes | Yes | Yes | Yes |
| Privacy, security & platform controls | Yes | Yes | Yes | Yes | No |
| Privacy, security & processing controls | Yes | Yes | Yes | Yes | Yes |
| Quality, evaluation & acceptance | No | No | No | Yes | Yes |
| AI assistant, retrieval & evaluation | Yes | Yes | Yes | Yes | Yes |
| Personal, people & relationship memory | Yes | Yes | Yes | Yes | No |
| Decision, commitment & action intelligence | Yes | Yes | Yes | Yes | No |
| Agentic workflows & integrations | Yes | Yes | Yes | Yes | No |
| Location & contextual intelligence | Yes | Yes | Yes | Yes | No |

## 4. Capability detail and feature traceability

## Percentage calculation rules — evidence-based only

**The percentage fields are intentionally `Not assessed` until each feature has a defined, auditable denominator.** Do not infer percentages from Code status or Verified? labels, PR merge state, file counts, or repository-wide CI.

- **Implementation %** = completed, feature-specific implementation gates ÷ total agreed implementation gates × 100.
- **Verification %** = passed, feature-specific verification gates ÷ total required verification gates × 100.
- Each feature must first have a finite checklist of implementation gates and verification gates derived from its intended scope and acceptance criteria. Record each gate as Done, Partial, Blocked or Not started, with a link or concrete evidence for Done/Partial.
- Count a gate as Done only when its acceptance condition is met in the current `main` code. A merged PR or passing unrelated CI job is not sufficient evidence.
- A partially completed gate does not count as a completed gate. If partial credit is genuinely measurable, split that gate into smaller independently testable gates before calculating the percentage.
- Exclude a feature from aggregate averages while its denominator is undefined; report the number assessed alongside any aggregate.
- Keep Code status and Verified? as qualitative roll-ups. They do not determine either percentage.

## 5. Current implementation roll-up

| Code status | Feature count |
|---|---:|
| Implemented | 125 |
| Partial | 36 |
| Pending | 9 |
| Deferred | 2 |
| Not implemented | 1 |
| **Total** | **173** |

These are code/inventory states, not a release-readiness score. The verification column in each capability section is the separate evidence view.

### Fresh verification roll-up

| Verification status | Feature count |
|---|---:|
| Verified | 3 |
| Partially verified | 71 |
| Not verified | 99 |
| **Total** | **173** |

The verification bar is deliberately stricter than “PR merged” or “repository CI green.” Verified means current-main, feature-specific evidence exists at the layer the feature claims. A passing API unit test can support partial verification when client integration or acceptance remains open.

## 6. Fresh 173-feature reconciliation — 7 December 2026

All 173 feature rows above were re-read against the current `main` source trees of the six repositories listed above. The previous roll-up (113 Implemented / 48 Partial / 9 Pending / 2 Deferred / 1 Not implemented) did not match the 173 feature rows on central `main`; the row-level counts before this audit were 118 / 43 / 9 / 2 / 1. The row-level status was recalculated rather than copying the old roll-up.

The following implementation-status corrections were made after inspecting current code and contracts:
- **P0-17 Documentation matches code:** downgraded to Partial. The current parity-scorecard documents disagree about whether the starting score is approved; the score remains provisional.
- **P0-21 Parity scorecard baseline:** downgraded to Partial / Not verified. Owner approval of the weights is recorded, but the feature × client evidence matrix and approved starting score are not complete.
- **P1-16 Timestamp-linked notes:** upgraded to Implemented. Current Android, iOS and Web clients all contain timestamp-to-source-audio navigation, backed by API timestamped-note data. Verification remains Partial because the full authenticated, physical-device cross-client acceptance is incomplete.
- **P1-35 Split MainActivity into per-screen files:** upgraded to Implemented after re-reading Android main. `MainActivity.kt` is 52 lines; PR #27 is merged and current-main unit tests/lint/APK/alignment passed. Emulator acceptance remains queued, so verification stays Partially verified.
- **P5-11 My Actions dashboard:** upgraded to Implemented after merging the iOS initial-load refresh fix (PR #26, commit `292e92ff8d9a3cdc19f82a92ef8d65ba176cceca`). iOS CI run 47775789896 passed; authenticated two-user cross-client acceptance remains open, so verification stays Partially verified.
- **P3-07 Reports from selected meetings:** upgraded to Implemented after re-reading current API, Web, Android and iOS main. The iOS selected-meeting report panel is present and calls the owner-scoped report API; 1–20 meeting selection and citations are implemented across clients. Local-model end-to-end, citation-quality and device/browser acceptance remain open, so verification stays Partially verified.
- **P5-18 Automatic commitment carry-forward:** downgraded to Partial. Current implementation is an explicit, user-triggered carry-forward action; it is not unattended automatic carry-forward.

Verification corrections:
- **P0-03** now cites current API main run 47760231620. Migration reset, local security/RLS, storage provisioning and signed-upload URL contract passed; the separate two-hour expiry soak was skipped.
- **P0-14 and P0-15** are Partially verified, not Verified: source code and API/client contracts exist, but full cross-client authenticated acceptance is absent.
- **P0-16** is Verified from the explicit approval record for all 11 owner decisions in `docs/decisions/phase0-owner-decisions.md`.
- **P0-21** is Not verified.
- **P3-17** remains Verified at the API prompt-version/output-validation contract layer; human-reviewed model-quality evaluation remains separate.
- **P4-11, P4-16, P4-21, P4-22, P4-23 and P4-24** are Partially verified. API/service tests pass on current main, but the Web CI workflow does not execute the authenticated Phase 4 browser suite.

### Test-traceability audit (supporting evidence, not a status source)

The current `trackers/test-traceability.csv` contains 590 scenario rows. Reconciliation against current main trees found:
- 156 scenario rows point to test file paths present on current main.
- 22 rows are marked `REMAP_REQUIRED`.
- 412 rows have `NO_TEST_MAPPING`.
- 413 rows carry `NOT_RUN` in the execution-status field; the other execution labels refer to older run IDs and are not accepted as current-main CI evidence without rechecking.
- Four current feature IDs are absent from the scenario inventory: P3-11, P3-12, P3-13 and P3-14.
- Two IDs appear in the scenario inventory but not in the canonical 173-feature register: P5-23 and P5-24.

This means the 590-scenario file is not yet a complete, reliable 173-feature coverage map. It has not been used to infer that an unmapped feature is unimplemented; it is treated as a test-mapping debt register. The next QA task is to remap the 412 unmapped and 22 stale-path scenarios, add the four missing feature IDs, and resolve the two extra IDs.

## 7. Known system-level acceptance gates

These cross-cutting dependencies must remain visible even when individual code rows are marked Implemented:

1. **Production API and release configuration:** approved API endpoint, production health and signed client smoke tests remain a release gate. No Vercel preview or production deployment is authorized by this tracker.
2. **Live transcription:** authenticated consent-cleared audio plus a live GPU worker run is required for full live-chunk end-to-end acceptance.
3. **Local Agent runtime:** API broker configuration and deployment, worker token, enabled feature flags, reachable host and fresh heartbeat are required before live worker acceptance.
4. **GPU performance:** large-model inference, VRAM headroom, concurrency and contention need target-workstation measurements.
5. **Multilingual ASR and diarisation:** reviewed real-audio benchmarks and speaker-attribution accuracy remain distinct from unit tests.
6. **Retention:** retention cleanup must remain disabled until terminal-chunk and final-transcript-marker acceptance is complete; do not promise a fixed retention period unless enforced.
7. **Security:** local two-owner RLS/Storage tests are evidence, but provider-level encryption/key-management evidence and the outstanding Auth hardening owner decision remain separate.
8. **Cross-client acceptance:** CI/build evidence does not replace authenticated multi-user browser acceptance or signed physical-device acceptance.

## 8. Maintenance rules

- This file is the **single operational source of truth** for product, platform, capability and feature status.
- The former `partial-feature-acceptance-matrix.md` is superseded and is not a live status source. Acceptance criteria, evidence, blockers and next actions must be maintained in the relevant feature row in this register.
- Never publish a separate feature total, implementation percentage or phase summary unless it is derived from these 173 rows at the time of reporting.
- Update the capability mapping and feature row in the same change whenever scope, ownership, dependencies, code status or acceptance evidence changes.
- Keep **Code status**, **Verified?**, and **Depends on** as independent fields.
- Do not mark a platform Yes merely because an API exists; record an explicit client repository mapping or a verified client integration.
- Do not mark a feature Verified solely because it is merged or CI passed. Use the acceptance definition above.
- The 590-scenario automation register, parity rationale and dated reports are supporting evidence only; they do not override this register.
- Any feature that does not fit a capability must be assigned to an existing capability or trigger an explicit capability taxonomy change. Do not leave orphan feature IDs.
- Refresh the repository HEAD baseline when the six repository heads are audited again.

## 9. Source and mapping caveats

- The 173 feature IDs and descriptions remain the canonical scope. Their Code status and Verified? values were re-evaluated against the current-main source trees and the current CI evidence listed in section 3; old PR merge labels and old test-run IDs were not treated as current acceptance proof.
- Capability groupings are a product taxonomy layer added for this top-down view. They are mappings of the existing features, not a claim that a new feature was implemented.
- Platform Yes/No is based on explicit client repository ownership/dependency in the inventory. No is a mapping gap unless the feature evidence explicitly establishes non-support.
- Verification is based on current-main, feature-specific evidence. Repository-wide build/test success is supporting evidence only; missing client/device, authenticated UI, real-model, production or human-reviewed acceptance keeps the feature Partially verified or Not verified.
