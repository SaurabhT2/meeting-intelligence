# Wave 1 execution status

**Updated:** 2 December 2026  
**Scope:** The 15 features in the approved Wave 1 execution order from the original 69 Partial-feature backlog.  
**Progress:** 4 of 15 Wave 1 features are now Implemented. The other 11 retain explicit acceptance, approval, runtime or implementation gates.  
**Canonical inventory:** 173 features — 107 Implemented, 50 Partial, 13 Pending, 2 Deferred, 1 Not implemented (verified against all 173 rows in `master-feature-inventory.csv` on 2 December 2026).

## Execution summary

- **P0-13 — Data-flow documentation: closed.** Reconciled Android local/Shared GPU, Web/iOS signed uploads, private Storage, local worker queues, notes/assistant inference boundaries and P0-19 retention marker gate with current code.
- **P0-17 — Documentation matches code: closed.** Corrected Android README/Gradle API URL wording, Web .env.example preview API URL, and stale API contract retention/M2 branch statements. Reconciled iOS README/xcconfig and native-build evidence.
- **P1-32 — Speakers unavailable notice: closed.** Implemented on Android, Web and iOS. Android unit test, Web Playwright and iOS Xcode build CI passed.
- **P0-09 — Structured error reporting: closed.** Android, Web and iOS now parse/preserve stable error code, safe message, retryability, request ID and HTTP status. Android unit tests, Web CI and iOS build passed.
- **Additional P0-14 work outside the 15-item Wave 1 list:** Android/Web/iOS upload confirmation and notes-endpoint disclosure changes are merged. Full privacy/retention acceptance remains open.
- **P0-07 — Local worker artifact:** main CI now packages the Git-free Windows GPU worker. Artifact meeting-workspace-local-agent (ID 15516047033) is available from API run 46701943567 for seven days. Runtime heartbeat acceptance still requires the owner-controlled workstation.
- No Vercel deployment or preview deployment was triggered.
- **2 December CI reconciliation:** API P0-15 PR check run 46720085210 is fully green across quality/tests, Phase 0 security, Phase 6 local Supabase and Web browser acceptance; iOS P0-15 build run 46706163049 is green. This advances CI evidence only: PR merge state and authenticated runtime/fail-closed acceptance have not been independently verified.
- **P0-03 expiry soak:** run 46716580246 is complete, but its dedicated two-hour signed-upload expiry job 142890178619 failed at the actual expiry-soak step. Other jobs in that run passed. P0-03 remains open; diagnose the failed step and rerun the isolated local Supabase soak. Do not use hosted Supabase.
- The delivery-stage audit retains the original cohort of 65 features that entered the Partial backlog: 15 have since advanced to Implemented and 50 remain Partial in the canonical inventory. All 65 rows retain the **Dependency / blocked on** and delivery-stage evidence columns.

## Feature-level status

| Order | Feature ID | Feature | Current status | Dependency / blocked on | Remaining gate / next action |
|---:|---|---|---|---|
| 1 | P0-03 | Migrations, RLS and storage policies | **Blocked — expiry soak failed** | Diagnose failure in dedicated job 142890178619 from run 46716580246; prove expired-token HTTP rejection and synthetic-object cleanup in isolated local Supabase. Hosted Supabase is explicitly not permitted. | Run 46716580246 completed; quality/tests, Phase 0 security and P6 jobs passed, but the dedicated two-hour signed-upload expiry job failed at `Run actual signed-upload expiry soak`. Inspect its logs, fix the test or implementation as evidence dictates, then rerun the local-only soak. Do not merge until it passes. |
| 2 | P5-20 | Webhooks and external API | DNS-pinned implementation merged; public receiver acceptance pending | A controlled public HTTPS receiver endpoint and approved synthetic test event are required for production DNS/TLS/signature/idempotency/retry acceptance. | API PR #8 merged as b78060c3345633baeb292930b7a412cb802044aa. CI 46718328917 passed all four jobs, including Ruff, 500 tests, local Supabase security/P6 and browser acceptance. Public receiver acceptance remains open; no external data was sent. |
| 3 | P0-17 | Documentation matches code | Closed | No implementation dependency; routine release review only. | Cross-repository API contract, environment, migration, README and native-build consistency audit completed. Runtime endpoint health/release approval remains separately tracked under P0-06. |
| 4 | P0-13 | Document processing data flows | Closed | No implementation dependency; routine release review only. | Client-specific data flows, worker/inference boundaries, Storage and retention gates are documented and reconciled with current main code. |
| 5 | P0-21 | Parity scorecard baseline | Proposal drafted; owner approval required | Product owner approval or amendment of six dimensions/weights, 0–4 evidence scale, Green/Amber/Red thresholds and P0 override rules. | Proposal is in trackers/parity-scorecard-proposal.md. No baseline is scored until the rubric is approved; then produce the feature × client evidence matrix. |
| 6 | P1-32 | Speakers unavailable message | Closed | No implementation dependency; physical-device/browser visual review is a separate release check. | Implemented on Android, Web and iOS. Physical-device/browser visual acceptance remains a release check, not an implementation blocker. |
| 7 | P0-11 | iOS and Web integration verification | Build gates verified; acceptance pending | Authenticated API test credentials, browser acceptance access and physical iOS/Web integration test devices. | Web CI and iOS main Xcode build passed. Complete authenticated API integration, browser acceptance with credentials and physical-device checks. |
| 8 | P0-22 | Port hardening fixes to iOS | Build gate verified; acceptance pending | Owner-controlled physical iPhone/iOS device and a test window for recording, recovery and security parity. | iOS main Xcode build passed. Physical-device recording/recovery/security and parity validation remain. |
| 9 | P0-01 | Android live transcription V1 | Device acceptance pending | At least two owner-controlled Android device classes with supported OS versions and consent-cleared test audio. | Test supported Android versions and at least two device classes through live chunks and final transcript. |
| 10 | P0-12 | Crash reporting and recording recovery | Device acceptance pending | Owner-controlled Android device to force-stop/kill recording and verify recovery markers and file integrity. | Force-stop/process-kill during recording; verify recovery marker, orphan handling and media-file integrity on physical devices. |
| 11 | P0-04 | Offline recording and upload recovery | Hosted build passed; emulator queued; device acceptance pending | Bring the Samvad self-hosted emulator runner online, then run the physical-device interruption/recovery matrix. | Wave 1 self-hosted emulator run 46699497918 passed its hosted build job; emulator job is queued on the owner-controlled runner. Then validate process death, network interruption, imported content URI persistence, retry exhaustion and cancellation. Physical-device acceptance remains separate. |
| 12 | P1-03 | Offline recording and reliable upload/sync | Hosted build passed; emulator queued; device acceptance pending | Bring the Samvad self-hosted emulator runner online, then validate airplane-mode/reconnect/retry on a physical Android device. | Wave 1 self-hosted emulator run 46699497918 passed its hosted build job; emulator job is queued on the owner-controlled runner. Validate airplane-mode recording, reconnect, retry/backoff, duplicate prevention and one-server-meeting-per-client-event. |
| 13 | P0-07 | PC/GPU agent online-offline status | Worker artifact ready; runtime acceptance pending | Owner-controlled Windows/WSL2 workstation to run the worker artifact and generate a live service-role heartbeat. | Download the meeting-workspace-local-agent artifact from API run 46701943567, run Start-MeetingWorkspace.ps1 on the owner-controlled Windows/WSL2 workstation, then verify service-role heartbeat writes, freshness/stale transitions and Android/Web/iOS status banners. |
| 14 | P0-09 | Structured error reporting | Closed | No implementation dependency; routine release review only. | Structured error parsing is implemented on Android, Web and iOS. Failure-path recovery and support-workflow acceptance remain separate operational checks. |
| 15 | P0-15 | Feature flags and release configuration | Client implementation present; API and iOS CI now green; merge/runtime acceptance not yet verified | Confirm API PR #9 and iOS PR #5 merge state; then execute authenticated runtime checks for all five flags, failed-fetch defaults and direct API bypass behavior. | API run 46720085210: all four jobs passed (quality/tests, Phase 0 security, P6 local Supabase and Web browser acceptance). iOS run 46706163049: simulator build passed. CI is green, but do not promote to Implemented until PR merge and cross-client runtime/fail-closed acceptance are verified. |

## Relevant pull requests

- Web #7 — P0-15 typed feature flags and fail-closed UI gates — merged; CI run 46706426749 passed all checks.
- Android #5 — P0-15 typed feature flags and backend enforcement — merged; CI run 46707476049 build passed; emulator acceptance skipped.
- iOS #5 — P0-15 typed feature flags and fail-closed gates — open; run 46706163049's first build was cancelled; job 142889151492 rerun is queued.

- Web #3 — speaker-unavailable notice — merged
- Web #4 — structured API errors — merged
- Android #3 — structured API errors — merged
- Android #4 — notes-endpoint disclosure — merged
- Web #5 — upload-transfer consent — merged
- Web #6 — notes-endpoint disclosure — merged
- iOS #4 — structured errors, upload consent, notes disclosure and speaker notice — merged
- iOS PRs #2 and #3 were closed as superseded by combined PR #4.

## CI and acceptance evidence

- API main CI 46701943567: all four jobs passed after retry — quality/tests, Phase 0 security, P6 local Supabase acceptance and Web browser acceptance. The first P6 attempt hit a transient port-54322 conflict; its rerun passed. Git-free worker artifact ID 15516047033 is available for seven days.
- Web PR #6 CI 46700332737: lint, typecheck, build and Playwright passed.
- Web main CI 46701586428: lint, typecheck, build and Playwright passed after the stable API URL correction.
- Android PR #3 CI 46698469646: unit tests, lint and APK build passed.
- Android PR #4 CI 46700266765: unit tests, lint and APK build passed.
- Android main CI 46701034249: unit tests, lint, APK assembly and 16 KB alignment passed; emulator acceptance was skipped on main.
- Android Wave 1 emulator run 46699497918: hosted build passed; emulator job remains queued on the owner-controlled Samvad runner.
- iOS combined PR #4 CI 46700747226: Xcode build passed; PR #4 merged.
- iOS main build 46691570760: Xcode build passed. Physical-device acceptance remains open.

## Deployment and safety

- No Vercel deployment or preview deployment was triggered.
- No hosted application release is claimed.
- P0-03 expiry soak is local-only by design; do not redirect it to hosted Supabase.
- No external webhook receiver or email/task/CRM destination was sent data during this work.
