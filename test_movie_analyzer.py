"""Regression checks using tiny fixtures, without downloading IMDb again."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from movie_analyzer import IMDbMovieAnalyzer


class AnalyzerTests(unittest.TestCase):
    def fixture(self, folder: str, matching: bool = True) -> IMDbMovieAnalyzer:
        basics = Path(folder) / "basics.tsv.gz"
        ratings = Path(folder) / "ratings.tsv.gz"
        pd.DataFrame({"tconst": ["tt1", None], "titleType": ["movie"] * 2,
                      "primaryTitle": ["Example", "Missing ID"],
                      "genres": ["Drama,Comedy", "Drama"]}).to_csv(basics, sep="\t", index=False)
        pd.DataFrame({"tconst": ["tt1" if matching else "tt2", "tt1" if matching else "tt2", None],
                      "averageRating": [8.0, 8.0, 9.0],
                      "numVotes": [100, 100, 50]}).to_csv(ratings, sep="\t", index=False)
        return IMDbMovieAnalyzer(basics, ratings)

    def test_merge_removes_duplicate_and_missing_ids(self):
        with tempfile.TemporaryDirectory() as folder:
            analyzer = self.fixture(folder)
            self.assertEqual(len(analyzer.load_and_merge_data()), 1)
            self.assertEqual(analyzer.get_rating_summary()["mean"], 8.0)
            self.assertEqual(analyzer.get_most_rated_genres()["total_numVotes"].tolist(), [100, 100])

    def test_no_matching_movies_has_clear_error(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaisesRegex(ValueError, "No.*movie"):
                self.fixture(folder, matching=False).get_most_rated_genres()

    def test_default_paths_are_beside_script(self):
        self.assertTrue(IMDbMovieAnalyzer().basics_path.is_absolute())

    def test_failed_chart_save_closes_figure(self):
        analyzer = IMDbMovieAnalyzer()
        analyzer.data = pd.DataFrame({"averageRating": [8.0]})
        before = plt.get_fignums()
        with patch("matplotlib.figure.Figure.savefig", side_effect=PermissionError("read only")):
            with self.assertRaises(PermissionError):
                analyzer.plot_visualizations(chart="distribution")
        self.assertEqual(plt.get_fignums(), before)

    def test_each_chart_and_combined_notebook_chart(self):
        with tempfile.TemporaryDirectory() as folder:
            analyzer = self.fixture(folder)
            analyzer.load_and_merge_data()
            for chart in ("distribution", "movies", "genres", "all"):
                output = Path(folder) / f"{chart}.png"
                figure = analyzer.plot_visualizations(output, chart=chart)
                self.assertEqual(len(figure.axes), 3 if chart == "all" else 1)
                self.assertGreater(output.stat().st_size, 0)
                plt.close(figure)


if __name__ == "__main__":
    unittest.main()
