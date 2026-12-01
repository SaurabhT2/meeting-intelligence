# Acceptance criteria and definition of done

A roadmap feature is not complete merely because code exists.

## Feature-level definition of done

A feature may be marked **Implemented** when the intended implementation is present in the relevant codebase. It may be marked **Accepted** only when all applicable conditions are met:

1. Requirements and expected behavior are traceable to a stable feature ID.
2. The owning platform implementation exists.
3. Required API and database contracts are integrated.
4. Security, privacy, ownership and consent boundaries are tested.
5. Unit/contract/integration tests pass on the relevant commit.
6. UI behavior is validated on supported clients.
7. Device/simulator acceptance is complete where hardware or OS lifecycle is involved.
8. Cross-client behavior is verified where shared workflows are claimed.
9. Known limitations and deferred scope are explicit.
10. Documentation and tracker evidence point to the exact commit and run.

## Status separation

- **Implementation status:** Implemented, Partial, Pending, Deferred, Unverified, Not implemented.
- **Verification status:** Not run, In progress, Passed, Failed, Blocked, Skipped.
- **Release status:** Draft, Internal, Candidate, Released. A CI pass alone does not imply release.

## Phase exit

Each phase must satisfy the exit criteria in the [Combined Product Plan](../product/combined-product-plan-v3.md), update the feature inventory, attach test evidence and record unresolved exceptions. Do not promote a phase to complete while mandatory acceptance gates remain open.

## Cross-platform acceptance

For shared capabilities, test Android, iOS, Web and API independently and then verify the integrated flow. Missing platform evidence remains visible as Partial or Unverified; do not infer parity from one client.
