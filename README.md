# Rwanda and the EAC in World News

A team project that monitors weekly GDELT 2.0 news coverage of Rwanda and East African Community (EAC) members.

## Repository structure

- `notebooks/` — runnable notebooks, with outputs saved. Use stage-focused notebooks while developing, then integrate the final pipeline where useful.
- `src/collector/` — GDELT master-list, download, checksum, and bronze-layer code.
- `src/spark/` — Spark schemas, Parquet conversion, filtering, deduplication, joins, and weekly aggregations.
- `src/scraper/` — polite Wikipedia fetching and actor classification.
- `src/analysis/` — charts, tables, and answers to the three required questions.
- `src/product/` — the `week_report(country, week)` monitor and cosine-similarity search.
- `data/` — data acquisition documentation only. Raw and processed datasets must not be committed.
- `report.pdf` — 4–6 page final report (replace the placeholder before submission).
- `CONTRIBUTIONS.md` — team member responsibilities.

## How to run

1. Create a Python environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. Obtain the GDELT master list and place your input settings in the paths documented in `data/README.md`.

3. Run the stage notebooks in `notebooks/` from top to bottom:
   - collection,
   - Spark processing,
   - scraping,
   - analysis, and
   - weekly product.

4. Keep local data outside Git. Spark should write Parquet outputs under `data/processed/` and downloaded bronze files under `data/raw/`.

## Expected stages

1. **Collect:** download 96 event files for one day, verify size/checksum, and preserve bronze ZIP files.
2. **Process:** convert CSV to Parquet, filter EAC events, deduplicate reports, aggregate by week, and join CAMEO names.
3. **Scrape:** inspect the top 50 actor names associated with Rwanda and resolve Wikipedia lead paragraphs/categories politely.
4. **Answer:** answer the three assignment questions with charts/tables and uncertainty notes.
5. **Product:** build and demonstrate a reusable weekly news monitor.

## Main findings

Not yet available. Update this section after running the integrated analysis. Include only a few concise findings with the relevant notebooks or scripts.
