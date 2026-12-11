# Data acquisition and storage

Data is not committed to this repository.

## Sources

- GDELT 2.0 Events master file list
- GDELT `.export.CSV.zip` event files
- GDELT codebook and CAMEO event-code list
- Wikipedia pages linked to actors found in the Spark tables

The instructor should provide the master-list link and the location of the shared three-month GDELT collection.

## Local layout

- `data/raw/` — original downloaded `.export.CSV.zip` files from the bronze layer. Preserve files exactly as downloaded.
- `data/processed/` — Spark Parquet outputs and derived tables.

## Collection procedure

1. Read the GDELT master file list.
2. Select the 96 event files for one day for the Stage 1 download exercise.
3. Download each file separately with a delay, then verify its size and checksum against the master list.
4. Record the download date, source URL, size, checksum, and success/error status.
5. For the shared three-month dataset, download it only through the route provided by the instructor. Do not copy private or large datasets into Git.

## Spark outputs

Recommended reusable outputs:

- `data/processed/gdelt_parquet/`, partitioned by date
- `data/processed/eac_events/`
- `data/processed/weekly_country_events/`
- `data/processed/actor_labels/`

Do not commit Parquet, CSV, ZIP, or large text files.
