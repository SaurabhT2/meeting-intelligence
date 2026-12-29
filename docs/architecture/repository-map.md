# Repository map

**Verified:** 29 December 2026. Repository names, default branches and current branch heads were read directly from GitHub.

## Active implementation repositories

| Platform / role | Repository | Active branch | Main HEAD | Status |
|---|---|---|---|---|
| Android client | [meeting-intelligence-android](https://github.com/SaurabhT2/meeting-intelligence-android) | `main` | `344471e4aa33773a715c6b63191d568bf59e7fed` | Active implementation repository |
| iOS client | [meeting-intelligence-ios](https://github.com/SaurabhT2/meeting-intelligence-ios) | `main` | `3a75b1cfe9c1aee3d371d3d90afc1c6d66e1813c` | Active implementation repository |
| Web client | [meeting-intelligence-web](https://github.com/SaurabhT2/meeting-intelligence-web) | `main` | `6e297b3aea06bf063b6e89c47804fa78ccb7c1ad` | Active implementation repository |
| Backend API | [meeting-intelligence-api](https://github.com/SaurabhT2/meeting-intelligence-api) | `main` | `c2b87faa31722137ceb04ec7b9826e4b256a5109` | Active implementation repository; authenticated Local Agent broker and API-owned orchestration |
| Windows local inference runtime | [meeting-intelligence-local-agent](https://github.com/SaurabhT2/meeting-intelligence-local-agent) | `main` | `32d0a79598466a1d3624f28811a4ece9ea60a4ba` | Active implementation repository; API-brokered Whisper/GPU and optional diarization; no Supabase credentials |

## Central documentation repository

- [SaurabhT2/meeting-intelligence](https://github.com/SaurabhT2/meeting-intelligence)
- Default branch: `main`.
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
