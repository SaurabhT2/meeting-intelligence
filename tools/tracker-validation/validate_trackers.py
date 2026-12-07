#!/usr/bin/env python3
"""Validate the central Meeting Intelligence CSV trackers using only the stdlib."""

from __future__ import annotations

import csv
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FEATURES = ROOT / "trackers" / "archive" / "master-feature-inventory.csv"  # archived row-level source
SCENARIOS = ROOT / "trackers" / "test-traceability.csv"  # live 590-scenario register
REGISTER = ROOT / "trackers" / "product-status-register.md"

FEATURE_REQUIRED = {"Feature ID", "Phase", "Feature", "Implementation status"}
SCENARIO_REQUIRED = {"case_id", "phase", "scenario", "expected_result", "automation_status", "execution_status"}

FEATURE_STATUSES = {
    "Implemented", "Partial", "Pending", "Deferred", "Unverified", "Not implemented"
}
SCENARIO_STATUSES = {
    "AUTOMATED", "BEING_AUTOMATED", "NOT_AUTOMATED", "CANNOT_BE_AUTOMATED"
}


def load_csv(path: Path) -> tuple[list[dict[str, str]], set[str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        headers = set(reader.fieldnames or [])
        return list(reader), headers


def validate(path: Path, required: set[str], id_column: str, status_column: str,
             allowed_statuses: set[str]) -> list[str]:
    errors: list[str] = []
    rows, headers = load_csv(path)
    missing = sorted(required - headers)
    if missing:
        errors.append(f"{path.name}: missing required columns: {', '.join(missing)}")
        return errors

    ids = [row.get(id_column, "").strip() for row in rows]
    blank_count = sum(not value for value in ids)
    duplicates = sorted(value for value, count in Counter(ids).items() if value and count > 1)
    if blank_count:
        errors.append(f"{path.name}: {blank_count} blank {id_column} values")
    if duplicates:
        errors.append(f"{path.name}: duplicate {id_column} values: {', '.join(duplicates[:20])}")

    statuses = Counter(row.get(status_column, "").strip() for row in rows)
    invalid = sorted(status for status in statuses if status not in allowed_statuses)
    if invalid:
        errors.append(f"{path.name}: invalid {status_column} values: {', '.join(invalid)}")

    print(f"{path.relative_to(ROOT)}: {len(rows)} rows; {len(set(ids) - {''})} unique IDs")
    for status, count in sorted(statuses.items()):
        print(f"  {status or '<blank>'}: {count}")
    return errors


def check_register(feature_ids: set[str]) -> list[str]:
    """Every feature ID must appear exactly once in the Product Status Register."""
    text = REGISTER.read_text(encoding="utf-8")
    ids = re.findall(r"^\| (P\d-\d\d) \| ", text, flags=re.MULTILINE)
    errors: list[str] = []
    duplicates = sorted(i for i, n in Counter(ids).items() if n > 1)
    if duplicates:
        errors.append(f"{REGISTER.name}: duplicate feature rows: {', '.join(duplicates[:20])}")
    missing = sorted(feature_ids - set(ids))
    extra = sorted(set(ids) - feature_ids)
    if missing:
        errors.append(f"{REGISTER.name}: features missing from register: {', '.join(missing[:20])}")
    if extra:
        errors.append(f"{REGISTER.name}: IDs not in inventory: {', '.join(extra[:20])}")
    print(f"{REGISTER.relative_to(ROOT)}: {len(set(ids))} unique feature IDs")
    return errors


def main() -> int:
    errors = []
    errors += validate(FEATURES, FEATURE_REQUIRED, "Feature ID", "Implementation status", FEATURE_STATUSES)
    errors += validate(SCENARIOS, SCENARIO_REQUIRED, "case_id", "automation_status", SCENARIO_STATUSES)
    rows, _ = load_csv(FEATURES)
    errors += check_register({row["Feature ID"].strip() for row in rows if row["Feature ID"].strip()})
    if errors:
        print("\nVALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        return 1
    print("\nVALIDATION PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
