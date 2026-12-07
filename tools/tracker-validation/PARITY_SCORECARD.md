# Parity scorecard recalculation utility

Run from this directory with Python 3.10+:

```bash
python recalculate_parity_scorecard.py \
  --matrix ../../trackers/archive/parity-scorecard-baseline.csv \
  --inventory ../../trackers/archive/master-feature-inventory.csv \
  --critical-p0-feature P0-03 \
  --critical-p0-feature P0-14 \
  --critical-p0-feature P0-19 \
  --output parity-scorecard-results.json
python -m unittest -v
```

The tool validates that the matrix has exactly one row for every canonical inventory feature × client (Android, Web, iOS), that feature IDs, names and phases match the inventory, and that every score has a rationale. Scores must be 0–4 or N/A; blank scores are rejected. N/A requires an explicit applicability rationale. It then calculates weighted client and phase scores, evidence coverage and feature parity gaps, and applies the critical P0 security override for feature IDs passed on the command line.

The calculator does not infer test evidence or upgrade scores. The 7 December 2026 baseline CSV is a historical score snapshot, not a current-main evidence audit. Passing structural validation does not refresh its legacy scores. Reconcile current source paths, test execution and CI/device evidence before changing scores or publishing a current parity percentage. The critical P0 list must be reviewed against the current approved exception register before publishing a release status.
