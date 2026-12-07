# Branch cleanup register — 7 December 2026

Scope: all non-`main` branches currently listed in the six Meeting Intelligence repositories at the time of audit.

**Flag meaning**
- `YES — can delete`: the current branch head SHA matches the head SHA of a PR recorded as merged into `main`. The branch ref is no longer needed for the merged work.
- `NO — retain`: an open PR, unmerged/closed PR, or otherwise not confirmed merged into `main`.
- `REVIEW — do not delete`: a merged PR exists for the branch name, but the current branch head differs from the merged PR head; inspect the additional commits first.

This is a branch-cleanup eligibility register, not an instruction to delete branches. No branches were deleted as part of this audit. A merged PR alone is not enough where the current branch head has moved since that PR.

| Repository | Non-main branch | Current head | PR evidence | Already merged into main / can delete? |
|---|---|---:|---|---|
| meeting-intelligence | `docs/consolidate-and-refresh-2026-12-06` | `3bbe4f5` | #18 merged as `36a3882` | **YES — merged; can delete** |
| meeting-intelligence-android | `feature/m1-client-upload-idempotency` | `cae1be3` | #26 merged; head matches | **YES — can delete** |
| meeting-intelligence-android | `feature/p0-12-crash-recording-recovery` | `b93c482` | #31 merged; head matches | **YES — can delete** |
| meeting-intelligence-android | `feature/p1-16-android-note-timestamp-seek` | `9f3ee5f` | #30 merged; head matches | **YES — can delete** |
| meeting-intelligence-android | `feature/p1-35-mainactivity-refactor` | `3df947e` | #27 merged; head matches | **YES — can delete** |
| meeting-intelligence-android | `feature/p2-15-word-detail-tests` | `7c62d43` | #28 closed, not merged; main test suite independently confirms word timing/confidence, malformed rows, confidence clamping, speaker merging and millisecond formatting | **YES — can delete as redundant; do not merge** |
| meeting-intelligence-android | `feature/p2-35-local-only-and-six-feature-closure` | `d8030f5` | #25 merged; head matches | **YES — can delete** |
| meeting-intelligence-ios | `feature/m1-m2-session-recovery-hardening` | `a335b81` | #24 merged; head matches | **YES — can delete** |
| meeting-intelligence-ios | `feature/p2-29-notes-tone-language` | `2fb52ae` | #23 merged; head matches | **YES — can delete** |
| meeting-intelligence-ios | `feature/p6-08-ios-timezone-acceptance` | `d80b67a` | #25 merged; head matches | **YES — can delete** |
| meeting-intelligence-web | `feature/m1-client-upload-idempotency` | `fb6a6b3` | #32 merged; head matches | **YES — can delete** |
| meeting-intelligence-web | `feature/p1-16-web-note-timestamp-seek` | `606e511` | #34 merged as `5af6c3f` | **YES — merged; can delete** |
| meeting-intelligence-web | `feature/p2-29-notes-tone-language` | `092e452` | #31 merged; head matches | **YES — can delete** |
| meeting-intelligence-web | `feature/p6-08-browser-acceptance` | `a5efc90` | #33 merged as `202871b` | **YES — merged; can delete** |
| meeting-intelligence-api | `feature/m1-m2-upload-idempotency-hardening` | `c9b9de2` | #29 merged; head matches | **YES — can delete** |
| meeting-intelligence-api | `feature/m1-upload-lifecycle-cleanup` | `0e190ae` | #31 merged; head matches | **YES — can delete** |
| meeting-intelligence-api | `feature/m1-worker-resilience-upload-lifecycle` | `8c4fcf7` | #30 merged; head matches | **YES — can delete** |
| meeting-intelligence-api | `feature/p0-03-signed-upload-expiry-soak` | `ca8796e` | #7 merged; current head is an ancestor of API `main` (`6a20834`); 0 commits ahead, 44 behind | **YES — all branch commits already in main; can delete** |
| meeting-intelligence-api | `feature/p1-21-delete-meeting-acceptance` | `14deb3a` | #32 merged; head matches | **YES — can delete** |
| meeting-intelligence-api | `feature/p2-15-api-word-metadata-persistence` | `67a79e0` | #33 merged; head matches | **YES — can delete** |
| meeting-intelligence-api | `feature/p2-29-notes-tone-language` | `d32a966` | #28 merged; head matches | **YES — can delete** |
| meeting-intelligence-api | `feature/wave1-evaluation-harness-hardening` | `32c29f9` | #34 merged as `6a20834` | **YES — merged; can delete** |
| meeting-intelligence-local-agent | `feature/p2-15-word-level-timestamps` | `748c72c` | #1 merged; head matches | **YES — can delete** |

## Audit summary

| Classification | Count |
|---|---:|
| Confirmed merged; eligible for deletion | **22** |
| Redundant; safe to delete without merging | **1** |
| Not merged / open PR; retain | **0** |
| Merged PR exists but branch head moved; manual review | **0** |
| **Total feature/docs branches audited** | **23** |

Repository distribution: core 1, Android 6, iOS 3, Web 4, API 8, Local Agent 1. Updated after merging Core #18, Web #33, API #34 and Web #34 on 7 December 2026. The separate cleanup-register branch (`chore/branch-cleanup-register-2026-12-07`) remains open for this register PR and is intentionally excluded from the 23 feature/docs branches.

**Deletion rule:** delete only rows flagged `YES — can delete`. No `REVIEW` rows remain after the API P0-03 ancestry audit. Keep all `NO` rows until their PRs are merged or the work is explicitly abandoned.


## Follow-up merge assessment — 7 December 2026

This section records merge readiness separately from deletion eligibility. A branch is not marked deletable until its changes are in the target repository's `main` and the resulting main commit is verified.

| Repository | Branch | PR | Merge assessment | After merge |
|---|---|---:|---|---|
| meeting-intelligence | `docs/consolidate-and-refresh-2026-12-06` | #18 | **MERGED** — squash commit `36a3882b4af89139ceecc90a948f240940486f22`; PR verified closed/merged. PR reports validator passed; no separate CI run surfaced | **YES — can delete** after final main/branch cleanup check |
| meeting-intelligence-android | `feature/p2-15-word-detail-tests` | #28 | **REDUNDANT** — main test file verified directly; PR patch removes existing tests and adds no missing coverage | **YES — can delete as redundant; do not merge** |
| meeting-intelligence-web | `feature/p6-08-browser-acceptance` | #33 | **MERGED** — squash commit `202871b128a2b40e49a7bc792e0330e68999cb56`; PR verified closed/merged. Web lint/typecheck/build and Playwright acceptance green in run 47755431905 | **YES — can delete** after final main/branch cleanup check |
| meeting-intelligence-web | `feature/p1-16-web-note-timestamp-seek` | #34 | **MERGED** — squash commit `5af6c3f8376260f5677680c4fb4959198eea11db`; CI run 47760471048 passed both lint/typecheck/build and authenticated Playwright browser acceptance | **YES — can delete** |


| meeting-intelligence-api | `feature/p0-03-signed-upload-expiry-soak` | #7 | **AUDITED — no unique commits**. Branch head `ca8796e7` is an ancestor of current API `main` (`6a20834`); comparison reports 0 ahead / 44 behind. The workflow and soak script are present in `main`. PR #7 CI passed, but the dedicated two-hour soak is a `workflow_dispatch` workflow and no completed soak run was found in the commit-run evidence checked. | **YES — branch can be deleted; keep the soak acceptance outstanding and dispatch it from `main` separately** |

| meeting-intelligence-api | `feature/wave1-evaluation-harness-hardening` | #34 | **MERGED** — squash commit `6a20834ab77fef753b55a33ec4cecbef7f230495`; PR verified merged. Quality/tests, browser acceptance, Phase 0 security and P6 location jobs green in run 47753731178; separate two-hour P0-03 soak skipped | **YES — can delete**; keep the skipped P0-03 soak as a separate acceptance item |

**Important:** The API PR #34 does not claim the synthetic model-evaluation fixture is human-approved or that live Ollama evaluation is accepted. The skipped P0-03 soak is a separate acceptance item and must remain tracked independently.

Core #18, Web #33, API #34 and Web #34 are merged and verified. Android P2-15 is independently confirmed redundant. API P0-03's current branch head is an ancestor of API main, so its branch is also eligible for deletion. The Web #34 squash merge is `5af6c3f8376260f5677680c4fb4959198eea11db`; both quality gates and authenticated Playwright acceptance passed in run 47760471048. All 23 feature/docs branches are now eligible for deletion (22 merged, one redundant). The cleanup-register branch itself remains until PR #19 is merged. No branch deletion has been performed.


## Final live branch audit — 7 December 2026

Audited the live branch inventory and pull-request records across all six repositories. The live inventory contains 23 feature/documentation branches plus the separate cleanup-register branch.

| Repository | Live non-main branches | Feature/docs branches eligible for deletion |
|---|---:|---:|
| meeting-intelligence | 2 (1 docs + cleanup register) | 1 |
| meeting-intelligence-android | 6 | 6 |
| meeting-intelligence-ios | 3 | 3 |
| meeting-intelligence-web | 4 | 4 |
| meeting-intelligence-api | 8 | 8 |
| meeting-intelligence-local-agent | 1 | 1 |
| **Total** | **24** | **23** |

Final disposition of the 23 feature/documentation branches:
- **21** branches have current branch heads matching the head SHA of their merged PR.
- **1** branch, API `feature/p0-03-signed-upload-expiry-soak`, is not the same SHA as the historical PR #7 head, but its current head is an ancestor of current API main: 0 commits ahead / 44 behind. It has no unique commits.
- **1** branch, Android `feature/p2-15-word-detail-tests`, has one unique commit and PR #28 was closed unmerged. Direct comparison of its patch with the current main test file confirms it removes existing coverage and does not add missing coverage; it is redundant and safe to delete without merging.
- **0** feature/documentation branches remain open for merge or require additional branch-head review.

The apparent ahead/diverged counts reported by GitHub compare for squash-merged branches (including Core #18, Web #33 and API #34) are commit-graph differences, not unmerged code. For these branches, the live branch head matches the closed-and-merged PR head, and the corresponding squash merge commit is on main. Do not interpret those graph counts alone as unique unmerged changes.

The separate `chore/branch-cleanup-register-2026-12-07` branch is **not** eligible yet: PR #19 remains open. Keep it until PR #19 is merged and its merge is verified.

Main-branch CI caveats are tracked separately from branch cleanup: Web post-merge run #47761927745 was still in progress at the last check; Android run #47734850336 had build/unit/lint checks green but emulator acceptance queued. API P0-03 two-hour soak remains a separate outstanding acceptance; its branch can still be deleted because its commits are already contained in main.

**Final audit result:** all 23 feature/documentation branches are approved for deletion eligibility; the cleanup-register branch is the only non-main branch to retain for now. **No branch refs were deleted.**
