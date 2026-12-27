# Meeting Intelligence — Implemented Feature Testability Audit

**Audit date:** 26 December 2026  
**Scope:** Follow-on 118-feature cohort; only rows whose detailed status is `Implemented`  
**Working baseline:** central repository `main` at `df771b2e646a7eb85cbc19512c3c68bcd067270a`  
**Sources:** [Product Status Register](https://github.com/SaurabhT2/meeting-intelligence/blob/main/trackers/product-status-register.md) (blob `faa4fc480d1286e9b4bda2d053bffabe9d44e060`) and [590-scenario traceability](https://github.com/SaurabhT2/meeting-intelligence/blob/main/trackers/test-traceability.csv) (blob `5357203f4707407433b38d06d0def2dd2b7499a2`).

## 1. Scope reconciliation

The 173-row register defines the follow-on cohort as the 118 IDs outside the original 55-feature cohort. Recounting the detailed feature rows gives:

| Status | Count |
|---|---:|
| Implemented | 106 |
| Partial | 6 |
| Pending | 2 |
| Deferred | 3 |
| Not implemented | 1 |
| **Total** | **118** |

The prose summary in the register/README still contains older 103/104 implementation counts. This audit uses the 118 detailed feature rows as the row-level source and records the mismatch for correction after review.

## 2. Scenario-to-feature mapping baseline

The 590-row traceability CSV maps cases to feature IDs through the `case_id` prefix (`AND-Px-yy-nnn`). The 106 implemented features in this cohort account for **407 scenario rows**.

| Mapping status | Scenario cases |
|---|---:|
| Test file paths present on current main | 104 |
| Remap required | 19 |
| No test mapping | 284 |
| **Total** | **407** |

At feature level:
- **46** features have at least one current-main test-path mapping.
- **5** have every catalogue scenario mapped to a current-main test path.
- **41** have partial current-main mapping.
- **58** have no current-main path mapping yet.
- **2** have no scenario rows in the catalogue.

## 3. Automation inventory (not a pass rate)

| Scenario automation label | Cases |
|---|---:|
| Automated | 28 |
| Being automated | 95 |
| Not automated | 284 |
| **Total** | **407** |

Automation feasibility is a separate field. Most cases are classified as automatable, but that does not mean the test exists, is mapped to main, or has been run. The CSV includes each feature's detailed feasibility categories, test paths, methods and case IDs.

## 4. Source-code test discovery pass

The initial traceability file under-mapped tests. A direct current-main tree and test-source inspection found additional candidate test files beyond the traceability mappings. The updated CSV now records those paths separately from the formal scenario-to-test mapping.

- **100 of 106** implemented features now have at least one traceability or source-discovered test/validator path.
- **6** still have no candidate path in this first source-discovery pass: P1-35, P0-16, P1-33, P1-22, P2-30, P5-21.
- **70** feature rows received additional source-discovered test candidates in this pass.
- **98 of 106** have at least one candidate test file in API, Android, Local Agent or Web repositories whose latest inspected CI suite passed. This means autonomous unit/API/browser rerun is plausible for at least part of those features; it is not full acceptance coverage.
- One additional feature (P0-22) has an iOS static security validator in a passing iOS CI run; one (P0-21) has a central parity-calculator test file, but no current central CI run was found for it.
- **0 of 106** currently have every catalogue scenario labelled `AUTOMATED`; 28 scenario rows are `AUTOMATED`, 95 are `BEING_AUTOMATED`, and 284 are `NOT_AUTOMATED`.
- These are candidate mappings, not a claim that every acceptance scenario is covered. Some tests exercise only supporting logic or contracts; they still need a scenario-by-scenario relevance review.

The source discovery inspected current-main test trees and files in API, Android, Web and Local Agent, plus iOS static validation scripts. The API tree contains dedicated tests for worker scheduling, notes generation/templates, transcription providers, privacy/retention, grounded Q&A, Executive Insights, workflows, webhooks and locations. Android includes recording, audio clips, search filters, transcript export, reports, reminders and location unit tests. Web includes authenticated Phase 4, Phase 5 and Phase 6 browser suites. Local Agent includes Whisper, live-chunk, diarization, Ollama and queue-worker tests.

## 5. Latest inspected repository CI baseline

| Repository | Main SHA | Latest inspected run | Result |
|---|---|---|---|
| API | `c2b87faa31722137ceb04ec7b9826e4b256a5109` | [#1576](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/51949749334) | Quality/tests, browser functional acceptance and Supabase acceptance jobs passed |
| Web | `6e297b3aea06bf063b6e89c47804fa78ccb7c1ad` | [#375](https://github.com/SaurabhT2/meeting-intelligence-web/actions/runs/51795525114) | Lint, typecheck, production build and Playwright acceptance passed |
| Android | `a1318cdce794e00527f2dcca1589aea1f832b04b` | [#388](https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/51883560173) | Unit tests, lint, APK build and alignment passed; emulator acceptance remains queued |
| iOS | `3a75b1cfe9c1aee3d371d3d90afc1c6d66e1813c` | [#229](https://github.com/SaurabhT2/meeting-intelligence-ios/actions/runs/51795972060) | Swift/plist/security checks and simulator build passed |
| Local Agent | `32d0a79598466a1d3624f28811a4ece9ea60a4ba` | [#142](https://github.com/SaurabhT2/meeting-intelligence-local-agent/actions/runs/49196562490) | Unit tests, Ruff and Windows launcher parse passed |
| Central governance | `df771b2e646a7eb85cbc19512c3c68bcd067270a` | No push workflow on inspected commit | Tracker/evidence repository |

Repository-wide CI is supporting evidence only. It does not prove that every one of the 106 features has feature-specific acceptance coverage.

## 6. Classification rules for the next audit pass

- **Autonomous rerun candidate:** current-main test path exists and the test can run in CI/local test infrastructure without a user/device/provider action.
- **Environment-gated autonomous:** test is automatable but needs a disposable non-production DB, authenticated test identity, GPU/Local Agent, golden dataset or device farm.
- **Owner-assisted acceptance:** requires a real account, physical device, human quality judgement, provider consent or production-only evidence.
- **Mapping gap:** no current-main test path; inspect source and repository tests before concluding that no test exists.
- **Scenario gap:** feature has no scenario row; create feature-specific acceptance cases before claiming testability.

No feature is marked accepted by this inventory. This is an initial mapping baseline; current CI runs and live external acceptance must be tied back to each feature row before changing verification status.


## 7. Method-level verification pass — first batch

The first method-level batch inspected the actual current-main source, not only tracker strings. These files and methods were confirmed to exist:

| Repository / file | Confirmed method-level evidence | What it actually proves |
|---|---|---|
| API `tests/test_transcription_jobs.py` | `test_idempotency_key_returns_original_job_for_same_owner`, `test_job_is_not_visible_to_another_owner`, `test_job_response_exposes_stable_progress_contract` | Job idempotency, owner isolation and response contract; not end-to-end mobile retry. |
| API `tests/test_worker.py` | `test_worker_completes_successful_job`, `test_worker_records_retryable_failure`, `test_worker_renews_lease_during_processing` | Worker success/retry/lease behavior with test doubles; not real GPU processing or worker outage recovery. |
| API `tests/test_worker_heartbeat_repository.py` | `test_get_status_marks_fresh_heartbeat_online`, `test_get_status_marks_stale_heartbeat_offline` | Heartbeat freshness classification. |
| API `tests/test_supabase_job_repository.py` | `test_claim_maps_worker_lease_metadata`, `test_renew_lease_requires_current_worker_ownership`, `test_upload_idempotency_key_reuse_with_different_metadata_is_rejected` | Repository-level lease fencing and idempotency metadata. |
| API `tests/test_live_chunk_worker.py` | `test_live_worker_offsets_segment_and_word_timestamps`, `test_live_worker_records_retryable_processing_error`, `test_live_worker_does_not_commit_after_lease_renewal_fails` | Worker chunk processing/timestamps/retry and lease fencing; not client-to-server chunk delivery. |
| API `tests/test_library_api.py` | photo attachment owner-scope, corrupt-path, signing-failure and short-lived audio URL tests | API authorization and storage URL contracts; not full external bucket policy proof. |
| Android `LiveChunksTest.kt` | `chunkStartsAreTheSumOfEarlierDurations`, `everyFrameLandsInExactlyOneChunk`, `finishKeepsAUsableTailAndDropsAScrap` | Local chunk framing invariants only. |
| Android `SyncCoordinatorRetryTest.kt` | `sessionStillClosingIsRetryableAndMarkerRemainsPending`, `transientOfflineSyncFailureKeepsTranscriptPendingForRetry` | Client retry state transitions with test doubles; not process death/network handoff on a physical device. |
| Android `RecordingRecoveryStoreTest.kt` | `interruptedRecordingSurvivesStoreRecreationAndIsConsumedOnce`, `missingOrEmptyAudioIsNotOfferedForRecovery` | Durable recovery-marker logic; not OS-level process-kill behavior. |
| Local Agent `tests/test_live_chunks.py` | ordered queue/context, retryable inference errors, permanent chunk failures, authenticated broker preflight | Local worker orchestration and preflight contracts. |
| Local Agent `tests/test_processors.py` | `test_transcription_requests_and_preserves_word_timestamps`, Whisper CLI parsing and unconfigured-model rejection | Processor contract and timestamp preservation; not model-quality acceptance on a golden corpus. |
| Local Agent `tests/test_diarization.py` | audio resampling/loading, token preflight, word timing/confidence, graceful diarization failure | Diarization integration boundaries; GPU/model quality and speaker-attribution accuracy still need controlled dataset evaluation. |
| Web `e2e/phase5-google-workspace.spec.ts` | OAuth connect, connected-account credential non-disclosure, owner-scoped sync status/manual sync | Browser flow against CI fixtures; does not establish a real Google tenant consent and production sync. |
| Web `e2e/phase6-location.spec.ts` | venue application/external map handoff and conference/offsite briefing grouping | Browser-level location feature flows against test data. |

The Android `RecordingLifecycleTest.kt` path recorded in the earlier source-discovery inventory returned 404 on the current-main fetch. It is therefore **not counted as verified method evidence** in this batch; the path/mapping needs reconciliation. Other fetched test files above returned current-main blob SHAs successfully.

## 8. CI job-level evidence and execution boundaries

The latest inspected API run (#1576) was inspected at job/step level:
- `Quality and tests`: passed, including Ruff and Pytest.
- `Web browser functional acceptance`: passed.
- `Supabase local location acceptance (P6)`: passed, including migrations, synthetic identities and transactional location/venue acceptance.
- `Supabase local Phase 0 security acceptance`: passed, including the Phase 0 live-transcription security acceptance, Meeting Capture ingestion, Google Workspace ingress, P1-28 security, P2-14 translation and other listed acceptance scripts.
- `P0-03 local Supabase two-hour signed-upload expiry acceptance`: skipped. This is a concrete acceptance gap; it must not be inferred as passed from the overall workflow's green conclusion.

The latest Android run (#388) has a passed build/unit-test job, but the separate `emulator-acceptance` job was still **queued** when inspected. Therefore, device/emulator acceptance is not yet evidenced by that run.

The latest Web run (#375) passed its isolated Supabase + API + authenticated Playwright browser-acceptance job. The Local Agent run (#142) passed its unit-test/Ruff/Windows-launcher-parse job. These are suite-level signals; each scenario still needs an exact method and execution-layer match.

## 9. Operational conclusion from this batch

- The API, Web and Local Agent have runnable CI test infrastructure for substantial portions of their features.
- Android JVM/unit coverage is present, but the emulator job is a separate gate and was queued in the inspected run.
- A test method that verifies a client-side invariant is only partial evidence for an end-to-end scenario that includes network, backend persistence, OS lifecycle, real provider authorization or physical capture.
- No tests were dispatched or rerun in this pass. The GitHub integration exposes rerun actions for failed jobs, but the inspected jobs were passing or queued; no failed job was eligible for a targeted rerun. A general workflow-dispatch action was not available in the discovered GitHub actions.
- This section is a first batch of method-level verification, not yet a completed 106-feature method audit. The inventory and formal traceability remain unchanged until each scenario-to-method relationship is validated.


## 10. Cohort-wide autonomy feasibility — scenario-level recount

Recomputed directly from the 407 traceability rows whose feature IDs are in the 106-feature Implemented cohort:

| Scenario feasibility classification | Cases | Interpretation |
|---|---:|---|
| `AUTOMATABLE` | 317 | No special device/provider/golden-data classification is recorded; can generally be exercised in a normal test harness. |
| Environment/device/integration/evaluation gated | 73 | Automatable, but requires one of device/emulator/device farm, non-production DB, authenticated API, backend integration, golden data/evaluation harness or a similar controlled environment. |
| `AUTOMATABLE_WITH_HUMAN_SIGNOFF` | 4 | Automation can prepare evidence, but a human decision/sign-off remains part of acceptance. |
| Blocked by missing feature/consent/context contract | 13 | The implementation/contract dependency must be resolved before a meaningful test can be authored or executed. |
| **Total** | **407** | |

Thus **390 of 407 scenarios are classified as automatable in principle** (317 ordinary-harness + 73 controlled-environment cases). This is a feasibility count, not a count of tests already implemented, currently runnable, or passed. Only 28 scenarios carry the formal `AUTOMATED` label; 95 are `BEING_AUTOMATED`; 284 are `NOT_AUTOMATED`.

At feature level, the inventory classifies:
- **93/106** as automatable with an environment or harness.
- **10/106** as blocked by a dependency/contract.
- **1/106** as requiring human sign-off.
- **2/106** as having no scenario catalogue rows.

The current-main path-mapping counts remain: 5 fully mapped features, 41 partially mapped, 56 with no test-path mapping, 2 requiring path remap, and 2 with no scenario cases. The 56 + 2 mapping gaps correspond to 58 features with no usable current-main path mapping. Do not interpret "no test-path mapping" as "no tests exist": source discovery found candidates for many of these.

The 84 blank preferred-layer values in the 407-row catalogue are a metadata quality gap. They should be populated before using preferred-layer data to allocate device, API, UI, worker or evaluation acceptance work.


## 11. High-priority traceability defects found during blocker review

The scenario rows for some feature IDs appear semantically inconsistent with the feature register. Examples from the current traceability CSV:

- **P5-14 — Email integration:** its catalogue scenarios describe an agent requesting out-of-scope tools and requesting write scope under read-only permission. Those are tool authorization/approval scenarios, not email integration acceptance.
- **P5-20 — Webhooks and external API:** its scenarios describe changing an approval policy and handling an approval created under an old policy version. These do not directly validate webhook delivery or external API behavior.
- **P5-21 — MCP server:** its only scenario is exhausting an agent quota. That does not establish MCP protocol/server behavior.
- **P6-08 — Location-aware briefing and conference/offsite mode:** the listed scenarios describe deleting location history and deleting a contextual record, not generating a location-aware briefing.
- **P6-10 — Export and delete location metadata independently:** its scenarios describe feature-flag disabled behavior, OS-level permission revocation, network traffic, sampling frequency and TalkBack. These do not directly validate independent export/deletion.

These are not merely missing test methods: the scenario-to-feature association itself needs correction. Do not use these rows as evidence that the named feature is covered. Reconcile the canonical feature IDs, catalogue group names and scenario descriptions before updating formal automation labels.

The P5 rows also refer to workflow/approval API contracts on a draft branch and an Android approval/execute client that is not integrated. P6 rows contain a mixture of current-main API/DB evidence and outstanding Android emulator/RLS/source-revocation acceptance. Those must be split into precise implementation, test-environment and acceptance gates rather than treated as a single blocked feature.

### Immediate remediation order

1. Correct scenario-to-feature associations for P5-14, P5-20, P5-21, P6-08 and P6-10 before counting their mapped tests.
2. Add feature-specific scenario catalogues for P3-13 and P3-14.
3. Add tests for P1-22, P1-33, P1-35 and P2-30; inspect P5-21 implementation/contract before authoring MCP tests.
4. Obtain the human Phase 0 decision/sign-off for P0-16 and attach the evidence.
5. Resolve P5 approval/consent dependencies and P6 Android/device/RLS gates with explicit owners and runnable acceptance jobs.

This remediation list is audit output only. The canonical traceability CSV and product status register have not been changed.


## 12. Fresh execution campaign — 26 Dec 2026

To move beyond historical CI evidence, documentation-only audit branches and draft PRs were created. No application code or workflow definitions were changed. These PRs exist solely to invoke each repository's existing pull-request CI; do not merge them.

| Repository | Audit PR | Workflow run | Current result at inspection |
|---|---|---|---|
| API | [#136](https://github.com/SaurabhT2/meeting-intelligence-api/pull/136) | [CI #51967458745](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/51967458745) | Quality/tests passed, including Ruff lint, Ruff format, Pytest. Supabase Phase 0 security acceptance still running; P6 location acceptance pending. Browser acceptance and P0-03 two-hour expiry job skipped on PR trigger. |
| Web | [#70](https://github.com/SaurabhT2/meeting-intelligence-web/pull/70) | [Web CI #51967463719](https://github.com/SaurabhT2/meeting-intelligence-web/actions/runs/51967463719) | ESLint and TypeScript passed; production build still running at last inspection. Browser acceptance is not present in the PR job list; prior main run #375 remains evidence for the authenticated Playwright suite. |
| Local Agent | [#10](https://github.com/SaurabhT2/meeting-intelligence-local-agent/pull/10) | [Python checks #51967468228](https://github.com/SaurabhT2/meeting-intelligence-local-agent/actions/runs/51967468228) | Full unit test step passed, Ruff passed, Windows PowerShell launcher parse passed; job completed successfully. |

Fresh execution evidence now exists for:
- API: Pytest + lint + format on the audit PR head.
- Local Agent: unit tests + Ruff + Windows launcher parse on the audit PR head.
- Web: lint + typecheck passed; build was still in progress at last inspection.

API PR CI also started the isolated local Supabase Phase 0 security acceptance job. At last inspection it was still running the local Supabase startup step; migrations, synthetic identities, audio bucket provisioning and individual acceptance scripts had not yet completed. P6 location acceptance was queued behind it. Do not count those gates as passed until job completion is fetched.

### Deliberate execution limitations

- The P0-03 signed-upload expiry soak workflow has `workflow_dispatch` only. The GitHub integration available for this audit is read-oriented for workflow definitions and does not expose a workflow-dispatch action. Its job was skipped on PR CI, so the actual two-hour expiry test remains unexecuted.
- Android's emulator acceptance is restricted by workflow conditions to owner-controlled push branches/self-hosted runner. The current PR trigger cannot execute that job. The prior main run's emulator job remains queued. Do not count emulator/device acceptance as passed.
- The API PR CI intentionally skips its browser acceptance job on this event; use the existing Web CI's PR workflow and prior API main browser run as separate evidence, without conflating them.
- These audit PRs are documentation-only CI triggers. They are not product implementation changes and must remain unmerged; close them after evidence collection.



### Fresh PR CI completion update

Follow-up inspection confirms:
- **API #136:** `Quality and tests` completed successfully. Pytest, Ruff lint and Ruff format all passed. The isolated Supabase Phase 0 acceptance job remains in progress at local Supabase startup; the P6 location acceptance job remains pending.
- **Web #70:** lint, TypeScript and production build all completed successfully. The job completed successfully.
- **Local Agent #10:** unit tests, Ruff and Windows launcher parse all completed successfully. The job completed successfully.

These are newly executed results on the documentation-only audit PR heads, not inherited historical results. API DB acceptance is not yet complete; API browser acceptance and P0-03 expiry soak are skipped on this PR event. Android emulator/device acceptance remains outside this PR-triggerable path.


### Android hosted unit-test execution added

- **Android audit PR [#50](https://github.com/SaurabhT2/meeting-intelligence-android/pull/50)** was created as a documentation-only trigger.
- Fresh Android CI run [#51967677143](https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/51967677143) started on the PR head.
- The hosted `build` job (Gradle unit tests, lint, APK assembly and 16 KB alignment) was in progress at last inspection.
- The self-hosted emulator-acceptance job is intentionally not triggered by this PR because the workflow restricts it to owner-controlled push branches. It remains a separate device gate.


### API isolated Supabase acceptance completed

The API PR #136's **Supabase local Phase 0 security acceptance** job has now completed successfully. The job started an isolated Supabase stack, applied migrations, seeded synthetic identities, provisioned the private local audio bucket, and successfully ran all of the following named acceptance steps:

- Phase 0 live-transcription security
- Meeting Capture transcript ingestion
- Google Workspace event ingress
- P2-27 terminal job notifications
- P2-31 account export and deletion
- P1-28 comprehensive security
- Signed-upload URL contract
- Phase 5 workflow control-plane
- P5-18 commitment carry-forward
- P5-14 Gmail delivery reconciliation
- Local Agent inference queue
- P2-14 transcript translation owner/retention

Every listed step, migration setup and cleanup step reported `success`. This is fresh CI execution evidence from the audit PR head. It is still not permission to mark every related feature Verified: the catalogue-to-feature mapping defects identified above must be corrected first, and each acceptance script's scope must match the feature.

The separate **P6 location acceptance** job is still in progress. The P0-03 two-hour signed-upload expiry soak remains skipped because it is a manual-dispatch-only workflow.


### Current execution queue snapshot

At the latest poll:
- API P6 location job is still running at `Start local Supabase`; migration and transactional Phase 6/venue tests have not started yet.
- Web Playwright browser acceptance has started. It successfully created the isolated Supabase database, applied migrations, provisioned synthetic owner identities and is installing API dependencies before launching the API and browser tests.
- Android hosted build has completed SDK/NDK/CMake installation and is executing `./gradlew testDebugUnitTest`. Lint, APK assembly and alignment checks are queued behind it.

No feature-level status was promoted to Verified as a result of these suite runs. The report records execution evidence only.


### Final fresh CI results — 26 Dec 2026

All four hosted repository CI campaigns have now completed. These runs were triggered by documentation-only audit PRs; no application code or workflow configuration was changed.

| Repository / run | Completed jobs and result |
|---|---|
| API [#51967458745](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/51967458745) | Quality and tests **success** (Ruff lint, Ruff format, Pytest); Supabase local Phase 0 security acceptance **success**; Supabase local Phase 6 location/venue acceptance **success**. |
| Web [#51967463719](https://github.com/SaurabhT2/meeting-intelligence-web/actions/runs/51967463719) | Lint, TypeScript, production build **success**; isolated Supabase + local API + authenticated Playwright browser acceptance **success**. |
| Local Agent [#51967468228](https://github.com/SaurabhT2/meeting-intelligence-local-agent/actions/runs/51967468228) | Unit tests, Ruff and Windows launcher parse **success**. |
| Android [#51967677143](https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/51967677143) | Hosted Gradle unit tests, lint, debug APK assembly, 16 KB native-library alignment and artifact upload **success**. Separate self-hosted `emulator-acceptance` job **skipped** by PR-trigger conditions. |

API's separate `Web browser functional acceptance` job was skipped on the API PR event; the Web PR's authenticated Playwright acceptance did run and pass. The API `P0-03 local Supabase two-hour signed-upload expiry acceptance` job was skipped because it is manual-dispatch-only and the available GitHub action integration does not expose workflow dispatch. The two-hour expiry soak therefore remains unexecuted.

**What this proves:** fresh hosted test evidence now exists for all four actively tested repositories, including API unit/integration and database acceptance, authenticated browser acceptance, Local Agent unit tests, and Android hosted unit/build gates.

**What this does not prove:** all 106 Implemented features are accepted. Test-to-feature semantic mapping remains incomplete; several catalogue associations are demonstrably wrong; real Google tenant consent/provider behavior, physical-device/emulator lifecycle, GPU/model-quality golden-corpus evaluation, production storage/provider configuration, and human sign-offs remain separate gates. No feature status in the canonical register or traceability catalogue has been changed by these CI results.

The documentation-only PRs remain unmerged and are not product changes. Close them after preserving the run links; do not merge them.


## 13. Traceability remediation and MCP test-gap closure work

A source-level review confirmed semantic mismatches between five feature descriptions and their scenario rows: P5-14 (Gmail integration vs tool permissions), P5-20 (webhooks vs approval-policy versioning), P5-21 (MCP server vs quota exhaustion), P6-08 (location-aware briefing vs location deletion), and P6-10 (independent location export/delete vs release governance/device permissions). P3-13 and P3-14 are implemented features with no catalogue scenarios.

An evidence-based proposal was added on this audit branch:
- [Traceability remediation proposal](https://github.com/SaurabhT2/meeting-intelligence/blob/audit/implemented-feature-testability-2026-12-26/trackers/traceability-remediation-proposal-2026-12-26.md)
- Proposal commit: `f8d8e3959b278cf060add15866e25cbd63be0e24`

The proposal maps P5-14 to Gmail send/bounce tests, P5-20 to HTTPS/HMAC/deduplication/retry tests, P6-08 to event briefing/timezone/attachment tests, and P6-10 to owner-scoped location export/deletion tests. It proposes dedicated MCP protocol scenarios for P5-21 and missing unanswered-question/contradiction scenarios for P3-13/P3-14. It does not alter canonical `main` traceability or feature status.

### P5-21 dedicated MCP test suite — execution pending

A test-only branch and draft PR were created:
- Branch: `test/mcp-protocol-acceptance-2026-12-26`
- [API PR #137](https://github.com/SaurabhT2/meeting-intelligence-api/pull/137)
- Test file: `tests/test_mcp_api.py`
- Head commit: `0a0a45ce75510512f905b345d5bc658b2dc1239a`
- Fresh CI run: [#51968876002](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/51968876002)

The new tests cover unauthenticated access, JSON-RPC initialize/version/capabilities, tool discovery/schema, authenticated owner scoping for memory search, too-short query rejection, evidence/idempotency requirements, pending-approval proposal behavior without execution, unknown method/tool errors and initialized notification acknowledgment. The test suite uses dependency overrides and fakes; it does not contact a real MCP client or production database.

At the latest poll, API quality/test job was installing dependencies; Ruff and Pytest had not yet started. Supabase Phase 0 and P6 jobs were queued/pending. Browser acceptance and P0-03 expiry soak were skipped on the API PR event. Do not mark P5-21 automated or verified until the dedicated test job completes successfully and the tests are inspected for assertion relevance. PR #137 is a test-only draft and must not be merged without review.


### P5-21 MCP test campaign — first rerun result

The first CI attempt (#51968876002) stopped at the Ruff format check before Pytest because the new test file needed formatting. Ruff lint passed; the failure was formatting-only. The file was corrected and pushed to PR #137. On the corrected head, fresh run [#51968998091](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/51968998091) passed Ruff lint, Ruff format and the complete Pytest suite: **990 passed, 3 warnings**. This includes the new MCP API tests.

The separate Phase 0 local Supabase job was still in local Supabase startup at the latest poll; P6 location acceptance was pending. Browser acceptance and P0-03 two-hour expiry soak were skipped on this API PR event. Therefore the dedicated MCP test code has passed API CI, while the complete workflow run and database acceptance gates are not yet complete.


### P5-21 MCP test campaign — expanded final snapshot

Fresh API PR CI [#51968998091](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/51968998091) now confirms:
- Quality and tests: **success**.
- Ruff lint: **success**.
- Ruff format: **success**.
- Pytest: **990 passed, 3 warnings**.
- Isolated Supabase Phase 0 security acceptance: **success**, including all named acceptance scripts and cleanup.
- Isolated Supabase Phase 6 location acceptance: **in progress**; Supabase startup/retry step was active at the latest poll, with migrations and transactional location/venue tests pending.
- API PR browser acceptance: skipped by trigger conditions.
- P0-03 two-hour signed-upload expiry soak: skipped; manual-dispatch-only.

The P5-21 test addition is passing in the full API Pytest suite, including the owner-isolation and approval-gating assertions. It remains a draft, test-only PR (#137), unmerged. Keep P5-21 verification Not verified until protocol interoperability/security acceptance is added; do not promote catalogue automation labels before canonical scenario rows are corrected and reviewed.


### Final completion — MCP PR #137 API acceptance gates

Final poll of API run [#51968998091](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/51968998091) confirms:
- Quality and tests: **success** — Ruff lint, Ruff format, Pytest (990 passed, 3 warnings).
- Supabase local Phase 0 security acceptance: **success**.
- Supabase local Phase 6 location acceptance: **success** — local Supabase startup, migrations/seeding, transactional Phase 6 location acceptance and transactional venue/event acceptance all completed successfully, followed by cleanup.
- Web browser functional acceptance: **skipped** on API PR event (separately passed on Web PR #70 in run #51967463719).
- P0-03 two-hour signed-upload expiry acceptance: **skipped**, manual-dispatch-only.

This closes the previously pending Phase 6 job for the MCP test branch. The Phase 0 and Phase 6 suites are broad repository acceptance suites; they are not evidence that MCP protocol interoperability was exercised by those suites. P5-21's dedicated MCP tests passed in Pytest, but external MCP client conformance, production authentication/authorization review, and real deployment behavior remain unverified.

PR #137 remains a test-only draft and unmerged. No application implementation was changed.


## 14. P3-13 / P3-14 method-level source evidence

The current-main API test file `tests/test_meeting_qa.py` contains:
- `test_structured_unanswered_questions_and_contradictions_require_valid_evidence_ids`: exercises both findings from a controlled model response; unanswered-question evidence must resolve to known evidence IDs, while contradiction evidence must resolve to at least two distinct known IDs.
- `test_structured_evidence_is_empty_when_model_omits_or_malforms_fields`: rejects malformed unanswered-question evidence and one-sided contradiction evidence.
- The production validator is `MeetingQAService._evidence_items` in `app/services/meeting_qa.py`; it filters unknown IDs, deduplicates IDs, and enforces minimum evidence counts (one for unanswered questions, two for contradictions).

For P3-14, `tests/test_meeting_assistant_evaluation.py` also contains:
- `test_contradiction_evidence_pair_metrics_require_both_expected_segments`
- `test_evaluation_includes_contradiction_evidence_pair_scores`

These are concrete source-discovered test candidates, not yet formal traceability mappings, because P3-13/P3-14 currently have zero scenario catalogue rows. The tests are included in API run #51968998091 (Pytest 990 passed). They validate evidence-contract handling and evaluation metric behavior; they do **not** demonstrate model detection precision/recall on a reviewed, adjudicated meeting corpus. That quality gate remains open.

No changes were made to the canonical traceability CSV or feature status register.
