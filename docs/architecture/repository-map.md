# Repository map

**Verified:** 7 December 2026. Repository names, default branches and current branch heads were read directly from GitHub.

## Active implementation repositories

| Platform / role | Repository | Active branch | Main HEAD | Status |
|---|---|---|---|---|
| Android client | [meeting-intelligence-android](https://github.com/SaurabhT2/meeting-intelligence-android) | `main` | `1dd9e13f913e3ae315016e6a1e0f22077a75ff1e` | Active implementation repository |
| iOS client | [meeting-intelligence-ios](https://github.com/SaurabhT2/meeting-intelligence-ios) | `main` | `0d9025565fe5971fd2fcbfc4489518283b48584d` | Active implementation repository |
| Web client | [meeting-intelligence-web](https://github.com/SaurabhT2/meeting-intelligence-web) | `main` | `5af6c3f8376260f5677680c4fb4959198eea11db` | Active implementation repository |
| Backend API | [meeting-intelligence-api](https://github.com/SaurabhT2/meeting-intelligence-api) | `main` | `14fc28f407bfb568a2779560581f0a32de7a66b7` | Active implementation repository; authenticated Local Agent broker and API-owned orchestration |
| Windows local inference runtime | [meeting-intelligence-local-agent](https://github.com/SaurabhT2/meeting-intelligence-local-agent) | `main` | `d7d5e5216fde1ce4e3ef5f3ff6145f65a45a8428` | Active implementation repository; API-brokered Whisper/GPU and optional diarization; no Supabase credentials |

## Central documentation repository

- [SaurabhT2/meeting-intelligence](https://github.com/SaurabhT2/meeting-intelligence)
- Default branch: `main`.
- Main HEAD at this verification: `f9318208fb1656eceffcf83f424b06afa41b6047`.
- Role: cross-platform roadmap, canonical feature/test trackers, architecture, decisions, CI evidence and release governance.
- This repository is documentation/governance, not a runtime service.

The project therefore has **five implementation repositories and one central documentation repository (six repositories total)**.

## Branch policy and verification boundary

- All six repositories use `main` as the default branch. Short-lived feature branches may exist while reviewed work is in flight; remove them after merge according to repository policy.
- Do not recreate long-lived feature branches. Keep implementation work on `main` as requested; use only reviewed, short-lived pull requests if a task requires isolated review, and remove them after merge.
- Keep platform implementation details in the owning implementation repository. Keep cross-platform roadmap, feature status, dependency mapping, test traceability and governance in the central repository.
- The Local Agent is a runtime execution component, not a sixth client. It receives API-brokered tasks through signed URLs and returns inference results; it does not connect to Supabase directly.
- The GitHub Actions runner installed under the Local Agent host directory is separate test infrastructure registered to the Android repository; it is not the transcription worker.
- Feature implementation status is not release status. The Local Agent supports Faster-Whisper by default and an explicitly selected local whisper.cpp CLI adapter for batch jobs; live transcription currently requires Faster-Whisper. Authenticated production broker cutover, physical-device runtime, real-data quality and user acceptance remain separate gates.
- No Vercel preview or production deployment was created as part of this documentation reconciliation.
