# Notebooks

Place `.ipynb` files here. Each notebook must run from top to bottom in a clean environment and retain visible outputs.

## Split notebook files

- `01_collect_gdelt.ipynb` — Stage 1 collection, size and MD5 verification.
- `stage-2-spark.ipynb` — Stage 2 Spark processing.
- `03_scrape_actors.ipynb` — Stage 3 polite Wikipedia scraping and actor classification.
- `04_answer_questions.ipynb` — Stage 4 answers and charts.
- `05_weekly_monitor.ipynb` — Stage 5 product scaffold.

The original `BIG_DATA_PROJECT_ASSIGN2.ipynb` at the repository root can remain as source reference, but the submission should use and run the stage notebooks in numerical order.

A notebook should call reusable functions in `src/` rather than duplicating large implementations.
