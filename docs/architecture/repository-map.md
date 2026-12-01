# Repository map

Snapshot date: 2026-12-01. Branch heads were read from GitHub during the initial central-repository import. Recheck before basing implementation or test claims on them.

## Current repositories and working branches

| Platform | Current repository | Snapshot working branch | Head SHA | Role |
|---|---|---|---|---|
| Android | [voice-transcriber-android](https://github.com/SaurabhT2/voice-transcriber-android) | `feature/phase1-6-consolidated` | `cf75e05d89abb263307e02b17dc706f78c473755` | Native Android capture, transcription, meeting workspace and Phase 6 location UX |
| iOS | [meeting-workspace-ios](https://github.com/SaurabhT2/meeting-workspace-ios) | `feature/phase6-location-intelligence` | `2554a0d9f3dd37d607337363e2c3eaed54f4ab9d` | Native iOS meeting workspace |
| Web | [whisper-platform-web](https://github.com/SaurabhT2/whisper-platform-web) | `feature/phase6-consolidated` | `ba2ec351d569683db5c05f6b5a2b3d85cae2fa2b` | Browser meeting workspace |
| API | [whisper-platform-api](https://github.com/SaurabhT2/whisper-platform-api) | `feature/phase4-6-consolidated` | `e7be65a441b7c83a6bf9ca8f46285f8d2a65c65f` | Shared API, persistence, workers, memory, workflow and location services |

The API feature inventory is sourced from `feature/phase0-foundation-closure` at commit `6084ca3fd645f8e9f69054bbef75b270cf3dd8bf`. The 590-scenario register is sourced from Android branch `test/android-phase-wise-feature-coverage` at commit `7d0014a1181777be4cf9da93e1bdea6cd87551eb`. Those source branches are retained and were not modified by this import.

## Central repository

- [SaurabhT2/meeting-intelligence](https://github.com/SaurabhT2/meeting-intelligence)
- Public visibility, confirmed 1 December 2026.
- Default branch: `main`.
- Purpose: project-wide roadmap, feature/test trackers, architecture, decisions, CI evidence and release history.

## Approved future repository names

The project owner approved these names, but **no repository rename has been performed**:

| Platform | Approved future name |
|---|---|
| Android | `meeting-intelligence-android` |
| iOS | `meeting-intelligence-ios` |
| Web | `meeting-intelligence-web` |
| API | `meeting-intelligence-api` |

Do not update links or automation to the future names until the GitHub repository renames have actually been completed and verified.

## Branch policy

- Keep source and main branches unchanged unless explicitly approved.
- Do not merge consolidated feature branches into main without explicit approval.
- Treat the branch heads above as a dated snapshot, not a release designation.
- Keep the master feature inventory in this central repository; code repositories may retain platform-specific technical documentation and link back here.
