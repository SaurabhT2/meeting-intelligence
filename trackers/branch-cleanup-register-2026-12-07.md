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
| meeting-intelligence-web | `feature/p1-16-web-note-timestamp-seek` | `f415372` | #34 open | **NO — retain; PR open** |
| meeting-intelligence-web | `feature/p2-29-notes-tone-language` | `092e452` | #31 merged; head matches | **YES — can delete** |
| meeting-intelligence-web | `feature/p6-08-browser-acceptance` | `a5efc90` | #33 merged as `202871b` | **YES — merged; can delete** |
| meeting-intelligence-api | `feature/m1-m2-upload-idempotency-hardening` | `c9b9de2` | #29 merged; head matches | **YES — can delete** |
| meeting-intelligence-api | `feature/m1-upload-lifecycle-cleanup` | `0e190ae` | #31 merged; head matches | **YES — can delete** |
| meeting-intelligence-api | `feature/m1-worker-resilience-upload-lifecycle` | `8c4fcf7` | #30 merged; head matches | **YES — can delete** |
| meeting-intelligence-api | `feature/p0-03-signed-upload-expiry-soak` | `ca8796e` | #7 merged, but current head differs from merged PR head `077b2c9` | **REVIEW — do not delete yet** |
| meeting-intelligence-api | `feature/p1-21-delete-meeting-acceptance` | `14deb3a` | #32 merged; head matches | **YES — can delete** |
| meeting-intelligence-api | `feature/p2-15-api-word-metadata-persistence` | `67a79e0` | #33 merged; head matches | **YES — can delete** |
| meeting-intelligence-api | `feature/p2-29-notes-tone-language` | `d32a966` | #28 merged; head matches | **YES — can delete** |
| meeting-intelligence-api | `feature/wave1-evaluation-harness-hardening` | `32c29f9` | #34 open | **NO — retain; PR open** |
| meeting-intelligence-local-agent | `feature/p2-15-word-level-timestamps` | `748c72c` | #1 merged; head matches | **YES — can delete** |

## Audit summary

| Classification | Count |
|---|---:|
| Confirmed merged; eligible for deletion | **17** |
| Not merged / open PR; retain | **5** |
| Merged PR exists but branch head moved; manual review | **1** |
| **Total non-main branches audited** | **23** |

Repository distribution: core 1, Android 6, iOS 3, Web 4, API 8, Local Agent 1. Updated after merging Core #18 and Web #33 on 7 December 2026.

**Deletion rule:** delete only rows flagged `YES — can delete`. Keep the `REVIEW` row until its post-merge commits are reconciled. Keep all `NO` rows until their PRs are merged or the work is explicitly abandoned.


## Follow-up merge assessment — 7 December 2026

This section records merge readiness separately from deletion eligibility. A branch is not marked deletable until its changes are in the target repository's `main` and the resulting main commit is verified.

| Repository | Branch | PR | Merge assessment | After merge |
|---|---|---:|---|---|
| meeting-intelligence | `docs/consolidate-and-refresh-2026-12-06` | #18 | **MERGED** — squash commit `36a3882b4af89139ceecc90a948f240940486f22`; PR verified closed/merged. PR reports validator passed; no separate CI run surfaced | **YES — can delete** after final main/branch cleanup check |
| meeting-intelligence-android | `feature/p2-15-word-detail-tests` | #28 | **REDUNDANT** — main test file verified directly; PR patch removes existing tests and adds no missing coverage | **YES — can delete as redundant; do not merge** |
| meeting-intelligence-web | `feature/p6-08-browser-acceptance` | #33 | **MERGED** — squash commit `202871b128a2b40e49a7bc792e0330e68999cb56`; PR verified closed/merged. Web lint/typecheck/build and Playwright acceptance green in run 47755431905 | **YES — can delete** after final main/branch cleanup check |
| meeting-intelligence-web | `feature/p1-16-web-note-timestamp-seek` | #34 | **Rebased/synced with current main; mergeable; new CI run 47759584920 pending** | After new CI and authenticated Playwright acceptance pass, merge and **YES — delete** |
| meeting-intelligence-api | `feature/wave1-evaluation-harness-hardening` | #34 | **Merge candidate for stated scope** — quality/tests, browser acceptance, Phase 0 security and P6 location jobs green in run 47753731178; separate two-hour P0-03 soak skipped | Verify merge commit on main, then **YES — delete** |

**Important:** The API PR #34 does not claim the synthetic model-evaluation fixture is human-approved or that live Ollama evaluation is accepted. The skipped P0-03 soak is a separate acceptance item and must remain tracked independently.

Core #18 and Web #33 are now merged and verified. No branch deletion has been performed. Core #18 and Web #33 are eligible for deletion; Android P2-15 is independently confirmed redundant and also eligible for deletion. Web #34 remains pending fresh CI.
