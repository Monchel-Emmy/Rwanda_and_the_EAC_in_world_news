# Notebooks

Run notebooks from top to bottom in a clean environment and retain visible outputs.

## Stage notebooks

- `01_collect_gdelt.ipynb` — Stage 1 collection, size and MD5 verification.
- `stage-2-spark.ipynb` — Stage 2 Spark processing.
- `03_scrape_actors.ipynb` — Stage 3 polite Wikipedia scraping and actor classification.
- `04_answer_questions.ipynb` — Stage 4 answers and charts.
- `05_weekly_monitor.ipynb` — Stage 5 product and cosine-similarity examples.

Stage 2 outputs must be saved before running Stage 3. Reusable implementations belong in `src/` and notebooks should call those functions where possible.
