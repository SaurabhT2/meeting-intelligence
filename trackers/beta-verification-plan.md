# Meeting Intelligence — Beta Verification Plan

**Purpose:** verify the existing product; do not add product features during this phase.
**Scope:** Core beta (95 of 173 features), across Android, iOS, Web, API/Supabase and Windows Local Agent.
**Sources of truth:** [Product Status Register](product-status-register.md) for feature status; [Test Traceability](test-traceability.csv) for scenario-level evidence. This file is the short execution plan, not another status register.

## Current baseline

- 173 canonical features: 95 Core beta; 78 extended/optional.
- Core implementation: 87 implemented, 5 partial, 3 pending.
- Core verification: 2 verified, 80 partially verified, 13 not verified.
- Scenario catalogue: 590 unique rows; 173 current-main test paths linked, 19 stale mappings to repair, 398 without a current-main mapping.
- 86 features have at least one current-main mapped path; 87 do not.
- These are traceability counts, not pass rates. A file path or green build does not prove full feature acceptance.

## Platform evidence checked

| Platform | Current-main evidence | What it proves | Remaining gap |
|---|---|---|---|
| Android | Unit/instrumentation tests and passing CI run previously reconciled in the traceability register | Mapped test methods execute in CI | Device-level microphone, background capture, upload recovery and full scenario acceptance |
| API/Supabase | Pytest, repository/worker tests and database acceptance; passing CI evidence already linked | Backend contracts and selected data/worker paths | Unmapped scenarios, RLS/security and end-to-end workflow coverage |
| Web | 5 Playwright spec files; latest main CI run #205 passed | Authenticated browser flows cover memory, priorities, decision dashboard, commitments, Google OAuth and location surfaces | Some cases are environment-gated/skipped; feature-level scenario links need to be recorded before verification promotion |
| iOS | Latest main CI run #188 passed: Swift parse, plist/security/Phase 6 checks, DST formatter test and simulator build | Static/security checks, a focused formatter test and build | No XCTest suite; no broad UI, recording, audio, permissions or lifecycle acceptance |
| Windows Local Agent | 12 Python test files; latest main CI run #111 passed | Worker, live-chunk, queue, transcription, diarization, config and resource logic | No real Windows host/audio/GPU acceptance; tests are not yet linked feature-by-feature |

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
