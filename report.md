# Rwanda and the EAC in World News

Group 2 project report.

## 1. Data and collection

The project uses GDELT 2.0 event files, their master file list, codebook, CAMEO code list, and Wikipedia pages. A 96-file test set for 9 December 2026 was downloaded, verified, and preserved as ZIP files in the bronze layer. All GDELT timestamps are handled in UTC.

## 2. Method

Stage 1 checked file size, MD5 checksum, and ZIP integrity. Stage 2 used an explicit 61-column schema, converted CSV to date-partitioned Parquet, filtered the eight EAC members with both CAMEO actor codes and FIPS place codes, deduplicated event IDs, aggregated weekly metrics, and joined CAMEO names. Stage 3 uses a polite Wikipedia fetcher with a User-Agent, robots.txt checks, delays, raw-response storage, actor classification, and Spark joins. Stage 4 contains the three analysis views. Stage 5 defines the weekly-monitor interface and cosine-similarity product design.

## 3. Verified Stage 2 evidence

The test pipeline scanned 122,137 source rows and retained 2,360 EAC-related rows. Country expansion produced 2,565 event-country pairs: Kenya 654, Uganda 348, Rwanda 215, Somalia 197, South Sudan 191, Tanzania 143, DR Congo 140, and Burundi 19.

The ZIP sample was 7.4 MB, unzipped CSV was 46.6 MB, and Parquet was 8.4 MB. An average-tone-by-event-root query completed in 0.24 seconds on CSV and 0.14 seconds on Parquet.

## 4. Three questions

**Event types:** In the recorded 15 January 2024 sample week, consultation was 16.4% of Rwanda event rows, followed by public statements (13.0%), diplomatic cooperation (12.1%), appeals (10.0%), disapproval (8.0%), and fighting (6.6%). These shares describe GDELT event coding, not independently verified real-world event frequency.

**Tone:** The notebook computes Rwanda’s weekly mean tone and identifies extreme weeks for source review. The final unusual-week conclusion requires a rerun of the complete dataset.

**Actors:** Stage 3 joins the 50 most frequent actor names to Wikipedia labels. Person, government, organisation, country, and other classifications must be reported with the rerun results and manual resolution decisions.

## 5. Product and limits

The Stage 5 monitor is implemented in `src/product/weekly_monitor.py` and `notebooks/05_weekly_monitor.ipynb`. `week_report(country, week)` returns top event types, average tone, main actors, three source links, and the five closest previous weeks by cosine similarity over CAMEO event-root share vectors.

The current test dataset contains only one Rwanda week, `2026-12-07`; therefore, the assignment's requirement for three example weeks cannot yet be demonstrated honestly. Run the complete three-month dataset before the final report and report three real dates with their results and interpretation. Do not substitute synthetic weeks or infer similarity from a different period.

GDELT uses machine coding, may duplicate or misclassify events, and measures media attention rather than facts. Wikipedia categories are heuristic labels. Source articles should be checked manually, and media-frequency counts should not be interpreted as causal evidence.
