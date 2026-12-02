# IMDb Movie Rating Analysis

## Problem objective

This project analyzes ratings for IMDb feature films using the official `title.basics.tsv.gz` and `title.ratings.tsv.gz` datasets. It answers three practical questions: how ratings are distributed, which movies rank highest after a minimum-vote filter, and which genres receive the most total audience votes.

## Method and architecture

`IMDbMovieAnalyzer` owns the complete workflow: it loads compressed TSV files with pandas, keeps `titleType == "movie"`, removes missing and duplicate records, and performs an inner join on `tconst`. NumPy calculates descriptive statistics. Pandas sorting ranks movies, while an explicit row loop splits multi-genre strings and accumulates vote totals and movie counts. Matplotlib creates one combined, 300-DPI PNG containing a histogram, a horizontal movie bar chart, and a genre vote-volume chart.

## Setup and use

```bash
python3 -m pip install pandas numpy matplotlib jupyter
```

Download the two official files from <https://datasets.imdbws.com/> into this directory, then run:

```bash
python3 movie_analyzer.py
jupyter notebook IMDb_Movie_Analysis.ipynb
```

The command-line script prints tables and saves `imdb_analysis_charts.png`. The notebook is ready to rerun with the same files.

## Data-driven insights

For the downloaded snapshot, 341,003 rated feature films were analyzed. The mean rating is 6.147, the median is 6.2, the standard deviation is 1.376, and the interquartile range is 5.3–7.1. The mean being slightly below the median indicates a modest lower-rating tail rather than a perfectly symmetric distribution. The `numVotes >= 50` rule reduces small-sample bias: a movie with only a handful of unusually positive votes is not allowed to outrank broadly evaluated films. Genre totals measure engagement rather than just the number of titles: Drama leads with 658,792,310 total votes, ahead of Action with 396,975,383, so audience volume is not the same as movie count.

## Viva preparation

**Why use an inner join on `tconst`?** It keeps only titles that are present in both the cleaned movie-basics table and the ratings table. An outer join would retain unmatched titles and introduce rows without the fields needed for rating analysis.

**How are multi-genre strings handled?** Each non-missing `genres` value is split on commas. Every genre receives that movie's `numVotes`, and its movie count increases by one. This means a multi-genre movie contributes to each of its listed genres.

**Histogram versus bar chart?** A histogram groups numeric ratings into continuous bins to show a distribution. A bar chart compares named categories such as movie titles or genres.

**How efficient is large-file loading?** The loader reads compressed files directly, selects only required columns, filters before merging, and uses an inner join. Memory use is still proportional to the selected rows, so very large-scale production work could use chunks, a columnar database, or an out-of-core tool.
