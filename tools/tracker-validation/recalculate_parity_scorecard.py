#!/usr/bin/env python3
"""Recalculate the approved Meeting Intelligence platform parity scorecard.

This tool calculates from an evidence matrix; it does not infer evidence or upgrade
scores. Missing evidence must remain 0/1, and N/A requires an explicit rationale.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path
from typing import Any

DIMENSIONS = {
    "Capability score": 0.30,
    "Workflow score": 0.25,
    "API/data score": 0.15,
    "Security/privacy score": 0.15,
    "Reliability score": 0.10,
    "UX/accessibility score": 0.05,
}
CLIENTS = {"Android", "Web", "iOS"}
REQUIRED = {"Phase", "Feature ID", "Feature", "Client", *DIMENSIONS}
SCORE_VALUES = {"0", "1", "2", "3", "4", "N/A", "NA", ""}


def parse_score(value: str, row_number: int, column: str) -> int | None:
    normalized = (value or "").strip()
    if normalized not in SCORE_VALUES:
        raise ValueError(f"row {row_number}: invalid {column} value {value!r}")
    if normalized in {"N/A", "NA", ""}:
        return None
    return int(normalized)


def weighted_score(cells: list[tuple[int | None, float]]) -> float | None:
    applicable = [(score, weight) for score, weight in cells if score is not None]
    denominator = sum(weight for _, weight in applicable)
    if not denominator:
        return None
    return 100.0 * sum((score / 4.0) * weight for score, weight in applicable) / denominator


def load_matrix(path: Path) -> list[dict[str, Any]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"matrix missing columns: {', '.join(sorted(missing))}")
        rows: list[dict[str, Any]] = []
        seen: set[tuple[str, str]] = set()
        for row_number, raw in enumerate(reader, start=2):
            feature_id = (raw.get("Feature ID") or "").strip()
            client = (raw.get("Client") or "").strip()
            if not feature_id or client not in CLIENTS:
                raise ValueError(f"row {row_number}: invalid feature ID or client {client!r}")
            key = (feature_id, client)
            if key in seen:
                raise ValueError(f"row {row_number}: duplicate feature/client row {key}")
            seen.add(key)
            scores = {
                column: parse_score(raw.get(column, ""), row_number, column)
                for column in DIMENSIONS
            }
            for column, score in scores.items():
                rationale_column = column.replace(" score", " rationale")
                if score is None and not (raw.get(rationale_column) or "").strip():
                    raise ValueError(
                        f"row {row_number}: N/A in {column} requires a written rationale"
                    )
            rows.append(
                {
                    "phase": (raw.get("Phase") or "").strip(),
                    "feature_id": feature_id,
                    "feature": (raw.get("Feature") or "").strip(),
                    "client": client,
                    "scores": scores,
                }
            )
    if not rows:
        raise ValueError("matrix is empty")
    feature_ids = {row["feature_id"] for row in rows}
    expected = {(feature_id, client) for feature_id in feature_ids for client in CLIENTS}
    if seen != expected:
        missing_pairs = sorted(expected - seen)
        extra_pairs = sorted(seen - expected)
        raise ValueError(
            f"matrix must contain exactly one row per feature/client; "
            f"missing={missing_pairs[:5]}, extra={extra_pairs[:5]}"
        )
    return rows


def calculate(rows: list[dict[str, Any]], critical_p0: set[str] | None = None) -> dict[str, Any]:
    critical_p0 = critical_p0 or set()
    by_client: dict[str, list[tuple[int | None, float]]] = defaultdict(list)
    by_phase_client: dict[tuple[str, str], list[tuple[int | None, float]]] = defaultdict(list)
    by_feature_client: dict[tuple[str, str], list[tuple[int | None, float]]] = defaultdict(list)
    applicable = 0
    evidenced = 0
    critical_security_scores: dict[str, dict[str, int | None]] = defaultdict(dict)

    for row in rows:
        for column, weight in DIMENSIONS.items():
            score = row["scores"][column]
            by_client[row["client"]].append((score, weight))
            by_phase_client[(row["phase"], row["client"])].append((score, weight))
            by_feature_client[(row["feature_id"], row["client"])].append((score, weight))
            if score is not None:
                applicable += 1
                evidenced += score >= 2
            if row["feature_id"] in critical_p0 and column == "Security/privacy score":
                critical_security_scores[row["feature_id"]][row["client"]] = score

    client_scores = {
        client: weighted_score(by_client[client]) for client in sorted(CLIENTS)
    }
    phase_scores = {
        f"{phase}/{client}": weighted_score(cells)
        for (phase, client), cells in sorted(by_phase_client.items())
    }
    feature_scores = {
        key: weighted_score(cells) for key, cells in by_feature_client.items()
    }
    feature_gaps: list[dict[str, Any]] = []
    feature_ids = sorted({row["feature_id"] for row in rows})
    for feature_id in feature_ids:
        values = [
            feature_scores[(feature_id, client)]
            for client in CLIENTS
            if feature_scores[(feature_id, client)] is not None
        ]
        if len(values) >= 2:
            feature_gaps.append(
                {"feature_id": feature_id, "gap_points": round(max(values) - min(values), 2)}
            )
    max_gap = max((item["gap_points"] for item in feature_gaps), default=0.0)
    all_cells = [(row["scores"][column], weight) for row in rows
                 for column, weight in DIMENSIONS.items()]
    overall = weighted_score(all_cells)
    critical_below_three = [
        feature_id
        for feature_id, scores in critical_security_scores.items()
        if not scores or any(score is None or score < 3 for score in scores.values())
    ]
    if overall is None or overall < 75 or max_gap > 1.0 or critical_below_three:
        status = "RED"
    elif overall >= 90 and max_gap <= 0.5:
        status = "GREEN"
    else:
        status = "AMBER"
    return {
        "feature_count": len(feature_ids),
        "row_count": len(rows),
        "applicable_dimension_cells": applicable,
        "cells_scoring_at_least_2": evidenced,
        "evidence_coverage_percent": round(100 * evidenced / applicable, 2) if applicable else 0,
        "overall_weighted_score_percent": round(overall, 2) if overall is not None else None,
        "client_weighted_scores_percent": {
            key: round(value, 2) if value is not None else None
            for key, value in client_scores.items()
        },
        "phase_client_weighted_scores_percent": {
            key: round(value, 2) if value is not None else None
            for key, value in phase_scores.items()
        },
        "maximum_feature_parity_gap_points": round(max_gap, 2),
        "largest_feature_gaps": sorted(
            feature_gaps, key=lambda item: item["gap_points"], reverse=True
        )[:20],
        "critical_p0_security_below_3": critical_below_three,
        "status": status,
        "scoring_note": (
            "Status is conditional on the supplied critical_p0_feature IDs; "
            "pass all applicable critical P0 security/privacy feature IDs to enforce the override."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--matrix", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    parser.add_argument(
        "--critical-p0-feature",
        action="append",
        default=[],
        help="Critical P0 feature ID; repeat for each feature requiring the security score >=3 override.",
    )
    args = parser.parse_args()
    result = calculate(load_matrix(args.matrix), set(args.critical_p0_feature))
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
