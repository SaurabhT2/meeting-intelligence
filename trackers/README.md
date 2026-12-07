# Meeting Intelligence — Tracker

**Single operational source of truth:** [Product Status Register](product-status-register.md)  
**Branch policy:** `main` only  
**Last baseline reconciliation:** 5 December 2026

The Product Status Register is the only live product-status file. It covers the full hierarchy:

1. Product definition and architecture
2. All six Meeting Intelligence repositories and supported platforms
3. Capability-level Yes/No platform coverage
4. All 173 features mapped under capabilities
5. Code implementation status, verification state, primary owner, dependencies and next evidence/action

Do not maintain separate live feature, phase, parity, security or repository status trackers. Update the Product Status Register when product scope, platform support, capability mapping, code status, verification evidence or dependencies change.

The only other live tracker file is [test-traceability.csv](test-traceability.csv), the 590-scenario register. Update it as automation and execution evidence progress, and check both files with `python3 tools/tracker-validation/validate_trackers.py`.

Historical tracker files and detailed supporting snapshots are retained in [archive](archive/README.md). They are audit evidence only and must not override the Product Status Register.
