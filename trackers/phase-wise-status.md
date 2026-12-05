# Phase-wise and wave-wise dashboard

<small>Generated read-only view · 5 December 2026</small>

**Single source of truth:** [Master Engineering Tracker](master-engineering-tracker.csv). This page is a derived dashboard only. Change feature records in the CSV, then regenerate this page. Do not maintain feature status independently here.

## Feature status by phase

| Phase | Total | Implemented | Partial | Pending | Deferred | Unverified | Not implemented |
|---|---:|---:|---:|---:|---:|---:|---:|
| Phase 0 | 22 | 9 | 13 | 0 | 0 | 0 | 0 |
| Phase 1 | 35 | 25 | 10 | 0 | 0 | 0 | 0 |
| Phase 2 | 39 | 26 | 6 | 7 | 0 | 0 | 0 |
| Phase 3 | 19 | 8 | 7 | 2 | 2 | 0 | 0 |
| Phase 4 | 26 | 25 | 0 | 0 | 0 | 0 | 1 |
| Phase 5 | 22 | 13 | 9 | 0 | 0 | 0 | 0 |
| Phase 6 | 10 | 7 | 3 | 0 | 0 | 0 | 0 |
| **Total** | **173** | **113** | **48** | **9** | **2** | **0** | **1** |

## Original four-wave allocation

The original wave allocation covers 69 features. The remaining 104 features are not assigned to those original four waves.

| Wave | Allocated | Implemented | Partial | Pending | Deferred | Not implemented |
|---|---:|---:|---:|---:|---:|---:|
| Wave 1 | 15 | 7 | 8 | 0 | 0 | 0 |
| Wave 2 | 16 | 7 | 9 | 0 | 0 | 0 |
| Wave 3 | 18 | 4 | 14 | 0 | 0 | 0 |
| Wave 4 | 20 | 6 | 14 | 0 | 0 | 0 |
| **Original wave total** | **69** | **24** | **45** | **0** | **0** | **0** |

The separate 15-feature Wave 2 fast-track execution stream is not an additional allocation and must not be added to the 69-feature denominator. Its dated implementation detail is preserved under [archive](archive/).

## Delivery-stage record coverage

| Delivery-stage record | Features |
|---|---:|
| Present in imported delivery-stage register | 36 |
| No delivery-stage record in that source | 137 |
| **Total** | **173** |

A missing delivery-stage record is not a development or acceptance status. Use the dedicated delivery columns in the Master Engineering Tracker and do not infer blank stages.

## Operating rules

- Feature ID and implementation status are governed only by the Master Engineering Tracker.
- Development, merge, automated testing, deployment and acceptance are separate delivery dimensions.
- “Implemented” does not imply end-to-end acceptance or production release.
- The 590-scenario automation register and 519-row parity matrix are independent evidence registers, not additional feature inventories.
- Historical execution notes and source tracker inputs are retained in [archive](archive/).
