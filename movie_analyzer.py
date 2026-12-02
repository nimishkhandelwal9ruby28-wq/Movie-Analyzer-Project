"""Analyze movie ratings from the official IMDb TSV datasets.

Place ``title.basics.tsv.gz`` and ``title.ratings.tsv.gz`` beside this file,
then run ``python3 movie_analyzer.py``.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


class IMDbMovieAnalyzer:
    """Load, summarize, rank, and visualize IMDb feature-film ratings."""

    def __init__(self, basics_path: str | Path | None = None,
                 ratings_path: str | Path | None = None) -> None:
        project_dir = Path(__file__).resolve().parent
        self.basics_path = Path(basics_path) if basics_path is not None else project_dir / "title.basics.tsv.gz"
        self.ratings_path = Path(ratings_path) if ratings_path is not None else project_dir / "title.ratings.tsv.gz"
        self.data = pd.DataFrame()

    def load_and_merge_data(self) -> pd.DataFrame:
        """Load, clean, and inner-merge feature films with their ratings."""
        try:
            basics = pd.read_csv(
                self.basics_path, sep="\t", na_values="\\N",
                usecols=["tconst", "titleType", "primaryTitle", "genres"],
            )
            ratings = pd.read_csv(
                self.ratings_path, sep="\t", na_values="\\N",
                usecols=["tconst", "averageRating", "numVotes"],
            )
            basics = basics.loc[basics["titleType"] == "movie"].copy()
            basics = basics.dropna(subset=["tconst", "primaryTitle", "genres"])
            basics = basics.drop_duplicates(subset=["tconst"])
            ratings = ratings.dropna(subset=["tconst", "averageRating", "numVotes"]).copy()
            ratings["averageRating"] = pd.to_numeric(ratings["averageRating"], errors="raise")
            ratings["numVotes"] = pd.to_numeric(ratings["numVotes"], errors="raise")
            if not (ratings["averageRating"].between(1, 10).all()
                    and np.isfinite(ratings["numVotes"]).all()
                    and ratings["numVotes"].ge(0).all()
                    and ratings["numVotes"].mod(1).eq(0).all()):
                raise ValueError("Ratings must be between 1 and 10; vote counts must be non-negative integers.")
            ratings = ratings.drop_duplicates(subset=["tconst"])
            # Validate one-to-one IDs so duplicated source rows cannot inflate totals.
            merged = basics.merge(ratings, on="tconst", how="inner", validate="one_to_one")
            if merged.empty:
                raise ValueError("No rated movies remain after cleaning and merging the datasets.")
            self.data = merged
            return self.data
        except FileNotFoundError as error:
            raise FileNotFoundError(
                "IMDb data files were not found. Download title.basics.tsv.gz and "
                "title.ratings.tsv.gz from https://datasets.imdbws.com/ and place "
                "them in the project directory."
            ) from error
        except pd.errors.EmptyDataError as error:
            raise ValueError("One of the IMDb data files is empty.") from error
        except ValueError:
            raise
        except Exception as error:
            raise RuntimeError(f"Unexpected error while loading IMDb data: {error}") from error

    def _require_data(self) -> pd.DataFrame:
        if self.data.empty:
            return self.load_and_merge_data()
        return self.data

    def get_rating_summary(self) -> dict[str, float]:
        """Return descriptive statistics for average ratings."""
        ratings = self._require_data()["averageRating"].to_numpy(dtype=float)
        if ratings.size == 0:
            raise ValueError("No movie ratings are available for analysis.")
        return {
            "mean": float(np.mean(ratings)),
            "median": float(np.median(ratings)),
            "standard_deviation": float(np.std(ratings)),
            "minimum": float(np.min(ratings)),
            "maximum": float(np.max(ratings)),
            "25th_percentile": float(np.percentile(ratings, 25)),
            "75th_percentile": float(np.percentile(ratings, 75)),
        }

    def get_top_rated_movies(self, min_ratings: int = 50, top_n: int = 10) -> pd.DataFrame:
        """Return highly rated movies after applying a minimum vote threshold."""
        if not isinstance(top_n, int) or top_n < 1:
            raise ValueError("top_n must be a positive integer.")
        if not isinstance(min_ratings, int) or min_ratings < 0:
            raise ValueError("min_ratings must be a non-negative integer.")
        data = self._require_data()
        selected = data.loc[data["numVotes"] >= min_ratings]
        return (selected.sort_values(["averageRating", "numVotes"], ascending=[False, False])
                [["primaryTitle", "averageRating", "numVotes"]].head(top_n).reset_index(drop=True))

    def get_most_rated_genres(self, top_n: int = 10) -> pd.DataFrame:
        """Aggregate vote volume and movie count by genre using explicit iteration."""
        if not isinstance(top_n, int) or top_n < 1:
            raise ValueError("top_n must be a positive integer.")
        totals: dict[str, dict[str, int]] = {}
        for row in self._require_data().itertuples(index=False):
            genre_text = row.genres
            if isinstance(genre_text, str):
                for genre in dict.fromkeys(part.strip() for part in genre_text.split(",")):
                    if genre:
                        if genre not in totals:
                            totals[genre] = {"total_numVotes": 0, "movie_count": 0}
                        totals[genre]["total_numVotes"] += int(row.numVotes)
                        totals[genre]["movie_count"] += 1
        if not totals:
            return pd.DataFrame(columns=["genre", "total_numVotes", "movie_count"])
        result = pd.DataFrame.from_dict(totals, orient="index").reset_index()
        result = result.rename(columns={"index": "genre"})
        return result.sort_values("total_numVotes", ascending=False).head(top_n).reset_index(drop=True)

    def plot_visualizations(self, output_path: str | Path = "imdb_analysis_charts.png",
                            chart: str = "all") -> plt.Figure:
        """Save one selected chart, or the combined notebook figure, at 300 DPI."""
        if chart not in {"all", "distribution", "movies", "genres"}:
            raise ValueError("Unknown chart selection.")
        selected = ["distribution", "movies", "genres"] if chart == "all" else [chart]
        figure, axes = plt.subplots(len(selected), 1, figsize=(13, 6 * len(selected)),
                                    constrained_layout=True, squeeze=False)
        try:
            for name, axis in zip(selected, axes[:, 0]):
                self._draw_chart(name, axis)
            figure.savefig(output_path, dpi=300, bbox_inches="tight")
        except BaseException:
            # Release the figure even when drawing, saving, or user interruption fails.
            plt.close(figure)
            raise
        return figure

    def _draw_chart(self, chart: str, axis: plt.Axes) -> None:
        """Draw only the requested feature on the supplied axes."""
        if chart == "distribution":
            data = self._require_data()
            summary = self.get_rating_summary()
            axis.hist(data["averageRating"], bins=20, color="#4472C4", edgecolor="white")
            axis.axvline(summary["mean"], color="#C00000", linestyle="--", label=f"Mean: {summary['mean']:.2f}")
            axis.axvline(summary["median"], color="#70AD47", linestyle=":", linewidth=2, label=f"Median: {summary['median']:.2f}")
            axis.set(title="IMDb Movie Rating Distribution", xlabel="Average rating", ylabel="Number of movies")
            axis.legend()
        elif chart == "movies":
            movies = self.get_top_rated_movies().iloc[::-1]
            positions = np.arange(len(movies))
            bars = axis.barh(positions, movies["averageRating"], color="#ED7D31")
            axis.set_yticks(positions, labels=movies["primaryTitle"])
            axis.set(title="Top 10 Highest-Rated Movies (at least 50 votes)", xlabel="Average rating", ylabel="Movie", xlim=(0, 10.6))
            for bar, score in zip(bars, movies["averageRating"]):
                axis.text(bar.get_width() + 0.05, bar.get_y() + bar.get_height() / 2, f"{score:.1f}", va="center")
        else:
            genres = self.get_most_rated_genres()
            axis.bar(genres["genre"], genres["total_numVotes"], color="#A5A5A5")
            axis.set(title="Top 10 Most-Rated Genres by Total Vote Volume", xlabel="Genre", ylabel="Total votes")
            axis.tick_params(axis="x", rotation=35)


def main() -> None:
    """Offer individual features, loading the dataset only when first needed."""
    parser = argparse.ArgumentParser(description="Analyze IMDb movie ratings.")
    parser.add_argument("--basics", help="Basics dataset (defaults to the file beside this script)")
    parser.add_argument("--ratings", help="Ratings dataset (defaults to the file beside this script)")
    parser.add_argument("--charts", help="Optional output filename for the selected chart")
    args = parser.parse_args()
    analyzer = IMDbMovieAnalyzer(args.basics, args.ratings)
    while True:
        print("\nIMDb Movie Analyzer\n"
              "1. Rating summary\n2. Top-rated movies\n3. Most-rated genres\n"
              "4. Rating distribution chart\n5. Top-rated movies chart\n"
              "6. Most-rated genres chart\n0. Exit")
        try:
            choice = input("Choose a feature (0-6): ").strip()
            if choice == "0":
                break
            if choice not in {"1", "2", "3", "4", "5", "6"}:
                print("Please enter a number from 0 to 6.")
                continue
            if analyzer.data.empty:
                print("Loading IMDb data; subsequent features will reuse it...")
                analyzer.load_and_merge_data()
            if choice == "1":
                print(pd.Series(analyzer.get_rating_summary()).to_string())
            elif choice == "2":
                print(analyzer.get_top_rated_movies().to_string(index=False))
            elif choice == "3":
                print(analyzer.get_most_rated_genres().to_string(index=False))
            else:
                chart = {"4": "distribution", "5": "movies", "6": "genres"}[choice]
                output = args.charts or f"imdb_{chart}.png"
                figure = analyzer.plot_visualizations(output, chart=chart)
                print(f"Saved chart to {output}")
                try:
                    if plt.get_backend().lower() not in {"agg", "pdf", "svg", "ps"}:
                        print("Close the chart window to return to the menu.")
                        plt.show(block=True)
                finally:
                    plt.close(figure)
        except (EOFError, KeyboardInterrupt):
            print("\nExiting IMDb Movie Analyzer.")
            break
        except (OSError, pd.errors.EmptyDataError, ValueError, RuntimeError) as error:
            print(f"Feature could not be completed: {error}")


if __name__ == "__main__":
    main()
