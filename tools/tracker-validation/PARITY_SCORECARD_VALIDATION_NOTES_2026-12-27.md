# Parity scorecard validation run — 27 December 2026

This documentation-only change exists to exercise the repository's existing
`.github/workflows/parity-calculator.yml` pull-request path filter against the
current-main parity calculator and its unit tests.

The workflow is expected to:
1. Compile `tools/tracker-validation`.
2. Run `python -m unittest -v` from that directory.

No calculator implementation, score matrix, feature status, or canonical
tracker data is changed by this audit trigger. A passing workflow validates
the existing utility test suite; it does not certify the parity values in the
current scorecard or substitute for human evidence review.
