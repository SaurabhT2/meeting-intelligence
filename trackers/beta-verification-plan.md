# Meeting Intelligence — Beta Verification Plan

**Purpose:** verify the existing product; do not add product features during this phase.
**Scope:** Core beta (95 of 173 features), across Android, iOS, Web, API/Supabase and Windows Local Agent.
**Sources of truth:** [Product Status Register](product-status-register.md) for feature status; [Test Traceability](test-traceability.csv) for scenario-level evidence. This file is the short execution plan, not another status register.

## Current baseline

- 173 canonical features: 95 Core beta; 78 extended/optional.
- Core implementation: 87 implemented, 5 partial, 3 pending.
- Core verification: 2 verified, 80 partially verified, 13 not verified.
- Scenario catalogue: 590 unique rows; 174 current-main test paths linked, 19 stale mappings to repair, 397 without a current-main mapping.
- 86 features have at least one current-main mapped path; 87 do not.
- These are traceability counts, not pass rates. A file path or green build does not prove full feature acceptance.

## Platform evidence checked

| Platform | Current-main evidence | What it proves | Remaining gap |
|---|---|---|---|
| Android | Unit/instrumentation tests; [main CI run](https://github.com/SaurabhT2/meeting-intelligence-android/actions/runs/47831224120) passed | Mapped test methods execute in CI | Device-level microphone, background capture, upload recovery and full scenario acceptance |
| API/Supabase | Pytest, repository/worker tests and database acceptance; [main CI run #621](https://github.com/SaurabhT2/meeting-intelligence-api/actions/runs/48032904192) passed | Backend contracts and selected data/worker paths | Unmapped scenarios, RLS/security and end-to-end workflow coverage |
| Web | 5 Playwright spec files; latest main CI run #205 passed | Authenticated browser flows cover memory, priorities, decision dashboard, commitments, Google OAuth and location surfaces | Some cases are environment-gated/skipped; exact feature-scenario links are being recorded; remaining feature areas still need scenario-level mapping before verification promotion |
| iOS | Latest main CI run #188 passed: Swift parse, plist/security/Phase 6 checks, DST formatter test and simulator build | Static/security checks, a focused formatter test and build | No XCTest suite; no broad UI, recording, audio, permissions or lifecycle acceptance |
| Windows Local Agent | 12 Python test files; 114 tests passed in the latest main CI run #111 | Worker, live-chunk, queue, transcription, diarization, config and resource logic | No real Windows host/audio/GPU acceptance; selected scenario-level links are recorded; broader feature-level mapping and real-host acceptance remain |

CI references:
- [Web run #205](https://github.com/SaurabhT2/meeting-intelligence-web/actions/runs/47978536276)
- [iOS run #188](https://github.com/SaurabhT2/meeting-intelligence-ios/actions/runs/47831252969)
- [Windows Local Agent run #111](https://github.com/SaurabhT2/meeting-intelligence-local-agent/actions/runs/47796251272)

## Execution order

1. **Autonomous CI first:** run and reconcile current-main Android, API, Web and Local Agent tests; attach exact commit SHA and run ID.
2. **Repair traceability:** map Web and Local Agent tests only where the test assertion directly covers a canonical scenario. Keep iOS build/static checks separate from feature acceptance. Do not infer XCTest coverage.
3. **Core P0/P1 gaps:** prioritise live transcription/chunk processing, recording lifecycle and recovery, authentication/owner isolation, data retention and workspace commitments.
4. **Environment gates:** run emulator/device tests for microphone, background capture, permissions and upload; run Windows hardware checks for audio/GPU; run golden-set quality checks for transcription/diarization.
5. **Human gates:** review transcription quality, privacy/security behaviour and product acceptance. Mark a feature Verified only when all required evidence exists.

## Rules

- No product-code changes in this audit/verification pass.
- Do not change implementation or verification percentages based only on test-file existence, CI build success or a related-but-not-equivalent assertion.
- Keep stale mappings visible until the exact test path and method are repaired.
- Do not add a new tracker for each platform. Update the existing Product Status Register and Test Traceability CSV only.
- PR remains draft; do not merge without approval.

## Test asset mapping review

These are reviewed test assets on each repository's current `main`. The feature labels below describe what the assertions exercise; they are not a claim that every related feature scenario is covered.

### Web — Playwright

| Test file | Feature areas directly exercised |
|---|---|
| `e2e/access-control.spec.ts` | Unauthenticated access boundaries for Executive Memory and Commitment Ledger |
| `e2e/phase4-authenticated.spec.ts` | Executive Memory/retention, strategic priorities, pending-decision dashboard, decision-conflict review, cross-meeting risks, escalation suggestions, promise-to-delivery analytics, meeting search, notes templates, Commitment Ledger and owner isolation |
| `e2e/phase5-commitment-carry-forward.spec.ts` | Commitment carry-forward discovery and explicit approval |
| `e2e/phase5-google-workspace.spec.ts` | Google OAuth initiation and connected-account display without exposing credentials |
| `e2e/phase6-location.spec.ts` | Explicit saved-venue application, map handoff disclosure, conference/offsite briefing and event-time-zone grouping |

CI run #205 includes the Web quality and browser-acceptance jobs. Some tests are intentionally conditional on the local isolated Supabase fixture; the workflow's green result must not be read as proof that every optional or skipped branch ran.

### Windows Local Agent — pytest

| Test file | Feature areas directly exercised |
|---|---|
| `tests/test_api_adapter.py` | API queue claim/heartbeat/completion and signed-URL storage download |
| `tests/test_live_chunks.py` | Live-chunk inference, time offsets, silence/blank handling, prompt context, retryability and queue-worker cycle |
| `tests/test_queue_worker.py`, `tests/test_loop.py` | Lease renewal/loss, retry resilience, queue fairness and GPU admission |
| `tests/test_processors.py`, `tests/test_transcription_utils.py` | Audio validation, transcription context/timestamps, formatting and diarization labeling |
| `tests/test_diarization.py` | Audio loading, diarization and preflight requirements |
| `tests/test_config.py`, `tests/test_preflight.py`, `tests/test_resources.py`, `tests/test_end_to_end.py` | Configuration, model/runtime readiness, GPU telemetry and worker composition |

CI run #111 executes pytest and Ruff. It does not validate a real Windows installation, microphone capture, GPU driver compatibility or end-to-end audio hardware.

### iOS — no XCTest mapping

The repository has no XCTest target or test files. The current CI run executes Swift parsing, plist/security/Phase 6 validation, a standalone event-time/DST formatter test and a simulator build. Keep these as build/static/contract evidence only; do not map them as full iOS feature acceptance.

### Traceability promotion rule

Only promote a test into `test-traceability.csv` when a specific existing scenario is genuinely asserted by the test method. Similar feature names, shared screens or broad integration tests are not sufficient. The reviewed asset inventory above is a mapping aid; feature verification percentages remain unchanged.
