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

    def write_inventory(self, directory: str, feature: str = "Test feature") -> Path:
        path = Path(directory) / "inventory.csv"
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=["Phase", "Feature ID", "Feature"])
            writer.writeheader()
            writer.writerow({"Phase": "Phase 0", "Feature ID": "P0-01", "Feature": feature})
        return path

    def base_rows(self) -> list[dict[str, str]]:
        rows = []
        for client in ("Android", "Web", "iOS"):
            row = {
                "Phase": "Phase 0", "Feature ID": "P0-01", "Feature": "Test feature",
                "Client": client, "Capability score": "2", "Workflow score": "2",
                "API/data score": "2", "Security/privacy score": "2",
                "Reliability score": "2", "UX/accessibility score": "2",
            }
            for dimension in (
                "Capability", "Workflow", "API/data", "Security/privacy",
                "Reliability", "UX/accessibility",
            ):
                row[f"{dimension} rationale"] = "Synthetic test evidence."
            rows.append(row)
        return rows

    def test_weighted_score_uses_approved_dimension_weights(self):
        self.assertEqual(weighted_score([(4, 0.30), (0, 0.70)]), 30.0)

    def test_calculates_balanced_three_client_matrix(self):
        with tempfile.TemporaryDirectory() as directory:
            matrix = self.write_matrix(directory, self.base_rows())
            inventory = self.write_inventory(directory)
            result = calculate(load_matrix(matrix, inventory))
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
            matrix = self.write_matrix(directory, rows)
            inventory = self.write_inventory(directory)
            result = calculate(load_matrix(matrix, inventory), {"P0-01"})
        self.assertEqual(result["critical_p0_security_below_3"], ["P0-01"])
        self.assertEqual(result["status"], "RED")

    def test_non_applicable_client_does_not_trigger_critical_override(self):
        rows = self.base_rows()
        for row in rows:
            if row["Client"] != "Android":
                row["Security/privacy score"] = "N/A"
                row["Security/privacy rationale"] = "Feature is not applicable to this client."
            else:
                row["Security/privacy score"] = "3"
        with tempfile.TemporaryDirectory() as directory:
            matrix = self.write_matrix(directory, rows)
            inventory = self.write_inventory(directory)
            result = calculate(load_matrix(matrix, inventory), {"P0-01"})
        self.assertEqual(result["critical_p0_security_below_3"], [])

    def test_rejects_missing_client_row(self):
        rows = self.base_rows()[:-1]
        with tempfile.TemporaryDirectory() as directory:
            matrix = self.write_matrix(directory, rows)
            inventory = self.write_inventory(directory)
            with self.assertRaisesRegex(ValueError, "exactly one row"):
                load_matrix(matrix, inventory)

    def test_rejects_feature_title_drift_from_inventory(self):
        rows = self.base_rows()
        rows[0]["Feature"] = "Different feature title"
        with tempfile.TemporaryDirectory() as directory:
            matrix = self.write_matrix(directory, rows)
            inventory = self.write_inventory(directory)
            with self.assertRaisesRegex(ValueError, "inventory mismatch"):
                load_matrix(matrix, inventory)

    def test_rejects_blank_score_instead_of_treating_it_as_na(self):
        rows = self.base_rows()
        rows[0]["Capability score"] = ""
        with tempfile.TemporaryDirectory() as directory:
            matrix = self.write_matrix(directory, rows)
            inventory = self.write_inventory(directory)
            with self.assertRaisesRegex(ValueError, "invalid Capability score"):
                load_matrix(matrix, inventory)

    def test_requires_rationale_for_numeric_score(self):
        rows = self.base_rows()
        rows[0]["Capability rationale"] = ""
        with tempfile.TemporaryDirectory() as directory:
            matrix = self.write_matrix(directory, rows)
            inventory = self.write_inventory(directory)
            with self.assertRaisesRegex(ValueError, "Capability rationale is required"):
                load_matrix(matrix, inventory)

    def test_recalculates_canonical_519_cell_historical_baseline(self):
        repository_root = Path(__file__).resolve().parents[2]
        matrix = repository_root / "trackers/archive/parity-scorecard-baseline.csv"
        inventory = repository_root / "trackers/archive/master-feature-inventory.csv"
        rows = load_matrix(matrix, inventory)
        result = calculate(rows, {"P0-19"})

        self.assertEqual(result["feature_count"], 173)
        self.assertEqual(result["row_count"], 519)
        self.assertEqual(result["applicable_dimension_cells"], 3066)
        self.assertEqual(result["cells_scoring_at_least_2"], 101)
        self.assertEqual(result["overall_weighted_score_percent"], 25.74)
        self.assertEqual(result["evidence_coverage_percent"], 3.29)
        self.assertEqual(result["critical_p0_security_below_3"], ["P0-19"])
        self.assertEqual(result["status"], "RED")


if __name__ == "__main__":
    unittest.main()
