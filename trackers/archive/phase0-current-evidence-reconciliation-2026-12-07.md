# P0-21 — Phase 0 current-main evidence reconciliation

**Audit date:** 7 December 2026  
**Audit branch:** `feature/p0-21-current-parity-evidence-refresh`  
**Purpose:** reconcile the Phase 0 inventory against the exact current-main CI runs recorded in the 7 December source checkpoint. This is an evidence checkpoint, not a new parity score.

## 1. Current-main CI evidence inspected

| Layer | Current-main run | Result | What the run actually establishes |
|---|---:|---|---|
| Android | 47831224120 | Success | Unit tests, lint, debug APK, 16 KB alignment; emulator instrumentation job also passed |
| iOS | 47831252969 | Success | Swift syntax, Info.plist, security invariants, Phase 6 contracts, simulator build |
| Web | 47831211694 | Success | ESLint, TypeScript, production build; two Phase 6 Playwright browser tests passed against isolated local Supabase |
| API | 47832601774 | Success | Ruff, pytest, browser acceptance, local Supabase Phase 0 security acceptance and Phase 6 acceptance |
| Local Agent | 47796251272 | Success | Unit tests, Ruff and Windows launcher parse |

Repository-level CI is not a substitute for feature-level evidence. No score is upgraded merely because a repository run is green.

## 2. Android run — exact emulator scope

The Android emulator job in run 47831224120 completed successfully. Its instrumentation report states **9 tests passed**:

- Auth callback: missing authorization code, callback replay after sign-out, missing device verifier and provider error.
- Phase 0–4 entry: private workspace authentication gate and email-shaped sign-in input.
- Phase 1–3 auth hardening: private sign-in gate, valid email enabling sign-in, invalid email keeping sign-in disabled.

This is real emulator instrumentation evidence, but it is not live microphone capture, chunk upload, offline sync, crash recovery, or a supported-Android-version matrix. Do not use this run to close P0-01, P0-02, P0-04 or P0-12. It does provide current-main authentication/entry evidence for the scenarios actually listed above.

## 3. API run — exact Phase 0 security scope

The Phase 0 security job in API run 47832601774 completed successfully. Its log confirms successful execution of:

- Migration version uniqueness validation.
- Private `meeting-audio` bucket configuration check.
- `tests/acceptance/phase0_live_transcription_security.sql`.
- P2 terminal job notification acceptance.
- Phase 1 owner-isolation acceptance.
- Signed-upload token contract checks, including private bucket, documented 7,200-second token expiry, wrong-object-path rejection and acceptance for the intended object.
- Phase 5 workflow control-plane acceptance.

The separate P0-03 two-hour expiry soak job was **skipped in this run**. The inventory records a distinct earlier run, 46842448160, as having passed the two-hour soak. Keep that evidence attributed to its own run; do not describe it as having run in 47832601774.

This API acceptance is local-Supabase CI evidence. It does not establish production encryption/backup configuration or live production behavior.

## 4. Web and iOS scope boundaries

- Web run 47831211694 passed two Playwright tests specifically named for Phase 6 location intelligence. These tests are not evidence for P0-11 authenticated two-user integration or P0-14 privacy-copy acceptance.
- iOS run 47831252969 passed its configured static/contract checks and simulator build. It does not establish physical-iPhone upload, session recovery or device-lock/reboot acceptance.
- No production deployment or preview deployment was performed as part of this audit.

## 5. Phase 0 reconciliation decisions

| Feature | Current evidence decision | Remaining evidence / boundary |
|---|---|---|
| P0-01 Android live transcription V1 | Keep open | Emulator run above did not exercise microphone capture or live transcription; still need capture/chunk E2E and supported-device/OS acceptance |
| P0-02 Live-chunk backend E2E | Keep open | Needs consent-cleared audio, authenticated test identity, GPU worker, session closure and successful non-empty terminal chunks |
| P0-03 Migrations, RLS and storage policies | Preserve completed CI acceptance evidence | Map the API/local-Supabase acceptance to its precise feature/dimension rows; retain the separate historical two-hour soak reference |
| P0-04 Offline recording and upload recovery | Keep open | Current Android unit CI is useful, but emulator job was auth/entry only; process-death, transport changes and full offline recovery remain unproven |
| P0-05 GPU worker processing and recovery | Keep open | Target-workstation large-v3 inference, VRAM headroom and interactive concurrency are not established by CI |
| P0-06 Production API configuration | Keep release gate open | No production deployment/health check or signed release-client smoke test is authorized/evidenced |
| P0-07 PC/GPU agent online-offline status | Keep runtime gate open | Requires owner-controlled worker and fresh live heartbeat against an approved reachable non-production API |
| P0-08 Processing progress and job visibility | Keep runtime gate open | Live worker heartbeat refresh/polling remains distinct from contract/build evidence |
| P0-09 Structured error reporting | Retain existing feature-specific API/client test evidence | Do not infer cross-client runtime recovery from repository-level CI alone |
| P0-10 Android CI, lint, unit tests, APK and alignment | Current-main CI gates passed | Correct the historical applicability defect in a new current matrix: Android is applicable; do not rewrite the archived historical CSV |
| P0-11 iOS and Web integration verification | Keep open | Authenticated two-user API/browser acceptance and physical iPhone acceptance are not evidenced by these runs |
| P0-12 Crash reporting and recording recovery | Keep open | Force-stop/process-crash and interrupted recording recovery are not covered by the nine emulator auth/entry tests |
| P0-13 Document processing data flows | Retain documented/source-audit evidence | No new runtime claim from these CI runs |
| P0-14 Privacy copy matches processing | Retain implementation status; evidence mapping still required | The Web Playwright run was Phase 6-specific; map consent/privacy assertions to exact client source and test cases |
| P0-15 Feature flags and release configuration | Retain merged implementation evidence | Keep authenticated cross-client flag-flip smoke separate from source/contract CI |
| P0-16 Record Phase 0 decisions | Retain approved decision-register evidence | No new runtime test required by this checkpoint |
| P0-17 Documentation matches code | Retain source/documentation audit evidence | No new runtime claim from the current CI run names alone |
| P0-18 Scheduler v2 and VRAM measurement | Keep open | Target GPU measurement and contention benchmark remain hardware gates |
| P0-19 Server-side live-chunk retention | Keep open | Cleanup remains disabled pending authenticated integrated acceptance and the full 24-hour retention/terminal-chunk gate |
| P0-20 Golden-meeting evaluation set | Keep open | Synthetic text fixtures do not replace consent-cleared/synthetic audio plus approved language and human-review annotations |
| P0-21 Parity scorecard baseline | Calculator and structural validation implemented; current recalculation incomplete | Reconcile all feature/client/dimension evidence before publishing a current score |
| P0-22 Port hardening fixes to iOS | Keep physical-device verification open | Simulator/static checks do not prove physical iPhone recovery, lock/reboot or cross-platform parity |

## 6. Historical matrix defects to preserve as explicit remediation

The archived baseline remains immutable. The prior matrix-integrity audit identified five applicability defects:
- P0-01 Android must be applicable; P0-01 iOS must be N/A.
- P0-10 Android must be applicable; P0-10 iOS must be N/A.
- P0-11 Web must be applicable.

These must be corrected only in a distinct current evidence matrix, with the correct feature scope and evidence rationale. Do not silently edit the archived 2 December baseline.

## 7. Current conclusion and next work

- Phase 0 CI evidence has been reconciled against exact current-main run/job scope for Android, iOS, Web and API.
- The Android emulator result is narrower than the old inventory wording could imply: nine auth/entry tests passed, not full recording/device acceptance.
- The API Phase 0 local-Supabase security acceptance passed; the two-hour expiry soak was skipped in that particular run and remains separately evidenced by the earlier run cited above.
- No Phase 0 feature percentage, feature implementation percentage, or current parity percentage is changed by this checkpoint.
- Next: build a separate current evidence matrix for Phase 0, correcting the five applicability defects and linking each non-N/A dimension to a named current-main test and successful workflow/job. Then proceed through the next phase without changing the archived baseline.

No merge, production deployment, production database mutation or paid service is part of this checkpoint.
