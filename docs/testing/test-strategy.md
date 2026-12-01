# Test strategy

## Principles

- Treat the 590-scenario CSV as the row-level automation traceability source imported from Android test branch `test/android-phase-wise-feature-coverage`.
- Keep scenario automation status separate from execution status.
- Keep feature implementation status separate from acceptance/verification status.
- A mapped test method is evidence of automation coverage, not evidence that the latest branch head passed.
- Prefer deterministic unit/contract tests for business rules, API integration tests for service boundaries, database/RLS acceptance tests for isolation and migrations, and emulator/device tests for platform lifecycle and hardware behavior.
- Do not classify a scenario as non-automatable merely because it is currently missing an environment, device, account or test harness.

## Scenario automation states

| State | Meaning |
|---|---|
| `AUTOMATED` | A matching executable test is mapped to the scenario. Execution is tracked separately. |
| `BEING_AUTOMATED` | Partial/helper coverage exists, but the complete scenario-level test is not yet in place. |
| `NOT_AUTOMATED` | No sufficient executable mapping is recorded. |
| `CANNOT_BE_AUTOMATED` | Feasibility review has established that automation is not practical; record the reason and human validation alternative. |

## Execution status

Execution status must identify the actual run or explicitly say `NOT_RUN`, `PENDING`, or equivalent. A test can be Automated and still be Not Run or Failed. A CI pass on one branch/commit does not establish a pass on another branch/commit.

For every claimed pass, record:
- Repository and branch
- Commit SHA
- Workflow/run URL or database acceptance run reference
- Test file and method (where applicable)
- Execution timestamp
- Result and any skipped tests/environment caveats

## Test layers

1. Static checks: lint, formatting, type checking, API schema and manifest/config validation.
2. Unit tests: deterministic domain logic, parsers, state transitions and transformations.
3. Contract tests: request/response schema, auth headers, error envelopes and idempotency.
4. API integration tests: authenticated flows and durable job lifecycle.
5. Database acceptance: migrations, constraints, RLS, ownership isolation, retention and deletion behavior against a disposable/non-production database.
6. Client UI tests: navigation, state rendering, validation and accessibility.
7. Emulator/simulator tests: runtime permissions, lifecycle, upload/retry, playback and platform-specific behavior.
8. Physical-device acceptance: microphone, background recording, interruptions, storage, network changes, performance and hardware-specific behavior.
9. Cross-client E2E: one account and data set exercised consistently across Android, iOS, Web and API.
10. AI quality evaluation: golden meetings, language-specific benchmarks, evidence grounding, citation precision, abstention, diarization and factuality.

## Required safeguards

- Use synthetic or consent-cleared audio in tests.
- Never run destructive acceptance against production data.
- Keep secrets in CI secrets or private local configuration.
- No deployment is implied by CI build/test success.
- No Vercel deployment is part of this project workflow.
