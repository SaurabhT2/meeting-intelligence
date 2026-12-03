# Repository map

**Verified:** 3 December 2026. Repository names, default branches and commit heads were read directly from GitHub.

## Active code repositories

| Platform | Repository | Active branch | Main HEAD | Latest main CI | Result / remaining validation |
|---|---|---|---|---|---|
| Android | [meeting-intelligence-android](https://github.com/SaurabhT2/meeting-intelligence-android) | `main` | `9fefcc269caf4f68b1c118cf275eac84a8cc2c48` | [46868137068](https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/46868137068) | Hosted build passed; self-hosted emulator acceptance is queued. Physical-device and supported-OS matrix remain. |
| iOS | [meeting-intelligence-ios](https://github.com/SaurabhT2/meeting-intelligence-ios) | `main` | `c449ce9277968961af2d05cf8a1ac6c228901d9d` | [46891269015](https://github.com/SaurabhT2/meeting-intelligence-ios/actions/runs/46891269015) | Xcode build passed. Physical-device acceptance remains. |
| Web | [meeting-intelligence-web](https://github.com/SaurabhT2/meeting-intelligence-web) | `main` | `76f0d7846f6174d7b0de14d2febaff28b986a8b3` | [46865456461](https://github.com/SaurabhT2/meeting-intelligence-web/actions/runs/46865456461) | Lint, typecheck, production build and Playwright browser acceptance passed. Authenticated production/runtime acceptance remains separate. |
| API | [meeting-intelligence-api](https://github.com/SaurabhT2/meeting-intelligence-api) | `main` | `c6e1308e0b5859404940c7b58c80b8b0db70e0ba` | [46865840329](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/46865840329) | Quality/tests, local Supabase Phase 0 security, P6 location and Web browser acceptance passed. The optional two-hour expiry soak is skipped on this main push; prior dedicated local soak evidence is recorded in the feature inventory. |

## Central documentation repository

- [SaurabhT2/meeting-intelligence](https://github.com/SaurabhT2/meeting-intelligence)
- Default branch: `main`.
- Role: cross-platform roadmap, canonical feature/test trackers, architecture, decisions, CI evidence and release governance.
- This repository also currently has only `main`.

## Branch policy

- The five repositories (four code repositories plus this central documentation repository) are consolidated to **one branch each: `main`**.
- Do not recreate long-lived feature branches. Use reviewed, short-lived pull requests only when a task requires isolated review; delete them after merge.
- Keep platform implementation details in the owning code repository. Keep cross-platform roadmap, feature status, test traceability and governance in this central repository.
- Feature implementation status is not release status. Physical-device, authenticated runtime, production deployment, real-data quality and user acceptance gates remain separately tracked.
- No Vercel preview or production deployment is implied by this repository map.
