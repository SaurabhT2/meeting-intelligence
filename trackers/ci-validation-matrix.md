# CI validation matrix

Snapshot date: 2026-12-01. Evidence is commit-specific. This is a point-in-time matrix, not a deployment record.

| Platform | Repository | Branch / commit | Workflow run | Snapshot result | Notes |
|---|---|---|---:|---|---|
| Web | [whisper-platform-web](https://github.com/SaurabhT2/whisper-platform-web) | `feature/phase6-consolidated` / `ba2ec351d569683db5c05f6b5a2b3d85cae2fa2b` | [46617599142](https://github.com/SaurabhT2/whisper-platform-web/actions/runs/46617599142) | **Success** | Lint/typecheck, production build and Playwright browser acceptance passed. Build/test only; no Vercel deployment. |
| API | [whisper-platform-api](https://github.com/SaurabhT2/whisper-platform-api) | `feature/phase4-6-consolidated` / `e7be65a441b7c83a6bf9ca8f46285f8d2a65c65f` | [46618507369](https://github.com/SaurabhT2/whisper-platform-api/actions/runs/46618507369) | **Success** | Ruff lint/format, 408 pytest tests, browser functional acceptance and Phase 6 SQL acceptance against local Supabase passed. Not production Supabase. |
| Android | [voice-transcriber-android](https://github.com/SaurabhT2/voice-transcriber-android) | `feature/phase1-6-consolidated` / `cf75e05d89abb263307e02b17dc706f78c473755` | [46618877419](https://github.com/SaurabhT2/voice-transcriber-android/actions/runs/46618877419) | **Queued at snapshot** | Run 475; queued after removal of unreliable native SDK cache restore. Do not claim pass until a completed run is checked. |
| iOS | [meeting-workspace-ios](https://github.com/SaurabhT2/meeting-workspace-ios) | `feature/phase6-location-intelligence` / `2554a0d9f3dd37d607337363e2c3eaed54f4ab9d` | Not captured in this import | **Not verified here** | README describes macOS CI; retrieve the exact run before recording a pass. |

## Deployment boundary

CI success means the configured checks ran and passed on the recorded commit. It does not mean production deployment, database migration approval or release sign-off. This documentation import does not trigger or authorize a deployment. No Vercel deployment was made.
