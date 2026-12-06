# Code Repository Review — 6 December 2026

**Scope:** the five implementation repositories (`meeting-intelligence-android`, `-ios`, `-web`, `-api`, `-local-agent`).
**Method:** live GitHub API queries (branches, open PRs, `main` HEADs, Actions runs and jobs) plus a read-only review of 40-commit shallow clones. No code in any repository was changed.
**Companion to:** [Consolidated handbook](../CONSOLIDATED-HANDBOOK.md) and the [Product Status Register](../../trackers/product-status-register.md).

> **Limits.** Android and iOS were not built here (no Android SDK or macOS), so their results come from recorded GitHub Actions runs. The Supabase RLS/acceptance suites, browser E2E and live GPU paths were not run. Test counts below come from annotations, `pytest --collect-only` and a local pytest run; they are not substitutes for CI.

---

## 1. Live state

| Repo | Visibility | `main` HEAD | Last commit | Branches / open PRs | Latest `main` CI |
|---|---|---|---|---|---|
| Android | public | `5428131` | 6 Dec — Fix Android callback acceptance test lifecycle tracking (#24) | `main` only / 0 | ✅ run 47656940586: `build` and self-hosted `emulator-acceptance` both passed |
| iOS | **private** | `5e16fa5` | 4 Dec — P5-11 My Actions dashboard and approval inbox (#21) | `main` only / 0 | ✅ run 47395228759 |
| Web | public | `c6bc39e` | 4 Dec — P1-21 meeting deletion (#30) | `main` only / 0 | ✅ run 47388666778 |
| API | public | `2c0f1a3` | 5 Dec — Serialize local Supabase acceptance jobs | `main` only / 0 | ✅ run 47499504389 |
| Local Agent | public | `e3a91a5` | 5 Dec — Align preflight assertion with batch feature readiness | `main` only / 0 | ✅ run 47499091773 |

**What changed since the hub's 5 Dec baseline:** only Android moved (`bf4934f` → `5428131`). The 5 Dec failure (run 47490167713, and later runs on `4460e61`) was the self-hosted emulator job failing in the step *Boot or detect Samvad emulator and run instrumentation tests*. The auth-callback instrumentation tests were reworked over a series of commits and PR #24 closed it. This does **not** by itself change any feature's Verified status (hub rule: a green CI never upgrades verification).

## 2. Hub claims checked

| Hub claim | Result |
|---|---|
| All six repos have only `main`; no open PRs | ✅ Confirmed via API |
| HEADs for iOS, Web, API, Local Agent | ✅ Unchanged since the baseline |
| Android latest CI failed, emulator job queued | ❌ **Out of date.** Passed on 6 Dec (see §1) |
| API: 590 quality tests, Ruff lint/format | ✅ `pytest --collect-only` = 590; all pass locally; `ruff check` and `ruff format --check` clean (201 files) |
| Local Agent: 88 tests | ✅ All 88 pass locally |
| Local Agent: "lint **and format**" | ⚠️ **Not supported.** CI runs `ruff check` only. `ruff format --check` would reformat 23 of 53 files (ruff 0.17.6) |
| No Vercel deployment | ✅ `web` and `api` both set `"git": {"deploymentEnabled": false}` in `vercel.json` |
| Public-repo hygiene: no secrets committed | ✅ No keys, tokens or private keys matched in tracked files of the five repos or the hub. Only the Supabase **project URL** appears (public identifier; see L1) |

Test inventory: Android 309 `@Test` methods (40 unit-test files, 3 instrumentation files); API 590 collected; Local Agent 88; Web 16 Playwright tests in 3 specs; **iOS 0**.

## 3. Findings

| # | Severity | Repo | Finding | Suggested action |
|---:|---|---|---|---|
| 1 | **High** | iOS | **No automated tests.** There is no XCTest target in the Xcode project. CI runs a Swift syntax check, `plutil`, two Python validators (`validate_security.py`, `validate_phase6.py`) and a simulator build. About 6,200 lines of Swift across 14 files, 5 of them between 700 and 1,150 lines. The hub rates many iOS features Implemented; the evidence for them is "it builds". | Add an XCTest target (start with `MeetingWorkspaceClient`, `WorkspaceStore`, `SessionStore`) and run it in CI. Treat iOS-mapped features as build-verified only until then. |
| 2 | **High** | Web | **No lockfile; CI uses `npm install`** with caret ranges (Next `^16`, React `^19.2`). Builds are not reproducible, and a new upstream release can turn CI red or change behaviour. There are also no unit/component tests, and `src/app/page.tsx` is a single **2,438-line** file. | Commit `package-lock.json` and switch CI to `npm ci`. Split `page.tsx`. Add component tests. |
| 3 | **High** | API | **API CI clones Web `main` unpinned** (`git clone --depth 1 --branch main …meeting-intelligence-web.git`) for its browser tests. An unrelated Web commit can fail API CI, and results can't be reproduced for a given API SHA. | Pin to a Web SHA/tag, or run the browser tests in the Web repo against an API SHA. |
| 4 | Medium | Android | **Self-hosted Windows runner on a public repo.** Good: the emulator job runs only on `push`, never on pull requests. But the allow-list names three feature branches and a fix branch that no longer exist, and the runner keeps its workspace, SDK and CMake caches between jobs. | Reduce the `if:` to `refs/heads/main`. Keep the runner patched and free of secrets; consider a separate GitHub runner group restricted to this repo. |
| 5 | Medium | API | **The P0-03 soak job in `ci.yml` can never run.** It is gated to `feature/p0-03-signed-upload-expiry-soak`, which no longer exists. The only working path is the separate `workflow_dispatch` workflow. This is why main CI reports the soak as "skipped". | Delete the dead job from `ci.yml`; keep the dispatch workflow and record the manual run as evidence. |
| 6 | Medium | Local Agent | CI omits `ruff format --check`, and 23 of 53 files are unformatted. | Either run `ruff format .` once and add the CI step (as the API repo does), or stop describing the check as "lint and format". |
| 7 | Medium | all | **No LICENSE** in any repo (four are public), so default copyright applies. No `SECURITY.md`, `CODEOWNERS` or Dependabot configuration anywhere. | Choose a licence on purpose (or state "all rights reserved"). Add Dependabot for pip, npm, Gradle and GitHub Actions. |
| 8 | Medium | Android, iOS, Web, hub | **Documents duplicated across repos.** `phase3-implementation-status.md` exists in Android, iOS and Web. Android carries its own copy of the 590-scenario register (`docs/android-p0-6-590-scenario-traceability.csv`: same 590 scenarios and the same 30 / 148 / 412 split). That is a second source of truth against hub rule 1. | Reconcile per hub rule 5 before retiring any copy; then link to the hub register from Android. |
| 9 | Low | all | **Supabase project URL is hard-coded** as a default in Android `build.gradle.kts`, iOS `MeetingWorkspace.xcconfig`, Web CI, `.env.example` and docs, an API shell script and one SQL migration (`…p5_edge_worker_cron_schedule.sql`). Not a secret, but it ties the repos to one test project, and the migration will not be portable to another project. | Move to configuration. Template the cron URL in the migration. |
| 10 | Low | Web | `package.json` name is still `whisper-platform-web` (pre-rename). | Rename to `meeting-intelligence-web`. |
| 11 | Low | API | 4 `TODO`/`FIXME` markers. | Triage. |

**Checks that came out well:** every workflow uses `permissions: contents: read`; no workflow runs PRs on the self-hosted machine; timeouts are set on long jobs; the API has a real-Postgres RLS acceptance layer and a migration-version check; cross-owner regression tests exist; both `vercel.json` files disable Git deployments.

## 4. Impact on the hub

- The hub's **Android CI status and baseline SHA** are updated in the same pull request that adds this file.
- **No feature status or verification value was changed.** Android green CI is new evidence for rows such as P0-10; whether it justifies a higher verification level is the owner's call.
- **P0-03** (marked Verified, but its evidence cell cites a failed job) is unchanged. Finding 5 explains why the soak is skipped on `main` and supports rewriting that cell to point at the manual dispatch run.
- Findings 1–3 are the most useful candidates for new rows or `Next evidence / action` text in the register.
