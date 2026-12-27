# Meeting Intelligence — Traceability Remediation Proposal

**Date:** 26 December 2026  
**Purpose:** Correct demonstrably mismatched scenario-to-feature associations and close missing scenario catalogues.  
**Scope:** Proposal only. The canonical `main` branch `trackers/test-traceability.csv` and `trackers/product-status-register.md` are unchanged. Do not merge or apply the proposed rows without review.

## Evidence basis

The following current-main API files were inspected by source and test-method name. Fresh API CI run [#51967458745](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/51967458745) passed Ruff, formatting and Pytest, and its isolated Supabase Phase 0 and Phase 6 acceptance jobs passed. Fresh Web CI run [#51967463719](https://github.com/SaurabhT2/meeting-intelligence-web/actions/runs/51967463719) passed authenticated Playwright acceptance. A passing suite proves execution of the suite, not automatic correctness of every proposed feature mapping.

| Feature | Current-main source/test evidence | Mapping conclusion |
|---|---|---|
| P5-14 Email integration | API `tests/test_workflow_worker.py`: `test_worker_executes_approved_gmail_action`, `test_worker_reconciles_correlated_gmail_bounce_notice`; API `tests/test_google_workspace.py`; Web `e2e/phase5-google-workspace.spec.ts` | Replace tool-permission scenarios with Gmail OAuth/approval/send/tracking/bounce scenarios. Provider live-account acceptance remains a separate gate. |
| P5-20 Webhooks and external API | API `tests/test_workflow_webhook_https_receiver.py`: `test_worker_delivers_signed_webhook_over_verified_https_and_receiver_deduplicates`, `test_webhook_target_rejects_mixed_public_and_private_dns_answers`, `test_webhook_failure_classifies_retry_and_does_not_follow_redirects`; API `tests/test_workflow_worker.py`: `test_worker_sends_hmac_signed_webhook` | Replace approval-policy-version scenarios with webhook target validation, HMAC, deduplication, retry and redirect/DNS safety. Secret rotation and real customer endpoint acceptance remain separate. |
| P5-21 MCP server | API `app/api/mcp.py` implements authenticated JSON-RPC `initialize`, `notifications/initialized`, `tools/list`, `tools/call`. Draft test-only PR [#137](https://github.com/SaurabhT2/meeting-intelligence-api/pull/137) adds `tests/test_mcp_api.py`; corrected run [#51968998091](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/51968998091) passed 990 Pytest tests plus Ruff/format and isolated Supabase Phase 0/6 acceptance. Tests cover auth, initialization, tool schemas, owner scoping, query validation, grounded/idempotent proposals and approval gating. PR remains draft/unmerged; no external MCP client conformance or production deployment validation. | Replace quota scenario with protocol and authorization scenarios. Dedicated test candidates now pass on the PR branch, but are not current-main evidence and must not be marked automated in the canonical traceability register until reviewed/merged and rerun on main. |
| P6-08 Location-aware briefing and conference/offsite mode | API `tests/test_location_context.py`: event-day listing, event timezone grouping, outside-window/undated meeting flags, deduplication, owner/consent filtering, DST transitions, event attach/move/delete; API `tests/test_locations.py`: explicitly associated context and empty briefing behavior; Web `e2e/phase6-location.spec.ts` | Replace history-deletion scenarios with event briefing, timezone, attachment and privacy-filtering scenarios. Fresh API P6 and Web browser acceptance passed. Full cross-client attach/move/detach/delete remains open. |
| P6-10 Export and delete location metadata independently | API `tests/test_location_context.py::test_export_and_delete_all_cover_new_data`; API `tests/test_locations.py::test_delete_all_location_data_is_owner_scoped_and_leaves_meetings_untouched`, `test_delete_snapshot_is_scoped_to_owner_and_snapshot_id`; API routes `GET /locations/export`, `DELETE /locations/snapshots/{snapshot_id}`, `DELETE /locations`; Web location E2E | Replace release governance/OS permission scenarios with export scope, owner isolation, independent deletion and preservation of meetings/non-location content. Cross-client authenticated acceptance remains required. |
| P3-13 Detect unanswered questions | API `tests/test_meeting_qa.py::test_structured_unanswered_questions_and_contradictions_require_valid_evidence_ids` validates unanswered-question evidence against known IDs; `test_structured_evidence_is_empty_when_model_omits_or_malforms_fields` rejects malformed structures. The evaluation suite has generic category/citation metrics but no dedicated unanswered-question benchmark. | Add missing scenario rows; use method-level mappings only where the exact assertions match. Adjudicated precision/recall evaluation remains open. |
| P3-14 Contradiction detection | API `tests/test_meeting_qa.py::test_structured_unanswered_questions_and_contradictions_require_valid_evidence_ids` requires two distinct valid evidence IDs for contradiction findings; `test_structured_evidence_is_empty_when_model_omits_or_malforms_fields` rejects one-sided/malformed contradiction evidence. `tests/test_meeting_assistant_evaluation.py::test_contradiction_evidence_pair_metrics_require_both_expected_segments` and `test_evaluation_includes_contradiction_evidence_pair_scores` exercise pair-scoring metrics; no adjudicated benchmark run was found. | Add missing scenario rows; no current adjudicated contradiction benchmark/run found. |

## Proposed replacement scenario catalogue

The case IDs below retain the existing feature prefixes and suffixes where an existing row is being corrected. New P3-13/P3-14 IDs are proposed and must be checked for uniqueness before insertion. Assertion-level inspection confirms the P3 test methods exercise structured evidence validation using mocked model responses. They do not validate that the model correctly detects unanswered questions or contradictions in real meeting content; the detection benchmark remains a separate unclosed acceptance gate.

### P5-14 — Email integration

| Case ID | Proposed scenario | Expected result | Candidate test evidence | Current evidence state |
|---|---|---|---|---|
| AND-P5-14-001 | Execute an approved Gmail send action for the owning account | Sends through the owner's Gmail credentials; records provider message ID and delivery tracking; unapproved actions never send | `tests/test_workflow_worker.py::test_worker_executes_approved_gmail_action` | Candidate method exists; fresh API Pytest passed |
| AND-P5-14-101 | Reconcile a correlated Gmail bounce notice | Correlates bounce metadata to the original tracked message and advances sync cursor without reading message body | `tests/test_workflow_worker.py::test_worker_reconciles_correlated_gmail_bounce_notice` | Candidate method exists; fresh API Pytest passed |

The prior permission-policy cases should be reassigned to the actual approval/authorization feature only after identifying its canonical feature ID. Do not silently drop them.

### P5-20 — Webhooks and external API

| Case ID | Proposed scenario | Expected result | Candidate test evidence | Current evidence state |
|---|---|---|---|---|
| AND-P5-20-001 | Deliver a webhook to a verified public HTTPS receiver | HMAC signature is present and valid; receiver deduplicates repeat delivery | `tests/test_workflow_webhook_https_receiver.py::test_worker_delivers_signed_webhook_over_verified_https_and_receiver_deduplicates`; `tests/test_workflow_worker.py::test_worker_sends_hmac_signed_webhook` | Candidate methods exist; fresh API Pytest passed |
| AND-P5-20-101 | Reject unsafe webhook targets and unsafe redirects | Rejects mixed public/private DNS answers, non-HTTPS/local targets and redirects; classifies retryable delivery failures safely | `tests/test_workflow_webhook_https_receiver.py::test_webhook_target_rejects_mixed_public_and_private_dns_answers`; `test_webhook_failure_classifies_retry_and_does_not_follow_redirects`; `tests/test_workflow_worker.py::test_webhook_target_rejects_non_https_and_local_hosts` | Candidate methods exist; fresh API Pytest passed |

Approval-policy versioning cases must be reassigned to the correct approval feature, not counted as webhook coverage.

### P5-21 — MCP server

| Case ID | Proposed scenario | Expected result | Candidate test evidence | Current evidence state |
|---|---|---|---|---|
| AND-P5-21-001 | MCP client initializes and negotiates the supported protocol version/capabilities | JSON-RPC response contains the supported protocol version, server identity and tools capability | New dedicated MCP protocol test required | NOT AUTOMATED |
| AND-P5-21-002 | Authenticated MCP client lists and invokes only declared tools | `tools/list` exposes declared schemas; `tools/call` dispatches only known tools and rejects unknown methods/tools | New dedicated MCP protocol test required | NOT AUTOMATED |
| AND-P5-21-003 | MCP caller proposes a workflow action without bypassing approval | Evidence and idempotency key are mandatory; response is pending approval; no external side effect executes before approval | New dedicated MCP authorization/approval test required | NOT AUTOMATED |
| AND-P5-21-004 | MCP request is unauthenticated, malformed or attempts cross-owner access | Authentication/schema validation rejects the request; owner context comes only from authenticated identity | New dedicated security/conformance test required | NOT AUTOMATED |

The existing quota-exhaustion scenario is not MCP protocol coverage. Reassign it only if the canonical quota feature is identified; otherwise retain it as an unassigned requirement pending product-owner review. PR #137's dedicated test candidates passed in run #51968998091 (990 passed, 3 warnings; Ruff and formatting passed; isolated Supabase Phase 0/6 acceptance passed). Because the PR is still draft and unmerged, these are branch-level candidate tests—not current-main traceability evidence. API browser acceptance was skipped by PR trigger conditions; external MCP SDK/client interoperability and production behavior remain untested.

### P6-08 — Location-aware briefing and conference/offsite mode

| Case ID | Proposed scenario | Expected result | Candidate test evidence | Current evidence state |
|---|---|---|---|---|
| AND-P6-08-001 | Generate a conference/offsite briefing across the event's full date window | Every event day is represented, including days without meetings; meetings are grouped in the event timezone | `tests/test_location_context.py::test_event_briefing_lists_every_event_day_even_without_meetings`; `test_event_briefing_groups_by_event_timezone_not_utc` | Candidate methods exist; fresh API Phase 6 and Web Playwright acceptance passed |
| AND-P6-08-101 | Attach, move and detach meetings from an event; generate briefing | Only explicitly attached, owner-authorized meetings appear; moving updates membership; deleted event does not delete meetings | `tests/test_location_context.py::test_event_briefing_is_owner_scoped_and_consent_filtered`; `test_event_briefing_dedupes_snapshots_and_counts_entities_across_meetings`; event attach/delete tests | Candidate methods exist; cross-client acceptance remains |
| AND-P6-08-102 | Handle event timezone boundaries and meetings outside/without event dates | Correctly flags outside-window and undated meetings; handles DST spring-forward and fall-back without dropping/duplicating meetings | `tests/test_location_context.py::test_event_briefing_flags_outside_window_and_undated_meetings`; DST tests | Candidate methods exist; fresh API Pytest passed |

The old deletion/retention scenarios belong to location-data deletion/retention, not briefing. Preserve them for reassignment after canonical feature ownership is confirmed.

### P6-10 — Export and delete location metadata independently

| Case ID | Proposed scenario | Expected result | Candidate test evidence | Current evidence state |
|---|---|---|---|---|
| AND-P6-10-001 | Export all location metadata for the authenticated owner | Export includes the owner's snapshots, associations, preferences, venues and events; excludes other owners' data | `tests/test_location_context.py::test_export_and_delete_all_cover_new_data`; route-level export test to be confirmed | Candidate repository method exists; fresh API Pytest passed |
| AND-P6-10-101 | Delete all location metadata independently | Deletes location associations, snapshots, consents, events, preferences, event links and venues; preserves source meetings | `tests/test_locations.py::test_delete_all_location_data_is_owner_scoped_and_leaves_meetings_untouched`; `tests/test_location_context.py::test_export_and_delete_all_cover_new_data` | Candidate methods exist; fresh API Pytest passed |
| AND-P6-10-102 | Delete one location snapshot or one meeting's location data | Deletes only the authenticated owner's selected location record(s); does not delete meeting/audio/transcript/notes/commitments | `tests/test_locations.py::test_delete_snapshot_is_scoped_to_owner_and_snapshot_id`; `tests/test_locations.py::test_delete_all_location_data_is_owner_scoped_and_leaves_meetings_untouched` | Candidate methods exist; full cross-domain preservation acceptance remains |

The prior release-flag, OS permission, sampling-frequency and TalkBack cases are not export/delete scenarios. Reassign them to the appropriate location capture/privacy/accessibility features after canonical feature ownership is confirmed.

### P3-13 — Detect unanswered questions (new catalogue rows)

| Proposed case ID | Scenario | Expected result | Candidate test evidence | Current evidence state |
|---|---|---|---|---|
| AND-P3-13-001 | Identify a question raised in a meeting that receives no evidenced answer | Finding is classified as unanswered and cites known source evidence | `tests/test_meeting_qa.py::test_structured_unanswered_questions_and_contradictions_require_valid_evidence_ids` (shared test; exact unanswered evidence assertions) | Candidate method; exact assertion-to-case match to verify |
| AND-P3-13-002 | Reject unanswered-question findings with unknown or malformed evidence references | Invalid evidence IDs/fields are rejected; no unsupported finding is presented as grounded | `tests/test_meeting_qa.py::test_structured_evidence_is_empty_when_model_omits_or_malforms_fields` | Candidate method; exact assertion-to-case match to verify |
| AND-P3-13-003 | Evaluate unanswered-question detection on an adjudicated corpus | Precision/recall and false-positive/false-negative examples are reported by category | Generic category/citation evaluation tests | No dedicated unanswered-question precision/recall metric or reviewed corpus run found |

### P3-14 — Contradiction detection (new catalogue rows)

| Proposed case ID | Scenario | Expected result | Candidate test evidence | Current evidence state |
|---|---|---|---|---|
| AND-P3-14-001 | Detect two claims that conflict across meeting evidence | Contradiction cites at least two distinct known evidence IDs and identifies both source claims | `tests/test_meeting_qa.py::test_structured_unanswered_questions_and_contradictions_require_valid_evidence_ids` (shared test; exact contradiction evidence assertions) | Candidate method; exact assertion-to-case match to verify |
| AND-P3-14-002 | Reject contradiction findings with missing, duplicate or unknown evidence references | Finding is rejected or withheld unless two distinct valid evidence references exist | `tests/test_meeting_qa.py::test_structured_evidence_is_empty_when_model_omits_or_malforms_fields` | Candidate method; exact assertion-to-case match to verify |
| AND-P3-14-003 | Evaluate contradiction detection on an adjudicated multi-meeting corpus | Evidence-pair precision/recall/F1 and reviewed false positives/negatives are reported | `tests/test_meeting_assistant_evaluation.py::test_contradiction_evidence_pair_metrics_require_both_expected_segments`; `test_evaluation_includes_contradiction_evidence_pair_scores` | Metric tests exist; no reviewed adjudicated corpus run found |

## Assertion-level review — transcription, vocabulary and speaker UX

| Feature / scenario | Inspected assertion | Traceability conclusion |
|---|---|---|
| P1-32 / AND-P1-32-001 — speakers unavailable message | Android `SpeakersUnavailableNoticeTest.noticeShownWhenLinesHaveNoSpeakers` asserts the exact `SPEAKERS_UNAVAILABLE_MESSAGE` when transcript turns have no speaker IDs. `noNoticeForEmptyTranscript` verifies empty transcript does not show it. | Exact functional unit-test mapping for the no-speaker notice. Android PR CI run [#51967677143](https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/51967677143) passed hosted unit tests, lint, APK assembly and alignment. Does not replace emulator/UI rendering acceptance. |
| P1-05 / AND-P1-05-001..008, AND-P1-05-101..102 — on-device ASR | Local Agent `test_processors.py`, `test_preflight.py`, and API `test_whisper_cpp_provider.py` validate server/local-worker Whisper.cpp CLI invocation, initial prompt, local binary/model preflight, language flag, JSON normalization and missing-model failure. They do not exercise Android model download/resume/checksum, on-device inference, cancellation, memory/ANR, repeated-run isolation, consented fallback, or model-version metadata. | These are adjacent local-worker/server ASR tests, not tests of the Android on-device feature described by these scenarios. Do not map them to P1-05. Keep all P1-05 scenario rows without a matching test mapping until Android on-device-specific tests exist. |
| P2-11 / AND-P2-11-001..003, AND-P2-11-101 — custom vocabulary | Local Agent `test_transcription_passes_the_job_initial_prompt_to_whisper` proves a pre-existing job `initial_prompt` reaches the Whisper engine. API `test_meeting_intelligence_preferences.py` only tests authentication, owner-scoped auto-generate/template preferences; it has no vocabulary field or assertions. | The initial-prompt test does not prove user-managed vocabulary CRUD, removal, sanitization/size limits, or duplicate normalization. No exact scenario mapping. |
| P2-12 / AND-P2-12-001..002, AND-P2-12-101 — language-specific model selection | API `test_whisper_cpp_provider_passes_explicit_language_and_prompt` proves an explicit language code is passed to the CLI. Other provider tests validate local provider normalization and missing model configuration. | Explicit transcription language is not selected language-specific model identifier or unavailable-model UI behavior. No exact scenario mapping. Translation preservation (names/dates/product IDs) is also not covered by these tests. |
| P2-13 / AND-P2-13-002 — alternative ASR adapter output normalization | API `test_whisper_cpp_provider_runs_locally_and_normalizes_json` asserts provider JSON is normalized to stable language, probability, segments, timestamps, words and text fields. Local Agent `test_whisper_cpp_processor_parses_local_cli_json_and_preserves_job_context` asserts normalized job output and context. | Exact candidate mapping for the schema-normalization scenario, limited to the Whisper.cpp adapter. It does not test a primary adapter failure or policy-controlled fallback (AND-P2-13-001). API suite passed in run [#51968998091](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/51968998091); Local Agent suite passed in [#51967468228](https://github.com/SaurabhT2/meeting-intelligence-local-agent/actions/runs/51967468228). |
| P2-15 / AND-P2-15-001 — word timestamps | Local Agent `test_transcription_requests_and_preserves_word_timestamps` asserts word timestamp extraction, ordering for valid words, and omission of a word with a missing start. API/Local Agent diarization tests assert word timing/confidence survives speaker alignment. | Partial assertion match for timestamp extraction/preservation only. No explicit assertion that every word is within media duration or a general monotonicity invariant across malformed/edge-case input. Keep scenario as partial candidate, not fully automated. |
| P2-15 / AND-P2-15-002 — confidence not presented as certainty | Tests preserve numeric word probability/confidence in backend structures. | No UI/API test establishes that low-confidence words are not presented as certainty. No mapping. |

## Additional no-path feature reassessment

| Feature | Current-main evidence | Audit conclusion |
|---|---|---|
| P0-21 Parity scorecard baseline | Central `tools/tracker-validation/test_recalculate_parity_scorecard.py` contains eight unit tests covering approved dimension weights, balanced three-client calculation, critical-P0 security override, N/A handling, missing client rows, inventory/title drift, blank scores and rationale requirements. Existing workflow `.github/workflows/parity-calculator.yml` compiles the validation tools and runs the unittest suite. Fresh PR-triggered run [#52068372384](https://github.com/SaurabhT2/meeting-intelligence/actions/runs/52068372384) passed both compile and unit-test steps. | Source-discovered test candidate is now CI-confirmed on current-main code. This validates calculator behavior, not the truth or completeness of parity inputs; evidence review for actual scores remains separate. The audit inventory's no-formal-mapping classification remains accurate until scenario rows are explicitly mapped. |
| P1-35 Split MainActivity into per-screen files | Current-main `MainActivity.kt` now contains authentication/session lifecycle and delegates rendering to `LoadingScreen`, `SignInScreenView` and `MeetingWorkspaceScreen`. The same source package contains dedicated screen files including `SignInScreen.kt`, `OverviewScreen.kt`, `HistoryScreen.kt`, `TranscribeScreen.kt`, `AskMeetingsScreen.kt` and `WorkspaceRootScreen.kt`. Fresh Android PR CI [#51967677143](https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/51967677143) passed unit tests, lint, APK assembly and alignment. | Structural implementation is visible and the Android build passes, but no dedicated architecture/refactor test path was found. Do not invent a functional scenario mapping or claim behavioral acceptance from a build. A focused source-structure assertion is optional if this refactor must remain regression-enforced. |

## Required follow-up before canonical CSV changes

1. Confirm the canonical destination feature IDs for the displaced tool-permission, approval-policy-versioning, quota, location-history deletion, release-governance, OS-permission and accessibility scenarios. Preserve every displaced requirement; do not delete it.
2. Confirm that each proposed case ID is unique across all 590 current records.
3. For P5-21, add dedicated MCP protocol, schema, authentication, owner-isolation and approval-boundary tests before changing its rows from NOT_AUTOMATED.
4. Inspect exact test assertions for P3-13/P3-14 and split tests where one combined test currently covers multiple behaviors.
5. Update the audit CSV's candidate-method mapping only after each scenario's expected result is demonstrably asserted by the named test.
6. Keep the product status register's implementation and verification statuses unchanged. This remediation changes traceability, not feature acceptance.

## Current decision

This proposal is grounded in current-main source and assertion-level test inspection. P5-14, P5-20, P6-08 and P6-10 have candidate tests that ran in fresh passing API/Web CI. P5-21 now has a dedicated test suite on draft PR #137, with 990 Pytest tests and isolated Phase 0/6 acceptance passing on that branch; it is not merged to main, so canonical traceability remains unchanged. P3-13/P3-14 evidence-contract mappings are now assertion-checked, but no model detection-quality benchmark has been run on an adjudicated corpus. No canonical feature status or scenario row has been changed.
