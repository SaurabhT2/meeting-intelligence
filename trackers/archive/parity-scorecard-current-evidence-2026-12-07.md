# P0-21 current source and CI evidence checkpoint

**Snapshot date:** 2026-12-07  
**Purpose:** record current source heads and completed CI evidence for the five implementation repositories. This checkpoint supersedes the historical source SHAs listed in the 2026-12-02 scorecard report, but does not claim that the 519 feature/client rows have been individually re-scored.

| Layer | Repository | Current main SHA | CI run | Result | Completed evidence gates |
|---|---|---|---:|---|---|
| Android | meeting-intelligence-android | 7dc483f851f1c194a06ab90657286fefdbaeb49e | 47831224120 | Success | Unit tests, lint, debug APK, 16 KB alignment; emulator instrumentation acceptance |
| iOS | meeting-intelligence-ios | 4b731e23f96a57d329f0dfec061a73362d46c74c | 47831252969 | Success | Swift syntax, Info.plist, security invariants, Phase 6 contracts, simulator build |
| Web | meeting-intelligence-web | 64ee6ff8b04a46a450635a12a659660b76260547 | 47831211694 | Success | ESLint, TypeScript, production build; isolated Supabase + Playwright browser functional acceptance |
| API | meeting-intelligence-api | ef8a74613bfc0e81cfcf002acda5d07275dd107a | 47832601774 | Success | Ruff, pytest, Web browser acceptance, local Supabase Phase 0 security acceptance (including P1-28 isolation), Phase 5 workflow acceptance, Phase 6 location/venue acceptance |
| Local Agent | meeting-intelligence-local-agent | b33ca74339ca3ccfb8ebe5d42a65d0ae038ea9f6 | 47796251272 | Success | Unit tests, Ruff, Windows launcher parse |

## Interpretation

- All five current-main CI runs completed successfully.
- CI success is repository-level evidence, not proof that every feature/client/dimension passed. Scores must not be bulk-upgraded from a green build.
- Android has an emulator instrumentation job; Web has isolated browser functional acceptance. iOS currently reports simulator build and static/contract checks, not an authenticated end-to-end device workflow.
- API's current CI includes the local Supabase P1-28 two-owner isolation acceptance and Phase 5 workflow acceptance; this is CI-local evidence, not production encryption/backup evidence.
- The old 2026-12-02 weighted percentages remain historical only. Do not present them as a 2026-12-07 current parity score.
- Next gate: reconcile each feature/client/dimension score to current source paths and named test/CI evidence, then run the recalculation utility. Until that audit is complete, current numeric parity is **not yet calculated**.

## Source run references

- Android: https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/47831224120
- iOS: https://github.com/SaurabhT2/meeting-intelligence-ios/actions/runs/47831252969
- Web: https://github.com/SaurabhT2/meeting-intelligence-web/actions/runs/47831211694
- API: https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/47832601774
- Local Agent: https://github.com/SaurabhT2/meeting-intelligence-local-agent/actions/runs/47796251272
