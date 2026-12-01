# Tracker validation

Run from any working directory with Python 3:

```bash
python tools/tracker-validation/validate_trackers.py
```

The script uses only the Python standard library. It checks required columns, non-empty IDs, duplicate IDs and allowed status values for both canonical CSV trackers. It reports row counts and status distributions.

The validator intentionally does not enforce fixed row counts: new roadmap features and test scenarios may be added through reviewed tracker changes.
