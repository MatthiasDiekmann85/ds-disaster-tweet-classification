import csv
import json
import unittest
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


class PortfolioRepositoryContractTests(unittest.TestCase):
    def test_notebook_is_valid_and_contains_no_error_outputs(self):
        notebook_path = REPOSITORY_ROOT / "notebooks" / "nlp_disaster_tweets.ipynb"
        notebook = json.loads(notebook_path.read_text(encoding="utf-8"))

        self.assertEqual(notebook["nbformat"], 4)
        error_outputs = [
            output
            for cell in notebook["cells"]
            for output in cell.get("outputs", [])
            if output.get("output_type") == "error"
        ]
        self.assertEqual(error_outputs, [])

    def test_published_holdout_recall_matches_confusion_matrix(self):
        metrics_path = REPOSITORY_ROOT / "results" / "metrics.json"
        confusion_path = REPOSITORY_ROOT / "results" / "confusion_matrix_holdout.csv"

        metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
        with confusion_path.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))

        true_positive = int(rows[1]["pred_1"])
        false_negative = int(rows[1]["pred_0"])
        recall = true_positive / (true_positive + false_negative)

        self.assertAlmostEqual(
            recall,
            metrics["holdout"]["recall_target_1"],
            places=12,
        )

    def test_notebook_does_not_publish_private_course_links(self):
        notebook_path = REPOSITORY_ROOT / "notebooks" / "nlp_disaster_tweets.ipynb"
        notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
        notebook_sources = "\n".join(
            "".join(cell.get("source", [])) for cell in notebook["cells"]
        )

        self.assertNotIn("drive.google.com", notebook_sources)
        self.assertNotIn("Kurs-Download", notebook_sources)

    def test_notebook_does_not_embed_row_level_tweets_or_predictions(self):
        notebook_path = REPOSITORY_ROOT / "notebooks" / "nlp_disaster_tweets.ipynb"
        notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
        cells_by_id = {cell.get("id"): cell for cell in notebook["cells"]}
        redacted_cell_ids = {
            "L4XGNctQWUcJ",
            "j2-cmNEqbFhF",
            "Gaz0sJdYcCsI",
            "QYf528zHYYe1",
            "HN4tSwUBd6Uy",
            "H3T9YE75W2iy",
            "Ws9fic76oDXW",
        }

        self.assertTrue(redacted_cell_ids.issubset(cells_by_id))
        for cell_id in redacted_cell_ids:
            self.assertEqual(cells_by_id[cell_id].get("outputs", []), [])

    def test_private_and_row_level_data_are_not_in_public_tree(self):
        forbidden_names = {
            "Bewertung.txt",
            "artifacts_export.zip",
            "train.csv",
            "test_predictions.csv",
            "oof_predictions_train.csv",
        }
        published_names = {path.name for path in REPOSITORY_ROOT.rglob("*") if path.is_file()}

        self.assertTrue(forbidden_names.isdisjoint(published_names))


if __name__ == "__main__":
    unittest.main()
