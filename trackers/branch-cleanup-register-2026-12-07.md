# Branch reconciliation against main — 7 December 2026

## Scope and counting correction

Fresh live GitHub inventory across the six repositories found **63 non-main branch refs** after adding the five newly merged feature branches, not 57. The earlier 57 count undercounted API by one: API has 20 non-main branches. This report accounts for every live non-main ref returned by GitHub.

A branch being merged into `main` does not imply that its feature is product-accepted; this audit concerns source-control reconciliation only. No branch refs were deleted by this audit.

## Summary

| Disposition | Branch refs |
|---|---:|
| Current head matches a PR merged into main | 55 |
| Current head is an ancestor of main; no unique commits | 2 |
| Same head SHA as another branch whose PR merged into main | 2 |
| Superseded/redundant closed, unmerged work; do not merge | 4 |
| Open PRs; retain pending resolution | 0 |
| **Total non-main refs** | **63** |

**Merge blockers:** None. API PR #43 (P2-27) and central PR #19 (this register) are both merged. P0-03 two-hour signed-upload expiry soak remains a separate product-acceptance gap; its workflow job was skipped.

## Full branch-by-branch reconciliation

Legend: **MERGED** = current head is the head of a PR merged into main; **CONTAINED** = branch head is already an ancestor of main; **ALIAS** = same head SHA as another merged branch; **SUPERSEDED** = closed/unmerged iteration whose work is covered or redundant; **OPEN** = retain.

### Central — `SaurabhT2/meeting-intelligence` (9)

| Branch | Head | Reconciliation |
|---|---|---|
| `chore/branch-cleanup-register-2026-12-07` | `08ead54` | **MERGED** — PR #19 |
| `docs/consolidate-and-refresh-2026-12-06` | `3bbe4f5` | **MERGED** — PR #18 |
| `docs/p0-17-current-architecture-and-client-docs` | `54aa34c` | **MERGED** — PR #22 |
| `docs/p0-17-refresh-current-heads-and-runtime-contract` | `e103317` | **MERGED** — PR #23 |
| `governance/close-nine-feature-implementation` | `d423a64` | **MERGED** — PR #24 |
| `governance/close-nine-feature-implementation-final` | `21b8cb6` | **MERGED** — PR #25 |
| `governance/p1-35-mark-implemented` | `9e0d861` | **MERGED** — PR #21 |
| `reconcile/173-feature-status-2026-12-07` | `e6dcd10` | **MERGED** — PR #20 |
| `reconcile-feature-progress-2026-12-07` | `c24774a` | **CONTAINED** — main is five commits ahead; branch has zero unique commits |

### API — `SaurabhT2/meeting-intelligence-api` (20)

| Branch | Head | Reconciliation |
|---|---|---|
| `feat/auditable-internal-workflow-rollback` | `8fc0b99` | **MERGED** — PR #42 |
| `feature/m1-m2-upload-idempotency-hardening` | `c9b9de2` | **MERGED** — PR #29 |
| `feature/m1-upload-lifecycle-cleanup` | `0e190ae` | **MERGED** — PR #31 |
| `feature/m1-worker-resilience-upload-lifecycle` | `8c4fcf7` | **MERGED** — PR #30 |
| `feature/p0-03-signed-upload-expiry-soak` | `ca8796e` | **CONTAINED** — branch head is an ancestor of main; no unique commits. Keep the separate two-hour soak acceptance outstanding |
| `feature/p1-21-delete-meeting-acceptance` | `14deb3a` | **MERGED** — PR #32 |
| `feature/p2-15-api-word-metadata-persistence` | `67a79e0` | **MERGED** — PR #33 |
| `feature/p2-15-word-timestamp-roundtrip-tests` | `a10dbe6` | **SUPERSEDED** — closed unmerged PR #35; round-trip coverage was subsequently re-established and merged by PR #44 |
| `feature/p2-27-terminal-job-notifications` | `ede6e41` | **MERGED** — PR #43; all required CI jobs passed on retry |
| `feature/p2-29-notes-tone-language` | `d32a966` | **MERGED** — PR #28 |
| `feature/p3-13-14-structured-evidence` | `b7e603d` | **SUPERSEDED** — closed unmerged PR #37; later final implementation merged via PR #41 |
| `feature/p3-13-14-structured-evidence-final` | `3856300` | **ALIAS** — same head SHA as the implementation merged via PR #41 |
| `feature/p3-13-14-structured-evidence-ready` | `3856300` | **MERGED** — PR #41 |
| `feature/p3-13-14-structured-evidence-validated` | `0bcefee` | **SUPERSEDED** — closed unmerged PR #39; later final implementation merged via PR #41 |
| `feature/p3-16-evidence-evaluation-and-local-runner` | `26f8daa` | **MERGED** — PR #36 |
| `feature/p3-18-runtime-priority-contract` | `a8963e7` | **MERGED** — PR #38 |
| `feature/wave1-evaluation-harness-hardening` | `32c29f9` | **MERGED** — PR #34 |
| `fix/p3-18-bounded-priority-fairness` | `0de138f` | **ALIAS** — same head SHA as merged PR #46 |
| `fix/p3-18-bounded-priority-fairness-ci` | `0de138f` | **MERGED** — PR #46 |
| `test/p2-15-word-timestamp-roundtrip-current-main` | `dd532a5` | **MERGED** — PR #44 |

### Android — `SaurabhT2/meeting-intelligence-android` (7)

| Branch | Head | Reconciliation |
|---|---|---|
| `docs/p0-17-current-readme` | `449caea` | **MERGED** — PR #32 (merged during this audit) |
| `feature/m1-client-upload-idempotency` | `cae1be3` | **MERGED** — PR #26 |
| `feature/p0-12-crash-recording-recovery` | `b93c482` | **MERGED** — PR #31; older PR #29 is an earlier head |
| `feature/p1-16-android-note-timestamp-seek` | `9f3ee5f` | **MERGED** — PR #30 |
| `feature/p1-35-mainactivity-refactor` | `3df947e` | **MERGED** — PR #27 |
| `feature/p2-15-word-detail-tests` | `7c62d43` | **SUPERSEDED / REDUNDANT** — closed unmerged PR #28 removes more existing tests than it adds; do not merge |
| `feature/p2-35-local-only-and-six-feature-closure` | `d8030f5` | **MERGED** — PR #25 |

### iOS — `SaurabhT2/meeting-intelligence-ios` (7)

| Branch | Head | Reconciliation |
|---|---|---|
| `docs/p0-17-ios-readme` | `0b87315` | **MERGED** — PR #28 |
| `feature/m1-m2-session-recovery-hardening` | `a335b81` | **MERGED** — PR #24 |
| `feature/p2-29-notes-tone-language` | `2fb52ae` | **MERGED** — PR #23 |
| `feature/p3-13-ios-unanswered-questions` | `54bad1f` | **MERGED** — PR #27 |
| `feature/p3-14-ios-contradiction-analysis` | `b4332b1` | **MERGED** — PR #29 |
| `feature/p5-11-ios-dashboard-auto-refresh` | `cd3018a` | **MERGED** — PR #26 |
| `feature/p6-08-ios-timezone-acceptance` | `d80b67a` | **MERGED** — PR #25 |

### Web — `SaurabhT2/meeting-intelligence-web` (8)

| Branch | Head | Reconciliation |
|---|---|---|
| `docs/p0-17-web-readme` | `a5b54a3` | **MERGED** — PR #35 (merged during this audit) |
| `feat/notifications-preferences-and-dismissal` | `6263796` | **MERGED** — PR #36 |
| `feat/privacy-center-data-flow` | `97683c6` | **MERGED** — PR #38 |
| `feat/web-followup-draft-rollback` | `a177765` | **MERGED** — PR #37 |
| `feature/m1-client-upload-idempotency` | `fb6a6b3` | **MERGED** — PR #32 |
| `feature/p1-16-web-note-timestamp-seek` | `606e511` | **MERGED** — PR #34 |
| `feature/p2-29-notes-tone-language` | `092e452` | **MERGED** — PR #31 |
| `feature/p6-08-browser-acceptance` | `a5efc90` | **MERGED** — PR #33 |

### Local Agent — `SaurabhT2/meeting-intelligence-local-agent` (7)

| Branch | Head | Reconciliation |
|---|---|---|
| `docs/p3-18-queue-priority-contract` | `538e8cf` | **MERGED** — PR #3 |
| `feat/resource-aware-gpu-admission` | `b4797f6` | **MERGED** — PR #5 |
| `feature/p2-13-whisper-cpp-local-agent-adapter` | `4d64210` | **MERGED** — PR #4 |
| `feature/p2-15-word-level-timestamps` | `748c72c` | **MERGED** — PR #1 |
| `feature/p3-18-bounded-live-priority` | `a31c6ec` | **MERGED** — PR #2 |
| `fix/p2-13-whisper-cpp-cpu-install-preflight` | `6c84bb8` | **MERGED** — PR #6 |
| `test/p3-18-live-batch-contention-bound` | `1772241` | **MERGED** — PR #7 |

## Action list

1. **Already reconciled to main:** 50 branch heads have merged-PR evidence; 2 more are ancestors of main; 2 are duplicate refs pointing at the same merged heads.
2. **Delete candidates after final confirmation:** 59 merged/contained/alias refs above, plus the 4 superseded/redundant refs — **63 deletion candidates total**. Deletion is a ref-cleanup operation, not a merge.
3. **Retain:** no non-main branch is required for an open PR; all 63 non-main refs have a reconciled disposition and are deletion candidates after final confirmation.
4. **Do not merge** the superseded API P3-13/P3-14 iterations, the old API P2-15 test branch, or Android P2-15 branch. Their work is covered by later mainline changes or their patch is redundant/regressive.
5. **Do not confuse merge state with product acceptance:** P0-03 two-hour signed-upload expiry soak remains outstanding even though its branch has no unique commits.

## Changes performed during this audit

- Merged Android PR #32 as `05d83ee191dd3d58f382f351ffe218960594e230`.
- Merged Web PR #35 as `bf829c2a6a1b2dae7307882340cf4203b6d7e06a`.
- Merged central audit-register PR #19 as `53bc716621f573e1b674c39142ec474291475d67`.
- Merged API PR #43 as `e8eb322fdc0e00fecb3b8e7eb880d283e0d4fe55`; all required CI jobs passed after retry.
- No feature-code branch was force-merged.
- No branch refs were deleted.


## Newly merged branches — deletion eligibility update (7 December 2026)

The following five feature branches were still present in the live GitHub branch inventory after their PRs merged. Each is now explicitly marked **DELETE ELIGIBLE**: its PR is merged to `main`, its work is represented by the merge recorded below, and there is no remaining open PR for that branch.

| Repository | Branch | Merged PR | Merge commit | Disposition |
|---|---|---:|---|---|
| `SaurabhT2/meeting-intelligence-web` | `work/p0-06-canonical-api-host` | #39 | `64ee6ff8b04a46a450635a12a659660b76260547` | **DELETE ELIGIBLE** |
| `SaurabhT2/meeting-intelligence-android` | `work/p0-06-canonical-api-host` | #33 | `7dc483f851f1c194a06ab90657286fefdbaeb49e` | **DELETE ELIGIBLE** |
| `SaurabhT2/meeting-intelligence-ios` | `work/p0-06-canonical-api-host` | #30 | `1ae3f50e08907f21fef53fb7ad43c9e545f79d7a` | **DELETE ELIGIBLE** |
| `SaurabhT2/meeting-intelligence-ios` | `work/p5-17-approved-followup-status` | #31 | `4b731e23f96a57d329f0dfec061a73362d46c74c` | **DELETE ELIGIBLE** |
| `SaurabhT2/meeting-intelligence-api` | `work/p2-27-transcription-terminal-notifications` | #47 | `ef8a74613bfc0e81cfcf002acda5d07275dd107a` | **DELETE ELIGIBLE** |

Live branch inventory confirms all five refs still exist. The updated inventory is **63 non-main branches: 55 merged, 2 contained, 2 aliases, and 4 superseded/redundant**. All 63 are marked as deletion candidates, subject to the final operator confirmation before executing ref deletion.

**Important:** this update changes only the cleanup register. It does not delete any branch. Android emulator acceptance was still queued at the last recorded CI check; that CI caveat does not change the fact that the Android PR was merged, but should remain visible in the CI status report. P0-03 two-hour signed-upload expiry soak remains a separate product-acceptance gap.
