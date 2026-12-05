# Wave 2 execution status

**Updated:** 3 December 2026  
**Purpose:** Execute a parallel fast-track selected from the then-Partial backlog while Wave 1's hardware, external receiver and approval gates continued independently. This execution stream is now complete; remaining release/runtime gates are tracked separately.  
**Selection rule:** Prefer features with substantial code already present, work that can be completed in owned repositories, shared vertical slices, and automated CI/browser acceptance. Do not wait for third-party OAuth credentials, production deployments, customer data or physical-device availability to make code progress.  
**Canonical inventory snapshot (3 Dec 2026):** 173 features — 112 Implemented, 45 Partial, 13 Pending, 2 Deferred, 1 Not implemented. Counts are derived from `trackers/master-feature-inventory.csv` on `main`.  
**Wave 2 scope:** 15 features selected from the Partial backlog at initiation. All 15 implementation slices are now accepted; the canonical inventory independently records each feature's current implementation status and any remaining release/runtime gates.

## Execution summary

- All 15 Wave 2 fast-track implementation slices are accepted; Wave 1's device, operational and external-receiver gates remain tracked separately.
- No Vercel deployment or preview deployment is part of Wave 2.
- No production application deployment is implied.
- Do not enable external provider integrations or send external messages as part of these work items.
- Keep all tracker updates in this central GitHub repository.

## Wave 2 execution order

| Order | Feature ID | Feature | Current implementation position | Dependency / blocked on | Wave 2 completion target |
|---:|---|---|---|---|---|
| 1 | P2-02 | Topic, participant, customer and project search | API PR #13, Android PR #7, iOS PR #6 and Web PR #21 merged. Search filters use active owner-scoped person/account/project/topic entities linked only through owner-reviewed confirmed/corrected observations; Android loads a bounded batch of confirmed facets. | None for implementation. Users must create entities and confirm/correct the relevant memory observations before those facets appear; hosted migration/release remains separate. | API owner-scope/contract tests, local migration acceptance, Android/Web/iOS parity and authenticated browser acceptance passed. |
| 2 | P2-03 | Date, speaker and meeting filters | Android PR #6, Web PR #17 and iOS PR #6 merged. Android retains timezone-aware local-date/speaker/meeting filters; Web and iOS now expose date/meeting/speaker search parity. | None for implementation. Android emulator acceptance was skipped by CI; physical-device validation can remain a release follow-up. | Android timezone/date-boundary unit tests, Web authenticated Playwright filter acceptance and iOS CI build passed. |
| 3 | P2-06 | Trim recording and audio highlights | Completed across API, Android, Web and iOS. API PR #14 provides owner-scoped WAV/M4A clip metadata, private upload sessions, object-existence completion checks, signed download links and deletion. Android PR #8 provides named highlights, exact-range WAV export, cloud sync and share actions. Web PR #22 provides browser range selection and WAV creation; iOS PR #7 provides M4A export and clip management. | None for implementation. Android emulator acceptance was skipped; physical-device playback/export remains a release follow-up. Hosted Supabase migration and app deployment remain separate. | API owner/RLS and lifecycle tests; Android build/unit; Web lint/typecheck/build/Playwright; iOS Xcode build passed. Original recording remains immutable. |
| 4 | P2-08 | Audio export and shareable clips | Completed across API, Android, Web and iOS. Authenticated users can create WAV/M4A clip objects, verify upload completion, list clips, obtain 15-minute signed download links and delete their clips. All client workflows are merged. | None for implementation. Deployment is not performed; API migration is not applied to the hosted Supabase project. | API full CI including pytest, local migrations, Phase 0 security and P6 acceptance; Android build/unit; Web authenticated Playwright; iOS Xcode build passed. |
| 5 | P2-10 | Rename and correct speaker labels | Completed across API, Android, Web and iOS. API PR #15, Android PR #9, Web PR #23 and iOS PR #8 merged. | No code dependency. Hosted Supabase migration and application release remain separate. | Owner-scoped persistent overrides, consistent display across clients, reset-to-provider-label behavior and green CI across all four repositories. |
| 6 | P2-17 | Bookmarks and timestamped highlights | Completed across API, Android, Web and iOS; API test PR #16, Android PR #10, Web PR #24 and iOS PR #9 merged. | No remaining code dependency. Physical-device audio seek validation requires a separately approved application release. | Owner-scoped create/list/delete, secure source-audio playback and timestamp navigation; API/client CI passed. |
| 7 | P2-18 | Human text notes during recording | Completed across API, Android, Web and iOS; API test PR #16, Android PR #10, Web PR #24 and iOS PR #9 merged. | No remaining code dependency. Real-microphone, pause/resume and physical-device recovery validation require a separately approved application release. | Timestamped live notes persist locally/by transcription job and sync after meeting creation; API/client CI passed. |
| 8 | P2-21 | User-created templates | API PR #10 and Web PR #9 implementations merged; targeted authenticated CRUD acceptance merged in Web PR #20 (40a37db). | Complete — authenticated browser acceptance covers custom-template create, edit/save and delete; built-in templates receive no write request. | Owner-scoped CRUD with validation, Web edit/delete UX and regression tests. |
| 9 | P3-17 | Prompt versioning and output validation | API PR #11 merged and accepted (commit e49e5ad): grounded-QA v2, structured-notes v2, active/supported version metadata and citation/abstention regressions. | Complete — all 507 API tests, Ruff lint/format, Web browser acceptance and local Phase 0/P6 Supabase acceptance passed. | Version lifecycle plus regression coverage; reject invalid evidence outputs. |
| 10 | P4-16 | Pending decision dashboard | Web dashboard merged and accepted (PR #14). | Complete — authenticated dashboard response and rendered metrics verified. | Surface age buckets, stale decisions, open conflicts and throughput from owner-scoped API data. |
| 11 | P4-21 | Strategic priority tracking | Web workspace merged and accepted (PR #12); API lifecycle/owner-scope tests passed. | Complete — authenticated Web browser acceptance passed. | Create/list/transition priorities with history and owner isolation. |
| 12 | P4-22 | Promise-to-delivery tracking | Authenticated Web analytics workspace merged and accepted (PR #16, commit 0ef45e1). | Complete — lint/typecheck/build and authenticated Playwright browser acceptance passed. | Show on-time/late/overdue/dropped and carry-forward metrics with date-boundary tests. |
| 13 | P4-23 | Cross-meeting risk detection | API risk aggregation and owner-scoped review persistence merged (PR #12, b3016e4); Web evidence inbox and saved dismiss/resolve states merged (PR #18, b1cd1c8). | Real-meeting precision/recall evaluation against a reviewed risk label set. | Render owner-scoped risks with evidence and regression tests for aggregation. |
| 14 | P4-11 | Decision contradiction detection | API conflict scan/list/review lifecycle and Web conflict inbox/review controls merged (Web PR #19, d8bb2b8); authenticated browser test passed. | Real-meeting precision/recall evaluation on a reviewed labeled dataset. | Review contradictions with evidence/source navigation and owner isolation. |
| 15 | P4-24 | Commitment escalation suggestions | Web Escalations tab merged and accepted (PR #15, commit d5e2762). | Complete — lint/typecheck/build and authenticated Playwright browser acceptance passed before merge. | Generate/review/accept/dismiss/resolve suggestions in Web; no external message sending. |

## Delivery rules

1. Work on one vertical slice at a time; group related feature IDs into a shared PR only when they share the same implementation and test boundary.
2. Reuse existing API contracts and migrations. Add additive migrations only when necessary; never mutate hosted data for local acceptance.
3. Keep feature implementation status separate from merge, automated test, deployment and acceptance stages.
4. Green CI alone does not close a feature. Require the relevant API/client/browser tests and source evidence.
5. Keep all external providers, OAuth, push credentials and real customer-data integrations out of this Wave 2 scope.
6. No Vercel deploy, preview deploy or production release without separate explicit approval.

## First execution batch

Completed all 15 Wave 2 feature slices. P2-17 and P2-18 have now been merged across API, Android, Web and iOS; deployment and physical-device runtime acceptance remain separate release gates.

## Progress

| Measure | Count |
|---|---:|
| Wave 2 scope | 15 |
| Implemented and accepted in Wave 2 | 15 (P2-02, P2-03, P2-06, P2-08, P2-10, P2-17, P2-18, P2-21, P3-17, P4-11, P4-16, P4-21, P4-22, P4-23, P4-24) |
| In progress | 0 |
| Not started | 0 |

### Completed feature — P2-02 / P2-03

- API PR: https://github.com/SaurabhT2/meeting-intelligence-api/pull/13 — merged to `main` (commit `3ce5fb4`).
- Android PR #6 (original date/speaker filters) and PR #7 (entity facets) merged; PR #7 merge commit `61df5f9`.
- Web PR #17 (date/speaker/meeting filters) and PR #21 (entity filters) merged; PR #21 merge commit `4056853`.
- iOS PR #6 merged (commit `c168315`), adding date, meeting, speaker, participant, customer, project and topic search filters.
- P2-02 is backed by owner-confirmed memory entities: person = participant, account = customer, project = project, topic = topic. Only observations in `confirmed` or `corrected` review state are searchable; suggested/rejected extractions are excluded. The existing `/memory` workspace provides entity creation and observation review.
- P2-03 has cross-client date/meeting/speaker parity. Android's timezone-aware date-boundary unit tests remain the local-date correctness gate; Web authenticated Playwright verifies the request contract and reversed-range guard.
- API CI run 46807444632 passed Ruff lint/format, pytest, migration-version validation, local Supabase migration application, Phase 0 security, P6 and browser functional acceptance. Android CI run 46807171105 passed build/unit tests (emulator job skipped); iOS CI run 46807214211 passed; Web CI run 46807272249 passed lint, typecheck, production build and authenticated Playwright.
- Accepted for implementation and automated acceptance. No Vercel deployment or preview was triggered; the additive Supabase migration is committed and locally validated but has not been applied to the hosted project.

### Completed feature — P2-21

- API PR: https://github.com/SaurabhT2/meeting-intelligence-api/pull/10 — merged (`4020594`).
- Web implementation PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/9 — merged (`5b1efcf`).
- Targeted acceptance PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/20 — merged (`40a37db`).
- Added accessible custom-template delete confirmation and authenticated Playwright coverage for owner-created template create, edit/save and delete. Built-in templates remain read-only and receive no write requests.
- API CI passed; Web CI run 46805994078 passed ESLint, TypeScript, production build and authenticated Playwright CRUD acceptance.
- Accepted; no Vercel deployment or preview triggered.

### Completed implementation slice — P4-16

- Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/14 — merged to `main` (merge commit `d9ed6ca`).
- Uses existing authenticated API endpoint `/api/v1/memory/decision-dashboard?stale_after_days=14`.
- Added pending/stale/open-conflict/oldest-age metrics, an age-prioritised decision list, attention indicators and a link to the full decision ledger.
- Lint, typecheck, production build and authenticated Playwright acceptance all passed.
- No deployment triggered.


### Completed implementation slice — P4-22

- Web PR #11 was closed because P4-21 changed the shared E2E file after the original branch was cut. The delivery dashboard changes were preserved and then rebuilt on current `main` after P4-24 merged.
- Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/16 — merged to `main` (commit `0ef45e1`).
- Uses the existing owner-scoped promise-to-delivery analytics API.
- Adds reporting windows (30/90/180/365 days), on-time and delivery rates, outcome counts, overdue work, per-owner results and repeated carry-forward lineage.
- Adds workspace navigation and authenticated Playwright coverage for the report and key sections.
- Clean-rebase CI run 46790252290 passed ESLint, TypeScript, production build and authenticated Playwright browser acceptance.
- Accepted. No Vercel deployment or preview triggered.

### Completed implementation slice — P4-21

- Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/12 — merged to `main` (merge commit `97f3f9b`)
- Adds priority creation with optional entity linking, lifecycle transitions using the backend's valid transition matrix, optional transition notes and append-only status history.
- Adds authenticated Playwright coverage.
- API lifecycle/owner-scope regression tests passed; Web lint/typecheck/production build and authenticated Playwright browser acceptance passed. Feature accepted.
- No deployment triggered.


### Completed implementation slice — P4-23

- API PR: https://github.com/SaurabhT2/meeting-intelligence-api/pull/12 — merged to `main` (commit `b3016e4`).
- Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/18 — merged to `main` (commit `b1cd1c8`).
- API adds separate owner-scoped `memory_risk_reviews` persistence and authenticated GET/POST endpoints. Dismissal/resolution is stored separately from commitments, decisions, priorities and observations.
- Web adds the cross-meeting risk inbox, severity filter, source/evidence inspection and persisted dismiss/resolve controls.
- API CI run 46803931221 passed Ruff, pytest, authenticated Web browser acceptance, local Phase 0 security and local P6 migration/acceptance; Web authenticated Playwright passed.
- Accepted for implementation and UI workflow; real-meeting precision/recall evaluation remains open. No deployment triggered.
### Completed implementation slice — P4-11

- Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/19 — merged to `main` (squash commit `d8bb2b8`).
- Adds a Decision conflicts tab in Executive Memory, backed by the API's owner-scoped list, scan and review lifecycle.
- Displays both source decisions, conflict type, similarity, detector rationale and source identifiers; reviewers can confirm or dismiss candidates without changing source decisions.
- CI run 46805458576 passed Web lint, typecheck, production build and authenticated Playwright browser acceptance. API lifecycle/service/repository tests already passed on main.
- Real-meeting precision/recall evaluation remains open pending a reviewed labeled decision-pair set.
- No Vercel deployment or preview triggered.

### Completed implementation slice — P4-24

- Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/15 — merged to `main` (squash commit `d5e2762`).
- Adds generation and review of deterministic escalation suggestions for overdue commitments, repeated carry-forwards, stale decisions, decision conflicts and at-risk priorities.
- Shows rationale, source identifiers, suggested recipient/message and evidence; accepted/dismissed/resolved states are managed through the API.
- Explicitly review-only: no message sending or external integration.
- Lint, typecheck, production build and authenticated Playwright browser acceptance passed; accepted.
- No deployment triggered.


### Completed feature — P2-10

- API PR: https://github.com/SaurabhT2/meeting-intelligence-api/pull/15 — merged (commit `5401bd0`). Adds owner-scoped speaker-label persistence and authenticated list/update/reset endpoints. Meeting detail overlays corrected display names without mutating original transcript segments or provider labels.
- Android PR: https://github.com/SaurabhT2/meeting-intelligence-android/pull/9 — merged (merge commit `4c97143`). Uses the authenticated API; local aliases update only after server save succeeds. Synced meetings use server labels as source of truth; local-only recordings retain local aliases.
- Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/23 — merged (commit `146b73d`). Adds meeting speaker-label correction and reset controls; visible labels update only after API confirmation.
- iOS PR: https://github.com/SaurabhT2/meeting-intelligence-ios/pull/8 — merged (commit `4bd0d35`). Adds API client/store support and speaker correction/reset controls.
- API CI passed Ruff lint/format, all 519 pytest tests, local Phase 0 security acceptance and local P6 location/venue acceptance.
- Android CI run 46815146657 passed unit tests, lint, debug APK assembly and 16 KB native-library alignment. The emulator-acceptance job was skipped; no emulator/device runtime result is claimed.
- Web lint, typecheck, production build and authenticated Playwright passed. iOS Xcode build passed.
- Additive migration: `20261202080000_p2_speaker_label_overrides.sql`; committed and locally validated, not applied to hosted Supabase.
- **Status:** implementation, merge and configured automated CI accepted across all four clients. Live cross-device persistence/reset verification remains pending hosted migration and approved application release.

### Completed feature — P2-17

- API annotation endpoints were already on main. API regression-test PR: https://github.com/SaurabhT2/meeting-intelligence-api/pull/16 — merged (commit `5b41dcc`); adds bookmark create/list/delete, owner-scope and timestamp-boundary coverage.
- Android PR: https://github.com/SaurabhT2/meeting-intelligence-android/pull/10 — merged (commit `89a79b5`); completes bookmark delete alongside existing create/list and timestamp playback navigation.
- Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/24 — merged (commit `e513715`); adds bookmark create/list/delete, original-audio playback and jump-to-bookmark controls.
- iOS PR: https://github.com/SaurabhT2/meeting-intelligence-ios/pull/9 — merged (commit `56be455`); adds bookmark API operations, saved bookmark list, seek-to-timestamp and secure audio playback.
- API CI run 46818618074 passed Ruff, 522 pytest tests, local Phase 0 security acceptance, local P6 acceptance and Web browser acceptance. Android CI run 46817955724 passed unit tests, lint, debug APK and 16 KB alignment; emulator acceptance was skipped. Web CI run 46818099452 passed lint, typecheck, production build and Playwright. iOS CI run 46817633300 passed syntax, plist and simulator build.
- **Status:** implementation, merge and configured CI accepted across all four platforms. Physical-device/cross-client timestamp-seek verification remains a release gate.

### Completed feature — P2-18

- API human-note endpoints were already on main. API regression-test PR: https://github.com/SaurabhT2/meeting-intelligence-api/pull/16 — merged (commit `5b41dcc`); adds timestamped human-note create/list/delete, owner-scope and timestamp-boundary coverage.
- Android PR: https://github.com/SaurabhT2/meeting-intelligence-android/pull/10 — merged (commit `89a79b5`); adds live note capture during recording, timestamped by the monotonic recording clock, atomically persisted beside the audio and synced after local/shared-GPU transcription creates a meeting.
- Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/24 — merged (commit `e513715`); adds browser microphone recording with pause/resume/stop, live timestamped notes, WAV preparation for the existing upload path and job-indexed localStorage recovery/sync after transcription.
- iOS PR: https://github.com/SaurabhT2/meeting-intelligence-ios/pull/9 — merged (commit `56be455`); adds active-recording notes, atomic local sidecar persistence and sync after transcription creates a meeting. Meeting-detail notes can also use the current audio playback timestamp.
- API CI run 46818618074 passed Ruff, 522 pytest tests, local Phase 0 security acceptance, local P6 acceptance and Web browser acceptance. Android CI run 46817955724 passed unit tests, lint, debug APK and 16 KB alignment; emulator acceptance was skipped. Web CI run 46818099452 passed lint, typecheck, production build and Playwright. iOS CI run 46817633300 passed syntax, plist and simulator build.
- **Status:** implementation, merge and configured CI accepted across all four platforms. Real microphone permission, pause/resume, app/browser recovery and physical-device cross-client sync were not exercised end-to-end; these remain release/runtime acceptance gates.

- No Vercel deployment, preview deployment or hosted Supabase migration was triggered.
