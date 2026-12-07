# Parity scorecard recalculation utility

Run from this directory with Python 3.10+:

```bash
python recalculate_parity_scorecard.py \
  --matrix ../../trackers/archive/parity-scorecard-baseline.csv \
  --critical-p0-feature P0-03 \
  --critical-p0-feature P0-14 \
  --critical-p0-feature P0-19 \
  --output parity-scorecard-results.json
python -m unittest -v
```

The tool validates exactly one row per feature/client (Android, Web, iOS), parses the six approved dimensions, calculates weighted client and phase scores, evidence coverage and feature parity gaps, and applies the critical P0 security override for feature IDs passed on the command line.

It does not infer test evidence, change scores, or convert missing evidence to N/A. Every N/A cell must have a written rationale. Update source evidence and scores first; the script only calculates the supplied matrix. The critical P0 list must be reviewed against the current approved exception register before publishing a release status.
