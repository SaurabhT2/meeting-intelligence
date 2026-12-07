import csv
import tempfile
import unittest
from pathlib import Path

from recalculate_parity_scorecard import calculate, load_matrix, weighted_score


class ParityScorecardTests(unittest.TestCase):
    def write_matrix(self, directory: str, rows: list[dict[str, str]]) -> Path:
        path = Path(directory) / "matrix.csv"
        fields = [
            "Phase", "Feature ID", "Feature", "Client",
            "Capability score", "Workflow score", "API/data score",
            "Security/privacy score", "Reliability score", "UX/accessibility score",
            "Capability rationale", "Workflow rationale", "API/data rationale",
            "Security/privacy rationale", "Reliability rationale", "UX/accessibility rationale",
        ]
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
        return path

    def base_rows(self) -> list[dict[str, str]]:
        rows = []
        for client in ("Android", "Web", "iOS"):
            rows.append({
                "Phase": "Phase 0", "Feature ID": "P0-01", "Feature": "Test feature",
                "Client": client, "Capability score": "2", "Workflow score": "2",
                "API/data score": "2", "Security/privacy score": "2",
                "Reliability score": "2", "UX/accessibility score": "2",
            })
        return rows

    def test_weighted_score_uses_approved_dimension_weights(self):
        self.assertEqual(weighted_score([(4, 0.30), (0, 0.70)]), 30.0)

    def test_calculates_balanced_three_client_matrix(self):
        with tempfile.TemporaryDirectory() as directory:
            result = calculate(load_matrix(self.write_matrix(directory, self.base_rows())))
        self.assertEqual(result["feature_count"], 1)
        self.assertEqual(result["row_count"], 3)
        self.assertEqual(result["overall_weighted_score_percent"], 50.0)
        self.assertEqual(result["evidence_coverage_percent"], 100.0)
        self.assertEqual(result["status"], "RED")

    def test_critical_p0_override_requires_security_score_three(self):
        rows = self.base_rows()
        for row in rows:
            row["Security/privacy score"] = "2"
        with tempfile.TemporaryDirectory() as directory:
            result = calculate(
                load_matrix(self.write_matrix(directory, rows)), {"P0-01"}
            )
        self.assertEqual(result["critical_p0_security_below_3"], ["P0-01"])
        self.assertEqual(result["status"], "RED")

    def test_rejects_missing_client_row(self):
        rows = self.base_rows()[:-1]
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(ValueError, "exactly one row"):
                load_matrix(self.write_matrix(directory, rows))


if __name__ == "__main__":
    unittest.main()
