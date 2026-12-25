# Meeting Intelligence — Tracker

**Single operational source of truth:** [Product Status Register](product-status-register.md)  
**Branch policy:** `main` only, except the explicitly retained API Pub/Sub safety branch documented in the register  
**Last operational reconciliation:** 25 December 2026, 20:05 IST  
**Feature inventory:** 173 rows recounted; selected rows reconciled against current `main` code and CI on 24 December 2026  
**Verification evidence:** all 173 feature rows received a current-main source/test evidence refresh; acceptance remains incomplete where row-level gates are open; 590-scenario traceability remains outstanding

The Product Status Register is the only live product-status file. The 24 December audit refreshed the evidence for all 173 feature rows against current-main source and available test/CI artifacts. This is not equivalent to executing all acceptance scenarios or accepting every feature. The follow-on 118-row cohort currently contains 103 Implemented, 8 Partial, 3 Pending, 3 Deferred and 1 Not implemented; verification is 2 Verified, 91 Partially verified and 25 Not verified. P2-39 is Implemented / Not verified after API, Web, iOS and Android photo-attachment implementation PRs merged; hosted-storage and cross-client acceptance remain open. P2-14 is now 75% Partial after API, Web and iOS translation implementation merged; Android UX and live Local Agent language-quality acceptance remain open. P3-19 is Deferred / approval-dependent. The scenario register contains 590 rows: 159 current-main test-path mappings, 19 remap-required rows, 412 without test mappings, and 412 not run. The six repositories currently have 47 non-main remote branches; branch cleanup is outstanding. The audit refreshed these cohorts: Phase 0 foundation (P0-01, P0-03 through P0-09, P0-14 through P0-16, P0-18, P0-20 through P0-22) recording/transcription/notes (P1-01 through P1-15), and playback/export/privacy/retention (P1-17 through P1-31), search/audio interaction (P1-32, P1-33, P1-35, P2-01 through P2-12), and ASR/templates/notifications/drafts (P2-13 through P2-25, P2-27 and P2-28), privacy/retention/reminders and evidence-grounded QA (P2-29 through P2-39, P3-03 through P3-06). No verification upgrades were justified by the available evidence. P0-06 now records a governance conflict between the approved decision log (no production/Vercel endpoint approved) and current client configuration/deployment records. It covers the full hierarchy:

1. Product definition and architecture
2. All six Meeting Intelligence repositories and supported platforms
3. Capability-level Yes/No platform coverage
4. All 173 features mapped under capabilities
5. Code implementation status, verification state, primary owner, dependencies and next evidence/action

Do not maintain separate live feature, phase, parity, security or repository status trackers. Update the Product Status Register when product scope, platform support, capability mapping, code status, verification evidence or dependencies change.

The only other live tracking artefact is [test-traceability.csv](test-traceability.csv), a scenario-level evidence register. It is supporting test evidence only, not a feature-status source. Update it as automation and execution evidence progress, and validate it alongside the Product Status Register with `python3 tools/tracker-validation/validate_trackers.py`.

The former [partial-feature-acceptance-matrix.md](partial-feature-acceptance-matrix.md) is retired. Do not use it for current status or percentages.

Historical tracker files and detailed supporting snapshots are retained in [archive](archive/README.md). They are audit evidence only and must not override the Product Status Register.
