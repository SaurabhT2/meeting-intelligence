## Local Agent 2.0 API-broker cutover evidence — 5 December 2026

| Repository | Main commit | Workflow run | Verified status |
|---|---|---|---|
| `meeting-intelligence-api` | `2c0f1a360edc7c8571ac7f2918eb790bd7872f44` | [47499504389](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/47499504389) | Passed: 590 quality tests; Ruff lint/format; browser functional acceptance; P6 Supabase location acceptance; Phase 0 live-transcription/security acceptance; P1-28 two-owner isolation; signed-upload contract; Phase 5 workflow control-plane acceptance. P0-03 two-hour soak skipped by workflow condition |
| `meeting-intelligence-local-agent` | `e3a91a5fb5ba5588c981801231539119dec54867` | [47499091773](https://github.com/SaurabhT2/meeting-intelligence-local-agent/actions/runs/47499091773) | Passed; 88 tests; lint/format passed. Tests use mocked HTTP and do not require a GPU or Supabase credentials. |

**Cutover note:** source changes are on `main`; the API broker has not been deployed. Production activation still requires the dedicated `LOCAL_AGENT_TOKEN`, API feature flags and deployment of the existing API project, followed by migration of the Windows `worker.env` using the v2.0 launcher. No Vercel deployment was triggered.

---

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
