# Wave 2 execution status

**Updated:** 2 December 2026  
**Purpose:** Run a parallel fast-track against the remaining Partial backlog while Wave 1's hardware, external receiver and approval gates continue independently.  
**Selection rule:** Prefer features with substantial code already present, work that can be completed in owned repositories, shared vertical slices, and automated CI/browser acceptance. Do not wait for third-party OAuth credentials, production deployments, customer data or physical-device availability to make code progress.  
**Canonical inventory snapshot (2 Dec 2026):** 173 features — 97 Implemented, 60 Partial, 13 Pending, 2 Deferred, 1 Not implemented. Counts are derived from `trackers/master-feature-inventory.csv` on `main`.  
**Wave 2 scope:** 15 existing Partial features. No feature is promoted to Implemented until its stated implementation and acceptance evidence passes.

## Execution summary

- Wave 2 has been opened as a parallel delivery stream; Wave 1 remains active and is not being closed or reclassified.
- No Vercel deployment or preview deployment is part of Wave 2.
- No production application deployment is implied.
- Do not enable external provider integrations or send external messages as part of these work items.
- Keep all tracker updates in this central GitHub repository.

## Wave 2 execution order

| Order | Feature ID | Feature | Current implementation position | Dependency / blocked on | Wave 2 completion target |
|---:|---|---|---|---|---|
| 1 | P2-02 | Topic, participant, customer and project search | Android PR #6 and Web PR #17 merged. Existing owner-scoped folder/tag/speaker facets plus validated date/meeting/speaker search are delivered. Participant/customer/project/topic facets remain unsourced. | Define trusted synced participant/customer/project/topic metadata and complete API/iOS parity and authenticated acceptance. | Filter UI backed by trusted facets, API query contract tests, Android/Web/iOS parity and acceptance. |
| 2 | P2-03 | Date, speaker and meeting filters | Android PR #6 and Web PR #17 merged. Web tests verify existing date/meeting/speaker query parameters and reject reversed date ranges before a request. | Android timezone/device acceptance and iOS filter parity. | Filter UX and tests for date boundaries, time zones, speaker and meeting criteria. |
| 3 | P2-06 | Trim recording and audio highlights | Android trim sidecar and WAV slicing/export primitives exist; Web/iOS and server named-clip support not complete. | Build named highlight clip UI, persistent owner-scoped storage/share contract, and cross-client acceptance without modifying source audio. | Create/list/play/export named clips without modifying source audio; tests for bounds and persistence. |
| 4 | P2-08 | Audio export and shareable clips | Android trimmed-range WAV export exists. | Complete server-side clip storage and share workflow with owner-scoped access. | End-to-end clip create/export/share tests; source recording remains immutable. |
| 5 | P2-10 | Rename and correct speaker labels | Android speaker display-name overrides exist. | Define owner-scoped synchronization and Web/iOS parity. | Persist overrides across devices and render consistent labels; tests for isolation and conflict behavior. |
| 6 | P2-17 | Bookmarks and timestamped highlights | API/Android persistence foundations exist. | Complete Web/iOS UI and timestamp-to-source navigation. | Create/list/delete bookmarks with source timestamp navigation and cross-client contract tests. |
| 7 | P2-18 | Human text notes during recording | Persistence foundations exist. | Validate active-recording capture, timestamp association and recovery behavior. | Capture/edit notes during an active recording and preserve them through pause/resume/recovery. |
| 8 | P2-21 | User-created templates | API and Web implementations merged; generic CI green. | Targeted authenticated edit/save/delete UI interaction coverage remains. | Owner-scoped CRUD with validation, Web edit/delete UX and regression tests. |
| 9 | P3-17 | Prompt versioning and output validation | API PR #11 merged and accepted (commit e49e5ad): grounded-QA v2, structured-notes v2, active/supported version metadata and citation/abstention regressions. | Complete — all 507 API tests, Ruff lint/format, Web browser acceptance and local Phase 0/P6 Supabase acceptance passed. | Version lifecycle plus regression coverage; reject invalid evidence outputs. |
| 10 | P4-16 | Pending decision dashboard | Web dashboard merged and accepted (PR #14). | Complete — authenticated dashboard response and rendered metrics verified. | Surface age buckets, stale decisions, open conflicts and throughput from owner-scoped API data. |
| 11 | P4-21 | Strategic priority tracking | Web workspace merged and accepted (PR #12); API lifecycle/owner-scope tests passed. | Complete — authenticated Web browser acceptance passed. | Create/list/transition priorities with history and owner isolation. |
| 12 | P4-22 | Promise-to-delivery tracking | Authenticated Web analytics workspace merged and accepted (PR #16, commit 0ef45e1). | Complete — lint/typecheck/build and authenticated Playwright browser acceptance passed. | Show on-time/late/overdue/dropped and carry-forward metrics with date-boundary tests. |
| 13 | P4-23 | Cross-meeting risk detection | API risk aggregation and owner-scoped review persistence merged (PR #12, b3016e4); Web evidence inbox and saved dismiss/resolve states merged (PR #18, b1cd1c8). | Real-meeting precision/recall evaluation against a reviewed risk label set. | Render owner-scoped risks with evidence and regression tests for aggregation. |
| 14 | P4-11 | Decision contradiction detection | API conflict scan/list/review lifecycle and Web conflict inbox/review controls are merged (Web PR #19). | Real-meeting precision/recall evaluation on a reviewed labeled dataset. | Review contradictions with evidence/source navigation and owner isolation. |
| 15 | P4-24 | Commitment escalation suggestions | Web Escalations tab merged and accepted (PR #15, commit d5e2762). | Complete — lint/typecheck/build and authenticated Playwright browser acceptance passed before merge. | Generate/review/accept/dismiss/resolve suggestions in Web; no external message sending. |

## Delivery rules

1. Work on one vertical slice at a time; group related feature IDs into a shared PR only when they share the same implementation and test boundary.
2. Reuse existing API contracts and migrations. Add additive migrations only when necessary; never mutate hosted data for local acceptance.
3. Keep feature implementation status separate from merge, automated test, deployment and acceptance stages.
4. Green CI alone does not close a feature. Require the relevant API/client/browser tests and source evidence.
5. Keep all external providers, OAuth, push credentials and real customer-data integrations out of this Wave 2 scope.
6. No Vercel deploy, preview deploy or production release without separate explicit approval.

## First execution batch

Start with P2-02 and P2-03 as one search/filter vertical slice, then P2-06 and P2-08 as one clip vertical slice. These reuse existing Android/API foundations and are the best candidates for parallel code/test closure without waiting on external providers or hardware.

## Progress

| Measure | Count |
|---|---:|
| Wave 2 scope | 15 |
| Implemented and accepted in Wave 2 | 5 (P4-16, P4-21, P4-22, P4-23, P4-24) |
| In progress | 3 (P2-02/P2-03 shared slice, P2-21, P4-11) |
| Not started | 8 |

### Active feature — P2-02 / P2-03

- Android PR: https://github.com/SaurabhT2/meeting-intelligence-android/pull/6 — merged to `main` (commit `37475b1`).
- Wires search/status filtering into advanced recording filters and adds local-date range, speaker, folder, tag and synced-meeting-only controls.
- Loads owner-scoped folder/tag/speaker metadata for the current recordings page; optional metadata failures do not hide recordings.
- Participant/customer/project/topic are not exposed as controls yet: a verified synced metadata contract is still needed.
- CI run 46792212117 passed unit tests, lint, debug APK assembly and 16 KB native-library alignment. Emulator acceptance was skipped by the workflow. Merged; no Vercel deployment or preview.

### Active feature — P2-21

- API PR: https://github.com/SaurabhT2/meeting-intelligence-api/pull/10 — merged to `main` (merge commit `4020594`)
- Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/9 — merged to `main` (merge commit `5b1efcf`)
- API changes: owner-scoped `PUT /api/v1/notes/templates/{template_id}`, validation schema, repository update method, and API tests for success, missing/non-owned template and invalid payload.
- Web changes: custom-template edit form, owner-created template list, delete confirmation and API wiring; built-in templates remain read-only.
- API CI: all four jobs passed (quality/tests, Web browser acceptance, local Supabase Phase 0 security and P6 local Supabase).
- Web CI: lint/typecheck/production build and browser acceptance both passed.
- Both API and Web PRs are merged. P2-21 remains Partial only for targeted authenticated CRUD interaction coverage; no Vercel deployment was triggered.



### Active feature — P3-17

- API PR: https://github.com/SaurabhT2/meeting-intelligence-api/pull/11 — merged to `main` (squash commit `e49e5ad`).
- Versions the grounded QA prompt to `phase3-grounded-qa-v2` and structured memory extraction prompt to `structured-notes-v2`; exposes active/supported prompt-version metadata while preserving legacy v1 as historical.
- Adds regression coverage for version provenance, exact citation validation and abstention on fabricated, unknown or mismatched citations.
- CI run 46805312939 passed Ruff lint/format, all 507 pytest tests, Web browser acceptance, local Phase 0 security acceptance and local Phase 6 acceptance.
- No hosted data or external model configuration changed. No deployment triggered.

### Active feature — P4-16

- Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/14 — merged to `main` (merge commit `d9ed6ca`).
- Uses existing authenticated API endpoint `/api/v1/memory/decision-dashboard?stale_after_days=14`.
- Added pending/stale/open-conflict/oldest-age metrics, an age-prioritised decision list, attention indicators and a link to the full decision ledger.
- Lint, typecheck, production build and authenticated Playwright acceptance all passed.
- No deployment triggered.


### Active feature — P4-22

- Web PR #11 was closed because P4-21 changed the shared E2E file after the original branch was cut. The delivery dashboard changes were preserved and then rebuilt on current `main` after P4-24 merged.
- Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/16 — merged to `main` (commit `0ef45e1`).
- Uses the existing owner-scoped promise-to-delivery analytics API.
- Adds reporting windows (30/90/180/365 days), on-time and delivery rates, outcome counts, overdue work, per-owner results and repeated carry-forward lineage.
- Adds workspace navigation and authenticated Playwright coverage for the report and key sections.
- Clean-rebase CI run 46790252290 passed ESLint, TypeScript, production build and authenticated Playwright browser acceptance.
- Accepted. No Vercel deployment or preview triggered.

### Active feature — P4-21

- Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/12 — merged to `main` (merge commit `97f3f9b`)
- Adds priority creation with optional entity linking, lifecycle transitions using the backend's valid transition matrix, optional transition notes and append-only status history.
- Adds authenticated Playwright coverage.
- API lifecycle/owner-scope regression tests passed; Web lint/typecheck/production build and authenticated Playwright browser acceptance passed. Feature accepted.
- No deployment triggered.


### Active feature — P4-23

- API PR: https://github.com/SaurabhT2/meeting-intelligence-api/pull/12 — merged to `main` (commit `b3016e4`).
- Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/18 — merged to `main` (commit `b1cd1c8`).
- API adds separate owner-scoped `memory_risk_reviews` persistence and authenticated GET/POST endpoints. Dismissal/resolution is stored separately from commitments, decisions, priorities and observations.
- Web adds the cross-meeting risk inbox, severity filter, source/evidence inspection and persisted dismiss/resolve controls.
- API CI run 46803931221 passed Ruff, pytest, authenticated Web browser acceptance, local Phase 0 security and local P6 migration/acceptance; Web authenticated Playwright passed.
- Accepted for implementation and UI workflow; real-meeting precision/recall evaluation remains open. No deployment triggered.
### Active feature — P4-11

- Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/19 — merged to `main` (squash commit `d8bb2b8`).
- Adds a Decision conflicts tab in Executive Memory, backed by the API's owner-scoped list, scan and review lifecycle.
- Displays both source decisions, conflict type, similarity, detector rationale and source identifiers; reviewers can confirm or dismiss candidates without changing source decisions.
- CI run 46805458576 passed Web lint, typecheck, production build and authenticated Playwright browser acceptance. API lifecycle/service/repository tests already passed on main.
- Real-meeting precision/recall evaluation remains open pending a reviewed labeled decision-pair set.
- No Vercel deployment or preview triggered.

### Active feature — P4-24

- Web PR: https://github.com/SaurabhT2/meeting-intelligence-web/pull/15 — merged to `main` (squash commit `d5e2762`).
- Adds generation and review of deterministic escalation suggestions for overdue commitments, repeated carry-forwards, stale decisions, decision conflicts and at-risk priorities.
- Shows rationale, source identifiers, suggested recipient/message and evidence; accepted/dismissed/resolved states are managed through the API.
- Explicitly review-only: no message sending or external integration.
- Lint, typecheck, production build and authenticated Playwright browser acceptance passed; accepted.
- No deployment triggered.

