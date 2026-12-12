# Rwanda and the EAC in World News

A team project that monitors weekly GDELT 2.0 news coverage of Rwanda and East African Community (EAC) members.

## Repository structure

- `notebooks/` — stage notebooks that run from top to bottom.
- `src/collector/` — GDELT master-list, download, checksum, and bronze-layer code.
- `src/spark/` — Spark schemas, Parquet conversion, filtering, deduplication, joins, and weekly aggregations.
- `src/scraper/` — polite Wikipedia fetching and actor classification.
- `src/analysis/` — charts, tables, and answers to the three required questions.
- `src/product/` — the `week_report(country, week)` monitor and cosine-similarity search.
- `data/` — acquisition documentation. Raw and processed datasets remain local.
- `report.pdf` — final project report.
- `CONTRIBUTIONS.md` — team member responsibilities.

## How to run

1. Create the environment and install dependencies:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. Use `data/README.md` to obtain GDELT data. Do not commit ZIP, CSV, or Parquet files.

3. Run the notebooks in order:

   - `notebooks/01_collect_gdelt.ipynb`
   - `notebooks/stage-2-spark.ipynb`
   - `notebooks/03_scrape_actors.ipynb`
   - `notebooks/04_answer_questions.ipynb`
   - `notebooks/05_weekly_monitor.ipynb`

4. Spark writes processed results under `data/processed/` and downloaded bronze files under `data/raw/gdelt_zip/`.

## Main findings

- The Stage 2 test run scanned 122,137 GDELT events, kept 2,360 EAC-related rows, and produced 2,565 event-country pairs after deduplication and country expansion.
- The 96-file ZIP sample was 7.4 MB compressed and the unzipped CSV size was 46.6 MB. The partitioned Parquet output was 8.4 MB and the test query ran faster: 0.14 s for Parquet versus 0.24 s for CSV.
- In the recorded Rwanda row, consultation, public statements, diplomatic cooperation, appeals, and disapproval were prominent event types. Stage 3–5 findings require rerunning the final three-month dataset before publication.
