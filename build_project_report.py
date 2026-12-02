from pathlib import Path
from xml.dom import minidom
import zipfile, json, io, copy, textwrap
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image

ROOT = Path(__file__).resolve().parent
SOURCE = Path(r'C:\Users\shaksham\Downloads\Sample_Project_Report_BTech_CSE.docx')
OUTPUT = ROOT / 'IMDb_Movie_Analyzer_Project_Report.docx'
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
archive = zipfile.ZipFile(SOURCE)
doc = minidom.parseString(archive.read('word/document.xml'))
body = doc.getElementsByTagName('w:body')[0]
paras = []
for child in body.childNodes:
    if child.nodeName == 'w:p': paras.append(child)
    elif child.nodeName == 'w:tbl':
        for tr in child.childNodes:
            if tr.nodeName != 'w:tr': continue
            for tc in tr.childNodes:
                if tc.nodeName == 'w:tc':
                    paras.extend(p for p in tc.childNodes if p.nodeName == 'w:p')
assert len(paras) == 780
original_props = [tuple(n.toxml() for n in p.getElementsByTagName('w:pPr')) for p in paras]
changes = {}
def put(i, text): changes[i] = text
def seq(i, values):
    for j, value in enumerate(values): put(i+j,value)

title = 'IMDb Movie Analyzer: Movie Rating Analysis Using Python'
put(1,title)
put(3,'Team ID- __________')
put(6,'Semester-__________')
seq(10,['Nimish Khandelwal (2601730112)','Ankur Dey (__________)','mona (__________)','atika (__________)',''])
put(23,'December 2026')
seq(28,['Nimish Khandelwal','Roll No: 2601730112'])
seq(31,['Ankur Dey','Roll No: __________'])
seq(34,['mona','Roll No: __________'])
seq(37,['atika','Roll No: __________','','',''])
put(45,f'This is to certify that the Project Report entitled, “{title}” submitted by Nimish Khandelwal (2601730112), Ankur Dey (__________), mona (__________) and atika (__________) to K.R Mangalam University, Gurugram, India, is a record of Capstone project work for course Programming for Problem Solving Using Python (CSE 101) carried out by them under my supervision and guidance and is worthy of consideration for the partial fulfilment of the degree of Bachelor of Technology in Computer Science and Engineering of the University.')
seq(98,[
'Large movie datasets contain useful information about audience ratings, but individual title pages and raw tabular files do not provide a concise view of the whole collection. IMDb Movie Analyzer is a Python project that reads the official IMDb title basics and ratings datasets, selects feature films, and produces descriptive statistics, movie rankings and genre-level vote summaries.',
'The application uses pandas to read compressed TSV files, clean missing and duplicate records, and join titles with ratings through the unique tconst identifier. NumPy computes numerical summaries, while Matplotlib produces a rating histogram and bar charts. A menu-driven command-line interface offers six features and reuses the loaded data for subsequent requests. Input validation and exception handling provide clear feedback for invalid data and file errors.',
'A verification run on the supplied local datasets retained 341,003 rated movies. The mean rating was 6.147, the median was 6.2, and the population standard deviation was 1.376. All five supplied automated regression tests passed. This report describes the requirements, architecture, implementation, measured results and limitations. Rankings represent this dataset snapshot and the project’s filtering rule; they are not the official IMDb Top 250.',
'KEYWORDS: IMDb, Python, pandas, NumPy, Matplotlib, movie ratings, data analysis, visualisation'])
seq(105,[
'Movies are described by many attributes, including title, genre, audience rating and vote count. Comparing thousands of films manually is difficult because a high rating may be based on very few votes and a single film may belong to several genres. A reproducible data-processing workflow helps separate these different measures and makes the resulting comparisons easier to interpret.',
'IMDb Movie Analyzer is a local Python application that converts two official IMDb datasets into useful summaries. Users can inspect the distribution of ratings, identify highly rated films with a minimum vote count, and compare genres by total audience vote volume. Charts complement the tabular output and can be saved for reports or presentations.',
'The project applies Python functions, classes, loops, dictionaries, exception handling and file processing. It also demonstrates relational joins, numerical statistics, data visualisation and automated testing using familiar scientific Python libraries.'])
seq(110,[
'Load movie data – read compressed IMDb title basics and ratings datasets using only the required columns.',
'Clean and validate records – remove missing and duplicate identifiers, retain feature films and check rating and vote ranges.',
'Summarise ratings – calculate mean, median, population standard deviation, minimum, maximum and quartiles.',
'Rank movies – select films with at least 50 votes by default and sort by average rating, then vote count.',
'Analyse genres – split multi-genre values and accumulate total votes and movie counts for each genre.',
'Present results – provide a reusable command-line menu, readable tables, saved charts and regression tests.'])
seq(117,[
'The project is intended for students and users who want to explore movie-rating data on a local computer. It works with downloaded IMDb datasets and focuses on the relationship between title metadata, average ratings and audience vote counts.',
'In scope – compressed TSV input, feature-film filtering, data cleaning, descriptive statistics, top-movie rankings, genre aggregation, menu interaction and PNG chart export.',
'Out of scope – personalised recommendations, sentiment analysis, streaming availability, user accounts, web hosting, rating prediction and automatic dataset updates.',
'The focused scope supports a complete data-analysis workflow in one Python class. Extensions such as year-wise comparisons and stronger ranking methods can be added without changing the basic input model.'])
put(128,'The problem addressed by this project is to turn large, separate IMDb metadata and ratings files into consistent, interpretable movie-level analysis. Raw files contain non-movie titles, missing values and records that must be matched by identifier. A useful solution must clean the inputs, avoid duplicate contributions, distinguish rating from voting volume, and present both statistical and visual results through a simple interface.')
put(130,'Common approaches to exploring movie data include browsing title pages, using spreadsheets and writing isolated analysis scripts. Table 1 compares these approaches with the implemented analyzer.')
put(131,'Table 1. Comparison of movie-analysis approaches')
seq(135,['Individual title pages','Convenient for one movie','Manual comparisons do not scale','Spreadsheet analysis','Familiar filters and formulas','Large files and repeatable cleaning require care','Published ranking lists','Quick overview of selected titles','Selection rules may differ from this project','One-off analysis scripts','Flexible calculations','Repeated setup and inconsistent validation','IMDb Movie Analyzer','Cleaning, summaries, rankings and charts','Requires local datasets and Python dependencies'])
seq(152,['Fragmented inputs – title metadata and ratings must be joined before analysis.','Missing data – incomplete identifiers or genres can distort results if handled inconsistently.','Small vote counts – a high score alone does not establish broad audience agreement.','Multi-genre titles – vote totals overlap across categories and need careful interpretation.'])
put(157,'The following comparison describes common analysis approaches and their practical tradeoffs. It is a design comparison, not a claim that a user survey was conducted.')
put(158,'Table 2. Characteristics of existing analysis approaches')
put(161,'Practical limitation')
seq(162,['Movie information websites','Search and display individual titles','Limited control over bulk calculations','Spreadsheet tools','Ad hoc filtering and charts','Manual steps can be hard to reproduce','Notebook workflows','Combine code, tables and explanations','Require familiarity with code execution','General data scripts','Automate repeated calculations','May lack a clear menu and error messages'])
put(175,'These tradeoffs motivate a lightweight local program with explicit validation, consistent filtering and a menu that exposes each analysis feature independently. The implementation prioritises repeatability and transparent calculations.')
put(177,'The design is feasible with a local Python environment and official downloadable data. Table 3 summarises the practical considerations; no cost survey or multi-user pilot is claimed.')
put(182,'Python, pandas, NumPy and Matplotlib provide the required file processing, statistics and plots. Available memory must accommodate the selected dataset columns.')
put(184,'The software libraries are open source. IMDb dataset use remains subject to IMDb’s published terms; downloading and local storage are required.')
put(186,'Users run a Python script and select options 0–6. After the first successful load, subsequent menu requests reuse the cleaned DataFrame.')
put(188,'The work can be divided into data loading, statistics, ranking, visualisation and testing. Section 6.5 gives suggested stages rather than an unverified completion history.')
put(191,'IMDb Movie Analyzer is organised around one analysis class and a command-line entry point. Five logical modules separate loading, statistics, ranking, genre aggregation and presentation.')
seq(195,['Data loading and validation','Read two compressed TSV files, retain movies, remove incomplete or duplicate records and merge on tconst.','Rating statistics','Compute mean, median, population standard deviation, minimum, maximum and quartiles.','Movie ranking','Apply the minimum-vote threshold and sort by rating and vote count.','Genre aggregation','Split genre strings; accumulate full movie votes and movie counts for each distinct genre.','Menu and visualisation','Select an analysis feature, print tables or save and display a Matplotlib chart.'])
seq(207,['Lazy loading – the dataset is loaded only when a valid feature is first requested.','Minimum-vote filtering – movie rankings use at least 50 votes by default.','Visual summaries – histogram, horizontal movie bars and genre vote-volume bars are available separately.','Local processing – the program uses downloaded files and does not require accounts or bank details.'])
put(212,'The solution makes large datasets easier to inspect through a repeatable pipeline. Users can compare numerical summaries with plots, understand how rankings are calculated, and save figures for further discussion. Keeping each feature separate also makes the code easier to demonstrate and test.')
requirements=['Read title.basics.tsv.gz and title.ratings.tsv.gz from default or supplied paths.','Retain titleType equal to movie and exclude missing required values.','Remove duplicate tconst identifiers before a one-to-one inner merge.','Reject ratings outside 1–10 and invalid vote counts.','Return seven descriptive statistics for movie average ratings.','Return top N movies after applying a configurable minimum vote count.','Aggregate total votes and movie counts for every distinct listed genre.','Generate distribution, movie-ranking and genre-vote charts.','Save individual or combined charts as PNG figures at 300 DPI.','Provide menu options 0–6 and report recoverable feature errors.']
for i,t in zip(range(219,238,2),requirements): put(i,'The system shall '+t[0].lower()+t[1:])
put(243,'Data integrity')
put(244,'Validate numerical ranges and one-to-one identifiers; reject an empty merged dataset rather than presenting misleading results.')
put(246,'Select only needed columns, filter before merging and reuse loaded data. Runtime depends on dataset size, storage and available memory.')
put(248,'Provide numbered menu choices, clear column names and informative errors. Invalid choices should return to the menu.')
put(250,'Leave input datasets unchanged; close chart figures after failures and report missing or unreadable files.')
put(252,'Keep analysis methods separate, document their behaviour and verify important failure paths with automated tests.')
put(254,'Use pathlib and standard Python libraries with pandas, NumPy and Matplotlib. A graphical backend is needed only for interactive chart windows.')
put(257,'The user selects one of six analysis features or exits. Every analysis feature uses the same cleaned movie data, and chart operations also save an image. There are no administrator or authentication roles.')
put(259,'Figure 1. Use cases of IMDb Movie Analyzer')
put(260,'Table 7 describes the “View top-rated movies” use case, including the initial load and failure path.')
put(261,'Table 7. Use case description – View top-rated movies')
put(265,'UC-02 View top-rated movies')
put(269,'Python dependencies and both IMDb files are available.')
put(271,'1. User starts the program. 2. User selects option 2. 3. System loads and cleans data if needed. 4. Movies with at least 50 votes are selected. 5. System sorts by rating and vote count and prints the top ten.')
put(273,'If loading or validation fails, the program prints a feature error. If no movie meets the vote threshold, the ranking result is empty.')
put(275,'The ranking is displayed and the menu returns; successfully loaded data remains available for later features.')
seq(283,['Python','3.14.5 in the verification environment','Classes, file handling and command-line execution','pandas','Tabular processing','Read TSV files, clean records and merge tables','NumPy','Numerical analysis','Compute statistics and check finite values','Matplotlib','Charts and PNG export','Draw histograms and comparison bar charts','pathlib','Standard-library path handling','Resolve datasets relative to the script','argparse','Standard-library CLI parsing','Accept input paths and chart filename options','unittest','Automated regression tests','Run supplied tests and assertions','unittest.mock','Failure simulation','Simulate a chart save permission error','gzip-compressed TSV','Input data format','Read official datasets without manual extraction','VS Code','Development environment','Inspect and run the Python project','IMDb datasets','Source data','Provide title metadata, ratings and vote counts'])
put(318,'Hardware – a computer with sufficient disk space and RAM for the compressed source files and in-memory DataFrames. Exact minimum RAM was not benchmarked; large input files make memory capacity important.')
put(319,'Software – Python with pandas, NumPy and Matplotlib; a terminal; and the two IMDb TSV datasets. The verification run used Python 3.14.5. A notebook interface is optional.')
put(321,'Python and the standard library')
put(322,'Python provides the class and function structure of the project. pathlib resolves input paths beside the script, argparse accepts optional command-line arguments, and exception handling turns common failures into readable messages. The main function presents a loop that continues until the user exits or interrupts the program.')
put(323,'IMDb compressed TSV datasets')
put(324,'The title basics file supplies tconst, titleType, primaryTitle and genres. The ratings file supplies tconst, averageRating and numVotes. pandas reads the compressed files directly using a tab separator and treats the IMDb missing-value marker as missing data. A one-to-one inner merge retains only matched, cleaned movie records.')
put(326,'pandas supplies DataFrames for filtering, duplicate removal, joining and ranking. The analyzer selects only required columns, keeps feature films, and sorts eligible movies by rating and vote count. Genre summaries are assembled from an explicit dictionary-based loop and returned as a DataFrame.')
put(327,'NumPy and Matplotlib')
put(328,'NumPy calculates descriptive statistics from the averageRating array, including population standard deviation and quartiles. Matplotlib draws a 20-bin histogram, a horizontal bar chart for movies and a genre vote-volume chart. Figures are saved at 300 DPI, and the code closes figures when drawing or saving fails.')
put(329,'unittest and repeatable verification')
put(330,'The supplied unittest suite uses small temporary compressed TSV fixtures to test cleaning, merging, default paths and chart behaviour. A mocked save failure checks figure cleanup. These fixtures make regression testing fast without downloading the full IMDb datasets again.')
put(333,'The system has three logical layers within a local Python program: the command-line menu, the IMDbMovieAnalyzer methods and the source datasets. The class stores the merged DataFrame in memory. Presentation uses printed tables and Matplotlib figures rather than a browser or database server.')
put(335,'Figure 2. Logical architecture of IMDb Movie Analyzer')
put(337,'Data flows from the two compressed files into pandas, through filtering and validation, and into an inner join on tconst. The resulting movie DataFrame feeds rating statistics, ranking and genre aggregation. These outputs are printed or plotted, and chart files are written to disk.')
put(339,'Figure 3. Movie-analysis data flow')
put(340,'5.3  Data Model')
put(341,'The project uses source tables and an in-memory merged table rather than a relational database. Table 9 lists the principal structures and how identifiers or genre labels connect them.')
put(342,'Table 9. Data structures')
seq(346,['Title basics','tconst, titleType, primaryTitle, genres','One cleaned row per movie identifier','Title ratings','tconst, averageRating, numVotes','One cleaned rating row per identifier','Merged movies','tconst, titleType, primaryTitle, genres, averageRating, numVotes','One-to-one inner join on tconst','Genre totals','genre, total_numVotes, movie_count','Each movie contributes to each listed genre'])
put(359,'5.4  Data Relationships')
put(360,'The title identifier tconst connects a movie’s metadata to its rating and vote count. After duplicate removal, merge validation enforces a one-to-one match. A movie can have several genre labels, so genre aggregation expands its contribution across multiple categories; genre totals must not be treated as disjoint audience counts.')
put(362,'Figure 4. Source-table and genre relationships')
put(363,'5.5  Process Flow: Selecting a Feature')
put(364,'The program validates the menu choice before loading data. A valid feature triggers the first load when necessary, then computes its requested output. A recoverable error is printed and the menu continues. Exit, end-of-input and keyboard interruption terminate the loop.')
put(366,'Figure 5. Feature-selection process flow')
put(368,'The interface is a terminal menu with numerical choices. Its implementation follows these decisions:')
seq(369,['Independent features – options 1–3 print summaries, rankings and genre totals.','Separate charts – options 4–6 save and display the corresponding figure.','Clear feedback – loading, output filenames and feature errors are printed explicitly.','Repeat use – the menu returns after each operation and reuses the in-memory data.'])
put(373,'5.7  Menu Options and Command-Line Arguments')
put(374,'Table 10. User-facing commands')
seq(375,['Interface','Input','Purpose','Menu','1','Print rating summary','Menu','2','Print top-rated movies','Menu','3','Print most-rated genres','Menu','4','Save rating distribution chart','Menu','5','Save top-rated movies chart','Menu','6','Save genre vote-volume chart','Menu','0','Exit the application','Argument','--basics PATH','Choose title basics file','Argument','--ratings PATH','Choose title ratings file','Argument','--charts PATH','Choose chart output filename','Argument','--help','Display command-line usage'])
put(414,'The project contains a Python analyzer, a regression-test module, a companion notebook, datasets and generated charts. Table 11 records the supplied files and their responsibilities.')
seq(418,['movie_analyzer.py','Analysis class and interactive command-line menu','test_movie_analyzer.py','Five automated regression tests','IMDb_Movie_Analysis.ipynb','Companion notebook for analysis','README.md','Setup notes and project explanation','title.basics.tsv.gz','Movie identifiers, title types, titles and genres','title.ratings.tsv.gz','Average ratings and vote counts','imdb_distribution.png','Rating distribution chart','imdb_movies.png / imdb_genres.png','Movie ranking and genre charts','imdb_analysis_charts.png','Combined three-panel chart'])
put(438,'Data loading and merging')
put(439,'Listing 1 gives the central filtering and merge operations from the loader. Before these steps, read_csv selects required columns and recognises missing values. Rating ranges and vote counts are validated before the merge is accepted.')
put(440,'basics = basics.loc[basics["titleType"] == "movie"].copy()\nbasics = basics.dropna(subset=["tconst", "primaryTitle", "genres"])\nbasics = basics.drop_duplicates(subset=["tconst"])\nratings = ratings.dropna(\n    subset=["tconst", "averageRating", "numVotes"]).copy()\nratings = ratings.drop_duplicates(subset=["tconst"])\nmerged = basics.merge(ratings, on="tconst",\n                      how="inner", validate="one_to_one")\nif merged.empty:\n    raise ValueError("No rated movies remain after cleaning and merging the datasets.")\nself.data = merged')
put(441,'Listing 1. Filtering and one-to-one merge (loader excerpt)')
seq(442,['Rating statistics','The get_rating_summary method converts averageRating values to a NumPy array and returns seven named statistics. np.std uses its default ddof=0, so the reported standard deviation describes the population of retained movie ratings. Every retained movie has equal weight in this summary, regardless of vote count.','Top-rated movies','The ranking method validates top_n and min_ratings, filters numVotes against the threshold, and sorts by averageRating followed by numVotes in descending order. Defaults are ten movies and at least 50 votes. This is a transparent project ranking, not IMDb’s own ranking formula.','Genre vote aggregation','Each row’s genre text is split at commas and duplicate labels are removed within that row. A dictionary accumulates the movie’s entire numVotes and a movie count for each genre. Sorting by total_numVotes identifies the most-voted genres, which measures overlapping engagement rather than unique viewers.','Figure creation and cleanup','plot_visualizations accepts distribution, movies, genres or all. It draws only the requested plots, saves at 300 DPI and returns the figure. The caller closes figures after use, and the plotting method closes them before re-raising any drawing or saving failure.'])
put(450,'6.3  Local Execution and Reproducibility')
put(451,'Install pandas, NumPy and Matplotlib in a Python environment, place the two datasets beside the script, and run python movie_analyzer.py. Optional --basics and --ratings arguments select other paths. Run python -m unittest test_movie_analyzer -v to repeat the regression suite. No repository URL or deployed service was supplied.')
put(453,'The following excerpts illustrate statistics, ranking, genre aggregation and chart saving. They are selected from the supplied program; surrounding validation and error handling are described in the preceding sections.')
put(454,'ratings = self._require_data()["averageRating"].to_numpy(dtype=float)\nsummary = {\n    "mean": float(np.mean(ratings)),\n    "median": float(np.median(ratings)),\n    "standard_deviation": float(np.std(ratings)),\n    "minimum": float(np.min(ratings)),\n    "maximum": float(np.max(ratings)),\n    "25th_percentile": float(np.percentile(ratings, 25)),\n    "75th_percentile": float(np.percentile(ratings, 75)),\n}')
put(455,'Listing 2. Descriptive statistics (method excerpt)')
put(456,'data = self._require_data()\nselected = data.loc[data["numVotes"] >= min_ratings]\nreturn (selected.sort_values(\n    ["averageRating", "numVotes"], ascending=[False, False])\n    [["primaryTitle", "averageRating", "numVotes"]]\n    .head(top_n).reset_index(drop=True))')
put(457,'Listing 3. Movie ranking (method excerpt)')
put(458,'totals = {}\nfor row in self._require_data().itertuples(index=False):\n    if isinstance(row.genres, str):\n        for genre in dict.fromkeys(\n                part.strip() for part in row.genres.split(",")):\n            if genre:\n                if genre not in totals:\n                    totals[genre] = {"total_numVotes": 0, "movie_count": 0}\n                totals[genre]["total_numVotes"] += int(row.numVotes)\n                totals[genre]["movie_count"] += 1')
put(459,'Listing 4. Genre accumulation (method excerpt)')
put(460,'try:\n    for name, axis in zip(selected, axes[:, 0]):\n        self._draw_chart(name, axis)\n    figure.savefig(output_path, dpi=300, bbox_inches="tight")\nexcept BaseException:\n    plt.close(figure)\n    raise\nreturn figure')
put(461,'Listing 5. Saving and cleaning up figures (method excerpt)')
put(463,'Figure 6 presents a suggested sequence of six project stages: requirements, data preparation, analysis, visualisation, testing and documentation. It is a planning guide; actual development dates were not provided.')
put(465,'Figure 6. Suggested project stages')
put(467,'Table 12. Proposed work distribution (to be confirmed by the team)')
seq(470,['Nimish Khandelwal','Data loading, validation and integration','Ankur Dey','Rating statistics and movie ranking','mona','Genre aggregation and charts','atika','Testing, report preparation and demonstration','',''])
put(482,'The figures below show generated project charts and rendered text from verified program outputs. Text panels reproduce output for readability; they are not screenshots of a deployed web application. All statistical values refer to the supplied local dataset snapshot.')
for i,t in {484:'Figure 7. Command-line menu',486:'Figure 8. Rating summary output',488:'Figure 9. Top-rated movie output',490:'Figure 10. Genre vote totals',492:'Figure 11. Movie rating distribution',494:'Figure 12. Top-rated movie chart',496:'Figure 13. Genre vote-volume chart',498:'Figure 14. Automated regression-test result'}.items(): put(i,t)
put(501,'Verification included running the five existing unittest cases on temporary fixtures and executing the analyzer on the supplied full IMDb datasets. The fixtures cover cleaning, unmatched identifiers, path resolution, chart saving and figure cleanup. No user-acceptance pilot or production deployment was evaluated.')
tests=[('TC-01','Missing and duplicate identifiers','One matched movie; mean 8.0; genre totals [100, 100]','Pass'),('TC-02','No matching movie identifiers','Clear ValueError with no movie result','Pass'),('TC-03','Default dataset paths','Basics path resolves to an absolute path','Pass'),('TC-04','Chart save raises PermissionError','Figure count returns to its previous value','Pass'),('TC-05','Each chart and combined chart','Non-empty image files; one or three axes','Pass')]
for j,row in enumerate(tests): seq(507+j*4,row)
# Remove unused rows from the sample’s larger test table.
remove_rows = list(range(527,603,4))
seq(608,['Cleaning and merging','2','2','Default paths','1','1','Save-error cleanup','1','1','Chart generation','1','1'])
remove_rows += [620,623]
seq(627,['5','5'])
put(631,'All five existing regression tests passed in 2.682 seconds in this environment. A separate full-dataset run retained 341,003 movies and took approximately 24.457 seconds to load and merge. The mean was 6.146789, the median was 6.2 and the population standard deviation was 1.376313. These measurements describe one run on the supplied snapshot.')
put(632,'Table 15. Verified dataset results')
seq(635,['Rated movies retained','341,003','Mean / median rating','6.146789 / 6.2','Population standard deviation','1.376313','First / third quartile','5.3 / 7.1','Minimum / maximum rating','1.0 / 10.0'])
put(647,'Listing 6 reproduces two checks from the supplied regression suite. Temporary fixtures verify merge behaviour and explicit assertions check the numerical and genre results. Additional tests cover path resolution and chart success and failure paths.')
put(648,'def test_merge_removes_duplicate_and_missing_ids(self):\n    with tempfile.TemporaryDirectory() as folder:\n        analyzer = self.fixture(folder)\n        self.assertEqual(len(analyzer.load_and_merge_data()), 1)\n        self.assertEqual(analyzer.get_rating_summary()["mean"], 8.0)\n        self.assertEqual(\n            analyzer.get_most_rated_genres()["total_numVotes"].tolist(),\n            [100, 100])\n\ndef test_no_matching_movies_has_clear_error(self):\n    with tempfile.TemporaryDirectory() as folder:\n        with self.assertRaisesRegex(ValueError, "No.*movie"):\n            self.fixture(folder, matching=False).get_most_rated_genres()')
put(649,'Listing 6. Existing unittest checks (test_movie_analyzer.py)')
put(651,'A single local timing was captured for the full data-loading and merging step. The test-runner timing is also recorded below. No repeated benchmark, peak-memory measurement or cross-device comparison was performed, so these figures are observations rather than performance guarantees.')
put(652,'Table 16. Verification measurements')
seq(653,['Operation','Observed value','Interpretation','Load and merge','24.457 seconds','One full-dataset run','Regression suite','2.682 seconds','Five tests passed','Movies retained','341,003','After cleaning and inner join','Peak memory','Not measured','Requires separate profiling'])
put(669,'8.5  Interpretation of Results')
put(670,'The following observations follow from the computed results. The rating distribution describes movie averages, while genre totals count each movie in every listed genre. No user-feedback scores were collected for this report.')
put(671,'Table 17. Interpretation of analysis outputs')
seq(672,['Measure','Observation','Mean versus median','6.147 is slightly below 6.2','Middle 50% of ratings','Between 5.3 and 7.1','Leading genre by votes','Drama: 658,792,310','Second genre by votes','Action: 396,975,383','Ranking threshold','At least 50 votes per movie'])
put(685,'A vote threshold removes very lightly rated titles but does not eliminate selection bias or uncertainty. Four films in this snapshot have a displayed average of 10.0 and at least 50 votes. Their position follows the program’s sorting rule and should not be interpreted as proof of universal quality.')
put(687,'The supplied implementation provides the main analysis capabilities described in Section 1.2. Its demonstrated outcomes are:')
seq(688,['A working local pipeline that joins movie metadata and ratings using validated identifiers.','Reproducible numerical summaries for 341,003 retained movie records in the supplied snapshot.','Separate rankings for movie ratings and genre vote volume, with saved visual summaries.','Practical application of Python classes, loops, dictionary aggregation, numerical libraries and regression testing.'])
put(692,'The results show why rating and audience engagement should be interpreted separately. A film can have a very high average with relatively few votes, while a genre can accumulate large vote totals across many films. The analyzer exposes both measures but does not model individual preferences or correct for every form of rating bias.')
seq(698,['Load movie data','Two compressed TSV inputs processed','Achieved','Clean and validate records','Missing and duplicate IDs handled; inner join checked','Achieved','Summarise ratings','Seven descriptive statistics returned','Achieved','Rank movies','Rating and vote sorting with minimum-vote filter','Achieved','Analyse genres','Vote totals and movie counts per genre','Achieved','Present results','Menu, saved charts and five passing tests','Achieved'])
seq(719,['Programming in Python – functions, classes, dictionaries, loops and exceptions.','Data handling – tabular files, missing values, duplicate records and identifier-based joins.','Numerical computing – mean, median, percentiles and population standard deviation.','Software engineering – clear requirements, modular methods and regression tests.','Data visualisation – histogram design, category comparisons and labelled figures.'])
seq(729,['Large compressed datasets','Read required columns, filter before merge and cache the cleaned DataFrame','Missing or duplicate identifiers','Drop incomplete rows, deduplicate and validate one-to-one joins','Multiple genres per film','Split labels and accumulate each distinct genre once per movie','Failed chart output','Close figures and report file or permission errors'])
seq(739,['Snapshot dependence – results change when the official datasets are updated. The local snapshot’s download date was not supplied.','Ranking bias – a 50-vote threshold still permits small samples; no Bayesian adjustment or confidence interval is calculated.','Overlapping genres – a film’s votes contribute to multiple genre totals, so totals are not unique voters.','Memory limits – selected columns are loaded into memory; chunked or out-of-core processing is not implemented.'])
seq(744,['Validate before analysis – missing IDs, duplicate rows and invalid numerical values can otherwise produce misleading results.','Separate computation from presentation – independent methods simplify reuse, chart generation and tests.'])
put(748,'IMDb Movie Analyzer demonstrates a complete local data-analysis workflow using Python. It reads official movie data, cleans and validates records, computes descriptive statistics, ranks movies, aggregates genres and produces charts through a simple menu. A full run retained 341,003 films, and all five supplied regression tests passed. The project meets its core analysis objectives while retaining clear limits around ranking bias, memory use and dataset freshness.')
seq(750,['Add weighted or Bayesian ranking and allow the vote threshold to be chosen from the menu.','Include release year and runtime for historical comparisons and additional filters.','Use chunked processing or columnar storage to reduce memory requirements.','Provide a graphical or web interface while reusing the existing analysis methods.','Expand tests for malformed columns, invalid numeric values, menu interactions and output permissions.'])
seq(756,[
'[1] IMDb, “IMDb Non-Commercial Datasets.” [Online]. Available: https://developer.imdb.com/non-commercial-datasets/',
'[2] IMDb, “Dataset downloads.” [Online]. Available: https://datasets.imdbws.com/',
'[3] Python Software Foundation, “Python documentation.” [Online]. Available: https://docs.python.org/3/',
'[4] The pandas development team, “pandas documentation.” [Online]. Available: https://pandas.pydata.org/docs/',
'[5] NumPy developers, “NumPy documentation.” [Online]. Available: https://numpy.org/doc/',
'[6] Matplotlib development team, “Matplotlib documentation.” [Online]. Available: https://matplotlib.org/stable/',
'[7] Python Software Foundation, “unittest — Unit testing framework.” [Online]. Available: https://docs.python.org/3/library/unittest.html',
'[8] Python Software Foundation, “argparse — Parser for command-line options.” [Online]. Available: https://docs.python.org/3/library/argparse.html',
'[9] Project source, “movie_analyzer.py.” Local implementation supplied for this report.',
'[10] Project tests, “test_movie_analyzer.py.” Local regression suite executed during report preparation.'])
seq(770,['GitHub repository','Not provided','Deployment','Local command-line application','Main source file','movie_analyzer.py','Run command','python movie_analyzer.py'])
put(779,'The supplied project includes the analyzer, test module, companion notebook, documentation, datasets and chart outputs. A GitHub URL was not supplied and no web deployment is claimed. Add an actual repository link if required by the institution. Team ID, semester and three roll numbers remain blank for completion by the team.')

def replace_text(p, value):
    nodes = list(p.getElementsByTagName('w:t'))
    if not nodes:
        if not value: return
        r=doc.createElementNS(W,'w:r'); p.appendChild(r)
        t=doc.createElementNS(W,'w:t'); r.appendChild(t); nodes=[t]
    for node in nodes:
        for ch in list(node.childNodes): node.removeChild(ch)
    # Retain original text run and paragraph properties; replace old code line breaks.
    for br in list(p.getElementsByTagName('w:br')):
        if br.getAttribute('w:type') != 'page': br.parentNode.removeChild(br)
    first=nodes[0]; first.setAttribute('xml:space','preserve')
    lines=value.split('\n'); first.appendChild(doc.createTextNode(lines[0]))
    previous=first
    for line in lines[1:]:
        br=doc.createElementNS(W,'w:br'); previous.parentNode.insertBefore(br,previous.nextSibling)
        t=doc.createElementNS(W,'w:t'); t.setAttribute('xml:space','preserve'); t.appendChild(doc.createTextNode(line))
        br.parentNode.insertBefore(t,br.nextSibling); previous=t

for i,t in changes.items(): replace_text(paras[i],t)
for i in remove_rows+[478]:
    node=paras[i]
    while node.nodeName != 'w:tr': node=node.parentNode
    node.parentNode.removeChild(node)
assert all(tuple(n.toxml() for n in p.getElementsByTagName('w:pPr'))==original_props[i] for i,p in enumerate(paras))

# Replace sample figures in-place, retaining their original displayed dimensions.
results=json.loads((ROOT/'report_results.json').read_text())
rels=minidom.parseString(archive.read('word/_rels/document.xml.rels'))
targets={e.getAttribute('Id'):'word/'+e.getAttribute('Target') for e in rels.getElementsByTagName('Relationship')}
media={}
def canvas(i):
    extent=paras[i].getElementsByTagName('wp:extent')[0]
    ratio=int(extent.getAttribute('cy'))/int(extent.getAttribute('cx'))
    fig=plt.figure(figsize=(10,10*ratio),facecolor='white')
    return fig,fig.add_axes([.04,.04,.92,.92])
def savefig(i,fig):
    buf=io.BytesIO(); fig.savefig(buf,format='png',dpi=180); plt.close(fig)
    rid=paras[i].getElementsByTagName('a:blip')[0].getAttribute('r:embed')
    media[targets[rid]]=buf.getvalue()
def panel(i,heading,lines):
    fig,ax=canvas(i); ax.axis('off')
    ax.text(.02,.94,heading,fontsize=17,weight='bold',va='top')
    ax.text(.02,.8,'\n'.join(lines),fontsize=11.5,family='DejaVu Sans Mono',va='top',linespacing=1.65)
    savefig(i,fig)
def flow(i,labels):
    fig,ax=canvas(i); ax.set(xlim=(0,1),ylim=(0,1)); ax.axis('off')
    n=len(labels)
    if n<=3:
        for j,label in enumerate(labels):
            x=(j+.5)/n
            ax.text(x,.5,label,ha='center',va='center',fontsize=13,bbox=dict(boxstyle='round,pad=.7',fc='#eaf0f7',ec='#315a80'))
            if j<n-1: ax.annotate('',xy=((j+1.22)/n,.5),xytext=((j+.79)/n,.5),arrowprops=dict(arrowstyle='->',lw=2))
    else:
        for j,label in enumerate(labels):
            y=1-(j+.5)/n
            ax.text(.5,y,label,ha='center',va='center',fontsize=12,bbox=dict(boxstyle='round,pad=.45',fc='#eaf0f7',ec='#315a80'))
            if j<n-1: ax.annotate('',xy=(.5,y-.7/n),xytext=(.5,y-.3/n),arrowprops=dict(arrowstyle='->',lw=1.5))
    savefig(i,fig)
flow(258,['User selects feature','Summary / top movies / genre totals','Distribution / movie / genre chart','Return to menu or exit'])
flow(334,['Terminal menu\nmain()','Analysis methods\nIMDbMovieAnalyzer','TSV inputs\nDataFrame / PNG'])
flow(338,['Compressed files\nRead selected columns','Clean and merge\nValidate tconst','Statistics / ranking\nTables and charts'])
flow(361,['Title basics: tconst, titleType, title, genres','Title ratings: tconst, averageRating, numVotes','One-to-one inner join on tconst','Merged movies → distinct genre contributions'])
flow(365,['Read menu choice','0 → exit; invalid → menu','Load and validate if data is empty','Compute selected feature','Print table or save chart','Return to menu; report recoverable errors'])
flow(464,['1. Define analysis requirements','2. Prepare and validate datasets','3. Implement summary and ranking','4. Add genre analysis and charts','5. Execute regression tests','6. Document results and limitations'])
panel(483,'IMDb Movie Analyzer',['1. Rating summary','2. Top-rated movies','3. Most-rated genres','4. Rating distribution chart','5. Top-rated movies chart','6. Most-rated genres chart','0. Exit'])
panel(485,'Rating summary — verified output',[f'{k:22s} {v:.6f}' for k,v in results['summary'].items()])
panel(487,'Top movies — first five rows',['Movie title                              Rating  Votes']+[f"{r['primaryTitle'][:40]:40s} {r['averageRating']:4.1f} {r['numVotes']:6d}" for r in results['movies'][:5]]+['Rule: at least 50 votes; rating, then votes.'])
panel(489,'Genre totals — first five rows',['Genre             Total votes    Movies']+[f"{r['genre']:16s} {r['total_numVotes']:11,d} {r['movie_count']:9,d}" for r in results['genres'][:5]]+['Multi-genre contributions overlap.'])
for i,filename in [(491,'imdb_distribution.png'),(493,'imdb_movies.png'),(495,'imdb_genres.png')]:
    fig,ax=canvas(i); ax.axis('off'); ax.imshow(Image.open(ROOT/filename)); savefig(i,fig)
panel(497,'Regression suite — verified result',['python -m unittest test_movie_analyzer -v','','Cleaning / duplicate IDs       OK','No matching movies             OK','Default path resolution        OK','Failed save closes figure      OK','Individual / combined charts   OK','','Ran 5 tests in 2.682s — OK'])

with zipfile.ZipFile(OUTPUT,'w',zipfile.ZIP_DEFLATED) as out:
    for entry in archive.infolist():
        data=archive.read(entry.filename)
        if entry.filename=='word/document.xml': data=doc.toxml(encoding='UTF-8')
        elif entry.filename in media: data=media[entry.filename]
        out.writestr(copy.copy(entry),data)
with zipfile.ZipFile(OUTPUT) as check:
    assert check.testzip() is None
    for part in ['word/styles.xml','word/numbering.xml','word/fontTable.xml','word/theme/theme1.xml','word/footer1.xml']:
        assert check.read(part)==archive.read(part),part
    text=' '.join(n.firstChild.data for n in doc.getElementsByTagName('w:t') if n.firstChild)
    for stale in ['SpendWise','Flask','SQLAlchemy','<Student','spendwise','640 expenses','12 student users']:
        assert stale not in text,stale
print(f'Created {OUTPUT}; {len(changes)} paragraphs updated; template styles and layout properties preserved.')
