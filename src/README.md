# Reusable source code

Keep reusable implementation in this directory. Notebooks should orchestrate the code and display results.

- `collector/` — master-list reader, downloader, size/checksum verification, and bronze storage.
- `spark/` — schema, CSV-to-Parquet, EAC filtering, deduplication, CAMEO joins, and window aggregations.
- `scraper/` — polite Wikipedia fetcher, robots.txt checking, result recording, and lead/category classification.
- `analysis/` — question answers, tables, charts, and uncertainty checks.
- `product/` — `week_report(country, week)` and cosine-similarity functions.
