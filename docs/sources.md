# Data Source Documentation and Provenance

## 1. Project Information

- Project: Global Trade Energy Intelligence
- Use Case: UC2 - Natural Gas Import Dependency and Forecasting
- Institution: International School of Management (ISM), Munich
- Documentation Version: 1.2.0
- Last Updated: 29 November 2026
- Source Type: Public statistical and commodity market data
- Baseline Analytical Period: January 2021 - September 2026
- Refreshed Analytical Period: January 2021 - October 2026
- Refresh ID: 2026-11-29_121749_UTC

## 2. Source Overview

The project integrates two publicly accessible datasets to analyse European natural gas import dependency, supplier concentration, market exposure and next-month import forecasting.

| Source | Dataset | Purpose |
|---|---|---|
| Eurostat | nrg_ti_gasm | Monthly natural gas import quantities |
| World Bank | Commodity Price Data - Pink Sheet | European natural gas benchmark prices |

The original cached input files are preserved under `Data/Raw/` to support computational reproducibility and protect validated analytical results from subsequent source revisions.

Live source probing and controlled source refresh operate separately from the baseline analytical pipeline.

Refreshed source snapshots and analytical outputs are maintained in timestamped directories under `Data/Refresh/`.

The original analytical datasets, forecasting results and Power BI dashboard remain preserved.

## 3. Source 01 - Eurostat

### 3.1 Source Identification

- Publisher: European Commission - Eurostat
- Dataset Code: nrg_ti_gasm
- Dataset Name: Natural gas imports - monthly data
- Source URL: https://ec.europa.eu/eurostat/web/products-datasets/-/nrg_ti_gasm
- Statistics API: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_ti_gasm
- Baseline File Format: TSV
- Refreshed File Format: JSON-stat
- Frequency: Monthly
- Baseline Repository File: `Data/Raw/estat_nrg_ti_gasm (1).tsv`

### 3.2 Cached Snapshot Integrity

| Attribute | Value |
|---|---|
| File size | 29,067,057 bytes |
| Earliest month column | January 2008 |
| Latest month column | September 2026 |
| Monthly columns | 225 |
| Local file modification timestamp | 21 October 2026, 21:04:41 |
| Local file creation timestamp | 23 November 2026, 19:36:43 |
| Official historical release date | Not independently verified |
| Original download date | Not established |

SHA-256 checksum:

`672c4499a40809194da0fbfa1c02c8a08f532d108782da3da9c5d7fb8c0a5b52`

Filesystem timestamps are retained as supplementary provenance information. They are not treated as verified publication or download dates.

### 3.3 Dataset Structure

The original TSV file contains the following dimension structure:

`freq,siec,partner,unit,geo\TIME_PERIOD`

| Dimension | Description | Selected Value |
|---|---|---|
| freq | Observation frequency | M |
| siec | Energy product classification | G3000 |
| partner | Selected trading partners | AL, CA, RU, CH, UK |
| partner | Published total imports | TOTAL |
| unit | Measurement unit | MIO_M3 |
| geo | Reporting country | BE, CY, DE, IT, LV |
| TIME_PERIOD | Baseline analytical period | 2021-01 to 2026-09 |
| time | Refreshed analytical period | 2021-01 to 2026-10 |

The published TOTAL partner category is retrieved separately from the five selected trading partners.

### 3.4 Reporting Countries

| Country Code | Country |
|---|---|
| BE | Belgium |
| CY | Cyprus |
| DE | Germany |
| IT | Italy |
| LV | Latvia |

### 3.5 Selected Trading Partners

| Partner Code | Country |
|---|---|
| AL | Albania |
| CA | Canada |
| RU | Russia |
| CH | Switzerland |
| UK | United Kingdom |

### 3.6 Measurement and Interpretation

- Energy product: Natural gas.
- Product code: G3000.
- Measurement unit: Million cubic metres.
- Unit code: MIO_M3.
- Observation frequency: Monthly.

The selected reporting countries and partner categories define the bounded analytical scope.

Concentration indicators calculated within the selected partner universe must not be interpreted as concentration across all possible suppliers.

Selected-partner import quantities and published total import quantities are distinguished when calculating coverage and dependency indicators.

Selected-partner coverage is calculated as the selected-partner import total divided by published total imports, multiplied by 100, where the required observations are available and the published total is positive.

### 3.7 Missing Values and Observation Flags

- A colon (`:`) in the baseline TSV represents an unavailable observation.
- Missing JSON-stat values are retained as missing observations.
- A numerical zero represents a reported zero.
- Missing observations must not automatically be interpreted as zero imports.
- Statistical observation flags are retained during decoding and historical comparison.
- The provisional status flag `p` is considered during forecast evaluation.
- The latest month column does not guarantee complete reporting-country or partner-level coverage.

### 3.8 Licensing and Attribution

Eurostat generally permits reuse of its statistical data with appropriate attribution, subject to applicable exceptions and dataset-specific conditions.

Modifications to source data must be disclosed.

Official reuse policy:

https://ec.europa.eu/eurostat/help/copyright-notice

Suggested baseline attribution:

Source: European Commission, Eurostat, dataset nrg_ti_gasm, cached project snapshot with monthly columns through September 2026.

Suggested refreshed source attribution:

Source: European Commission, Eurostat, dataset nrg_ti_gasm, Statistics API snapshot retrieved on 29 November 2026, publisher update timestamp 25 November 2026, covering January 2021 to October 2026.

Data have been filtered, transformed and analysed for academic purposes by the project team. Eurostat is not responsible for the modifications, analytical results or interpretations presented in this project.

## 4. Source 02 - World Bank

### 4.1 Source Identification

- Publisher: World Bank
- Dataset: World Bank Commodity Price Data (The Pink Sheet)
- Source URL: https://www.worldbank.org/en/research/commodity-markets
- File Format: XLSX
- Frequency: Monthly
- Relevant Worksheet: Monthly Prices
- Selected Variable: Natural gas, Europe
- Measurement Unit: Nominal USD per million British thermal units (USD/MMBtu)
- Baseline Repository File: `Data/Raw/CMO-Historical-Data-Monthly.xlsx`

### 4.2 Cached Snapshot Integrity

| Attribute | Value |
|---|---|
| File size | 593,126 bytes |
| Worksheet dimensions | 807 rows x 72 columns |
| Earliest monthly period | January 1960 |
| Latest monthly period | September 2026 |
| Stated workbook update date | 2 October 2026 |
| Relevant worksheet | Monthly Prices |
| Metadata and header rows | 6 |
| Observation rows | 801 |
| Original download date | Not established |

SHA-256 checksum:

`28224459fbfacf4c6eef5de418fe28751fa31c79e6c9659dfd0bd7079e876045`

The update date was obtained directly from the metadata displayed in the cached Monthly Prices worksheet.

### 4.3 Relevant Data Fields

| Source Field | Analytical Purpose |
|---|---|
| Monthly period | Temporal alignment |
| Natural gas, Europe | European benchmark gas price |
| USD/MMBtu | Price measurement unit |

The monthly period is represented using the YYYYMmm convention, for example `2026M09`.

The period is harmonized with the Eurostat monthly observation key during preprocessing.

### 4.4 Baseline Price Series Completeness

| Validation Criterion | Result |
|---|---|
| Expected monthly observations | 69 |
| Actual rows | 69 |
| Unique monthly periods | 69 |
| Valid numerical prices | 69 |
| Missing prices | 0 |
| Duplicate months | 0 |
| Data completeness | 100% |
| Validation status | PASSED |

Selected baseline observations:

| Period | European Gas Price (USD/MMBtu) |
|---|---:|
| January 2021 | 7.27 |
| February 2021 | 6.16 |
| March 2021 | 6.13 |
| April 2021 | 7.15 |
| May 2021 | 8.91 |
| May 2026 | 16.17 |
| June 2026 | 15.17 |
| July 2026 | 18.06 |
| August 2026 | 21.11 |
| September 2026 | 25.42 |

### 4.5 Workbook Provenance

The cached workbook contains the following worksheets:

- Mismatch Details
- Monthly Prices
- Monthly Indices
- Sheet1
- Description
- Index Weights

The Mismatch Details worksheet contains evidence of an earlier comparison between workbook versions.

Consequently, the cached workbook cannot currently be certified as a byte-for-byte unchanged copy of the original World Bank publication.

The workbook is preserved because it represents the input used in the validated computational pipeline.

The selected European natural gas price series has passed internal completeness checks.

During the controlled November 2026 refresh, all 69 overlapping monthly European natural gas price observations were compared against the newly retrieved World Bank workbook.

No numerical revisions were identified within the comparison tolerance of 1e-8.

This provides additional corroboration of the selected baseline price series but does not independently authenticate the original historical workbook or establish the integrity of unrelated commodity series.

### 4.6 Licensing and Attribution

The World Bank's general open-data licensing policy identifies Creative Commons Attribution 4.0 International (CC BY 4.0), together with additional World Bank terms, as the default licence for its own open datasets.

Appropriate attribution and disclosure of modifications are required. Dataset-specific exceptions and third-party rights may apply.

Official licensing policy:

https://datacatalog.worldbank.org/public-licenses

Creative Commons licence:

https://creativecommons.org/licenses/by/4.0/

The specific licensing conditions applicable to every commodity series in the cached workbook have not been independently established.

Suggested baseline attribution:

Source: World Bank, Commodity Price Data (The Pink Sheet), Monthly Prices, Natural gas, Europe, workbook stating an update date of 2 October 2026.

Suggested refreshed source attribution:

Source: World Bank, Commodity Price Data (The Pink Sheet), Monthly Prices, Natural gas, Europe, workbook stating an update date of 3 November 2026, retrieved on 29 November 2026.

Data have been extracted and transformed for academic analytical purposes.

## 5. Temporal Alignment

### 5.1 Baseline Temporal Coverage

| Attribute | Period |
|---|---|
| Eurostat monthly column coverage | January 2008 - September 2026 |
| World Bank monthly period coverage | January 1960 - September 2026 |
| Common source calendar range | January 2008 - September 2026 |
| Potential common monthly periods | 225 |
| Baseline analytical start | January 2021 |
| Baseline analytical end | September 2026 |
| Selected analytical periods | 69 |

### 5.2 Refreshed Temporal Coverage

| Attribute | Result |
|---|---|
| Refreshed analytical start | January 2021 |
| Refreshed analytical end | October 2026 |
| Selected monthly periods | 70 |
| Additional monthly periods | 1 |
| Reporting countries | 5 |
| Selected trading partners | 5 |
| Published TOTAL category | Included |
| Valid monthly gas prices | 70 |

The analytical period represents the selected intersection of the two source calendars.

The presence of corresponding monthly periods does not establish that all Eurostat country-partner observations are complete.

The European natural gas price series contains valid numerical observations for all 69 baseline months and all 70 refreshed months.

Import observation availability is evaluated separately.

## 6. Analytical Integration

The source integration follows the following logical process:

1. Preserve cached source files.
2. Verify source file integrity.
3. Identify relevant source dimensions and variables.
4. Filter the selected countries, partners, energy product and measurement unit.
5. Retrieve published total import quantities separately.
6. Harmonize monthly observation periods.
7. Evaluate missing values and observation availability.
8. Integrate the European natural gas price series.
9. Construct analytical datasets and the decision mart.
10. Calculate supplier concentration and exposure indicators.
11. Evaluate forecasting models.
12. Export analytical results for Power BI.

European benchmark gas prices provide market context. Their relationship with import quantities must not be interpreted as evidence of causality without additional analysis.

Forecasting inputs must respect chronological availability and avoid the use of future price information.

The refreshed analytical pipeline reconstructs the baseline methodology before producing the extended analytical mart.

The reconstructed baseline was numerically reconciled with the preserved baseline analytical dataset using an absolute numerical tolerance of 1e-8.

## 7. Automated Cached Source Integrity Verification

### 7.1 Machine-Readable Manifest

The source metadata and integrity checksums are maintained in:

`docs/source_manifest.json`

Current manifest version: 1.2.0.

The manifest records:

- Source identifiers and URLs.
- Repository-relative file paths.
- File sizes and SHA-256 checksums.
- Source dimensions and analytical scope.
- Available release metadata.
- Provenance limitations.
- Live source probe results.
- Controlled source refresh metadata.
- Historical revision results.
- Refreshed analytical validation.
- Forecast evaluation results.
- Reproducibility evidence.
- Validation status.

### 7.2 Verification Script

Script:

`scripts/verify_sources.py`

Execution command:

```bash
python scripts/verify_sources.py
```

The script verifies source file availability, file size and SHA-256 integrity against the recorded manifest.

It uses repository-relative paths and Python standard-library functionality.

A failed integrity check returns a non-zero process exit code.

### 7.3 Verified Results

Verification date: 29 November 2026.

| Validation | Eurostat | World Bank |
|---|---|---|
| File availability | PASS | PASS |
| File size | PASS | PASS |
| SHA-256 checksum | PASS | PASS |
| Overall integrity | PASS | PASS |

Sources verified: 2/2.

Final source integrity check: PASSED.

The checksums establish the identity and integrity of the cached files used by the project. They do not independently authenticate the files against their original publishers.

Computational reproducibility results are documented in:

`docs/REPRODUCIBILITY.md`

## 8. Live Public Data Source Probe

### 8.1 Implementation

Script:

`scripts/source_probe.py`

Execution command:

```bash
python scripts/source_probe.py --case UC2
```

Required additional dependency:

`requests==2.32.3`

The source probe performs read-only retrieval of live public data and associated metadata.

It operates separately from the baseline analytical pipeline and does not overwrite the cached source files.

### 8.2 Execution Evidence

- Execution date: 29 November 2026
- Recorded execution timestamp: 2026-11-29T12:05:27.359179+00:00
- Evidence file: `docs/source_probe_results.txt`
- Sources successfully validated: 2/2
- Overall execution status: PASSED

Two successive executions returned identical response checksums for both sources.

### 8.3 Eurostat Live API Results

| Attribute | Result |
|---|---|
| HTTP status | 200 |
| Dataset | Natural gas imports - monthly data |
| Publisher | ESTAT |
| Publisher update timestamp | 2026-11-25T23:00:00+0100 |
| Earliest returned period | November 2025 |
| Latest returned period | October 2026 |
| Cached latest period | September 2026 |
| Reporting countries | 5 |
| Selected partners | 5 |
| Returned monthly periods | 12 |
| Expected observation positions | 300 |
| Valid observations | 295 |
| Missing observations | 5 |
| Observation availability | 98.33% |
| Newer period returned | Yes |
| Probe status | PASSED |

API dimension order:

`freq, siec, partner, unit, geo, time`

Dimension sizes:

`[1, 1, 5, 1, 5, 12]`

Live response SHA-256:

`614854742607822ee93b39f5c7cee539a524891b11b23da55c208f4f810f353b`

API request URL:

https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_ti_gasm?lang=EN&freq=M&siec=G3000&unit=MIO_M3&geo=BE&geo=CY&geo=DE&geo=IT&geo=LV&partner=AL&partner=CA&partner=RU&partner=CH&partner=UK&lastTimePeriod=12

The initial probe identified five missing observation positions without individually decoding them.

The subsequent controlled refresh identified missing observations across the complete refreshed analytical period.

### 8.4 World Bank Live Workbook Results

| Attribute | Result |
|---|---|
| Source page HTTP status | 200 |
| Workbook HTTP status | 200 |
| Workbook dimensions | 808 rows x 72 columns |
| Stated update date | 3 November 2026 |
| HTTP Last-Modified | 3 November 2026, 19:30:42 GMT |
| Latest valid gas price month | October 2026 |
| Cached latest month | September 2026 |
| Newer valid price month available | Yes |
| Workbook size | 587,760 bytes |
| Probe status | PASSED |

Workbook retrieval URL:

https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/CMO-Historical-Data-Monthly.xlsx

Live workbook SHA-256:

`3c8d9d8dbb48342fdbf24777c39a8ce8964cc2fd0958f72f6779e6e4ad99cde2`

The live workbook was downloaded into memory and inspected without overwriting the original cached workbook.

The workbook retrieval URL may require updating when subsequent releases are published.

### 8.5 Baseline and Live Source Comparison

| Attribute | Cached Baseline | Live Probe |
|---|---|---|
| Eurostat latest month | September 2026 | October 2026 |
| World Bank latest valid price month | September 2026 | October 2026 |
| World Bank stated update date | 2 October 2026 | 3 November 2026 |
| Eurostat historical release date | Unverified | Not applicable |
| Eurostat live update timestamp | Not applicable | 25 November 2026 |
| Source integrity | PASSED | Response hashes recorded |

The live probe identified October 2026 as a newer common source calendar period.

This enabled the subsequent controlled source refresh and evaluation of the preserved October 2026 forecasts against newly available actual observations.

### 8.6 Post-Probe Integrity Verification

After the live source probe, the cached source integrity verification script was executed again.

Results:

- Eurostat cached file size: PASS
- Eurostat cached SHA-256: PASS
- World Bank cached file size: PASS
- World Bank cached SHA-256: PASS
- Sources verified: 2/2
- Final source integrity check: PASSED

This confirms that the live probe did not change either cached source file.

## 9. Controlled Automated Source Refresh

### 9.1 Refresh Implementation

The controlled source refresh was successfully executed on 29 November 2026.

Refresh ID:

`2026-11-29_121749_UTC`

Snapshot directory:

`Data/Refresh/2026-11-29_121749_UTC/`

Source retrieval script:

`scripts/refresh_sources.py`

Execution command:

```bash
python scripts/refresh_sources.py
```

The script retrieves Eurostat observations through the public Statistics API and downloads the specified World Bank commodity price workbook.

Both source payloads are preserved in a timestamped snapshot directory.

The refresh records source metadata, retrieval information, file sizes and SHA-256 checksums in a separate source manifest.

The validated implementation uses a fixed October 2026 analytical endpoint and a specified World Bank workbook URL.

Automatic discovery of future releases has not been validated.

### 9.2 Refreshed Eurostat Snapshot

Repository file:

`Data/Refresh/2026-11-29_121749_UTC/eurostat_nrg_ti_gasm.json`

| Attribute | Result |
|---|---|
| HTTP status | 200 |
| Publisher update timestamp | 2026-11-25T23:00:00+0100 |
| File format | JSON-stat |
| File size | 33,655 bytes |
| Start month | January 2021 |
| End month | October 2026 |
| Monthly periods | 70 |
| Reporting countries | 5 |
| Selected partners | 5 |
| Published TOTAL category | Included |
| Expected observation positions | 2,100 |
| Valid observations | 2,090 |
| Missing observations | 10 |
| Reported zero observations | 1,438 |
| Nonzero observations | 652 |
| Flagged observations | 6 |
| Observation availability | 99.52% |
| Retrieval status | PASSED |
| Snapshot integrity | PASSED |

Dimension order:

`freq, siec, partner, unit, geo, time`

Dimension sizes:

`[1, 1, 6, 1, 5, 70]`

SHA-256 checksum:

`bb304846c8b3bdec4238d06f8db8e1e0711f8bf1ca3b9c40860a1de2ac1de2da`

JSON-stat decoding uses the category indices supplied by the source response rather than assuming a predefined category order.

### 9.3 Refreshed Missing Observation Analysis

All ten missing observations in the refreshed Eurostat snapshot relate to Germany.

| Reporter | Period | Missing Categories | Count |
|---|---|---|---:|
| DE | March 2024 | AL, CA, RU, UK | 4 |
| DE | October 2026 | AL, CA, RU, CH, UK, TOTAL | 6 |
| Total | | | 10 |

Missing observations remain distinct from reported numerical zeros.

The absence of Germany's October published total prevents evaluation of its original October forecast.

Detailed evidence:

`Data/Refresh/2026-11-29_121749_UTC/Processed/eurostat_missing_observations.csv`

### 9.4 Refreshed Observation Flags

Six observations carry the provisional status flag `p`.

All six relate to Italy in October 2026.

The provisional observations cover the five selected trading partners and the published TOTAL category.

Detailed evidence:

`Data/Refresh/2026-11-29_121749_UTC/Processed/eurostat_flagged_observations.csv`

Provisional observations are retained and explicitly identified rather than silently discarded.

### 9.5 Refreshed World Bank Snapshot

Repository file:

`Data/Refresh/2026-11-29_121749_UTC/CMO-Historical-Data-Monthly.xlsx`

| Attribute | Result |
|---|---|
| HTTP status | 200 |
| File format | XLSX |
| File size | 587,760 bytes |
| Stated workbook update date | 3 November 2026 |
| Relevant worksheet | Monthly Prices |
| Selected variable | Natural gas, Europe |
| Measurement unit | USD/MMBtu |
| Analytical start | January 2021 |
| Analytical end | October 2026 |
| Expected price observations | 70 |
| Valid price observations | 70 |
| Missing price observations | 0 |
| Price completeness | 100% |
| Retrieval status | PASSED |
| Snapshot integrity | PASSED |

SHA-256 checksum:

`3c8d9d8dbb48342fdbf24777c39a8ce8964cc2fd0958f72f6779e6e4ad99cde2`

The retrieved workbook checksum matches the workbook checksum recorded during the initial live source probe.

### 9.6 Snapshot Version Management

The refreshed source manifest is maintained at:

`Data/Refresh/2026-11-29_121749_UTC/source_manifest.json`

The consolidated validation manifest is maintained at:

`Data/Refresh/2026-11-29_121749_UTC/final_validation_manifest.json`

The baseline and refreshed source files are preserved separately.

New source releases must not silently overwrite validated historical snapshots.

Both baseline source files and both refreshed source files passed file size and SHA-256 integrity verification.

## 10. Historical Source Revision Analysis

### 10.1 Comparison Methodology

The baseline and refreshed source observations were compared over their overlapping analytical period:

January 2021 - September 2026.

Eurostat observations were aligned using reporting country, partner category and monthly period.

The comparison includes the five selected trading partners and the published TOTAL category.

The absolute numerical comparison tolerance was 1e-8.

Numerical revisions, missing-value transitions and observation status changes were evaluated separately.

### 10.2 Eurostat Historical Comparison

| Revision Category | Records |
|---|---:|
| Numerically unchanged | 2,058 |
| Previously missing, now available | 6 |
| Available, subsequently missing | 0 |
| Missing in both snapshots | 4 |
| Numerical revisions | 2 |
| Total compared observations | 2,070 |

Six records experienced observation status changes.

Four of these were status-only changes and two also experienced numerical revisions.

The combined number of distinct changed records was 12.

All 12 changed records relate to September 2026 and affect Germany or Italy.

### 10.3 Germany - Previously Missing Observations

Six September 2026 observations became available in the refreshed release.

| Partner Category | Baseline | Refreshed |
|---|---|---:|
| AL | Missing | 0.000 |
| CA | Missing | 0.000 |
| CH | Missing | 0.002 |
| RU | Missing | 0.000 |
| UK | Missing | 0.000 |
| TOTAL | Missing | 6,607.694 |

All quantities are expressed in million cubic metres.

Germany's September total was unavailable in the baseline snapshot.

The original October forecast therefore used an August carry-forward fallback.

The newly available September observation is documented as a historical availability change and is not retrospectively incorporated into the preserved October forecast.

### 10.4 Italy - Numerical and Status Revisions

| September 2026 Observation | Baseline | Refreshed | Difference |
|---|---:|---:|---:|
| Switzerland imports | 595.117 | 595.118 | 0.001 |
| Published total imports | 4,719.915 | 4,787.950 | 68.035 |

All quantities are expressed in million cubic metres.

The six September provisional flags present in the baseline snapshot are absent in the refreshed snapshot.

Four records experienced status-only changes.

Two records experienced both numerical and status changes.

The revision evidence demonstrates the importance of retaining dated source snapshots.

### 10.5 World Bank Historical Comparison

| Validation | Result |
|---|---|
| Compared monthly price observations | 69 |
| Numerically unchanged | 69 |
| Numerical revisions | 0 |
| Missing-value transitions | 0 |
| Historical comparison | PASSED |

All overlapping European natural gas price observations matched within the numerical comparison tolerance.

This result corroborates the selected baseline price series against the November 2026 retrieved workbook.

### 10.6 Revision Evidence

Detailed comparison files:

- `Processed/eurostat_historical_comparison.csv`
- `Processed/eurostat_historical_revisions.csv`
- `Processed/world_bank_historical_comparison.csv`
- `Processed/world_bank_historical_revisions.csv`

All paths in this subsection are relative to the timestamped refresh snapshot directory.

## 11. Refreshed Analytical Mart and Forecast Evaluation

### 11.1 Analytical Mart

Script:

`scripts/build_refreshed_mart.py`

Execution command:

```bash
python scripts/build_refreshed_mart.py --snapshot 2026-11-29_121749_UTC
```

| Attribute | Baseline | Refreshed |
|---|---:|---:|
| Monthly periods | 69 | 70 |
| Reporting countries | 5 | 5 |
| Analytical rows | 345 | 350 |
| Analytical columns | 25 | 25 |
| Duplicate analytical keys | 0 | 0 |

Additional analytical rows: 5.

The refreshed mart is maintained separately from the baseline Power BI datasets.

Output file:

`Data/Refresh/2026-11-29_121749_UTC/Processed/uc2_analysis_refreshed.csv`

File size: 50,896 bytes.

SHA-256 checksum:

`e176051c09861017c8cc32e85b42adbbe13c74d4795fd188c2b9b9adee4824e5`

### 11.2 Data Quality Validation

The following analytical validation checks passed:

| Validation | Result |
|---|---|
| Baseline methodology reconciliation | PASSED |
| Complete monthly keys | PASSED |
| Duplicate-key prevention | PASSED |
| Partner share totals | PASSED |
| HHI bounds | PASSED |
| Selected-partner coverage bounds | PASSED |
| Twelve-month share changes | PASSED |
| Missing-value propagation | PASSED |
| Top-partner validation | PASSED |
| Gas price completeness | PASSED |
| Baseline source integrity | PASSED |
| Baseline analytical output integrity | PASSED |
| Refreshed snapshot integrity | PASSED |

### 11.3 October Forecast Evaluation

Script:

`scripts/evaluate_october_forecasts.py`

Execution command:

```bash
python scripts/evaluate_october_forecasts.py --snapshot 2026-11-29_121749_UTC
```

The preserved October forecasts were evaluated against the newly available published total import observations.

The original forecasts were not retrained, replaced or adjusted using refreshed historical observations.

| Country | Original Recommended Forecast | Published Actual | Status |
|---|---:|---:|---|
| Belgium | 3,139.965322 | 3,195.300 | Evaluated |
| Cyprus | 0.000000 | 0.000 | Evaluated |
| Germany | 6,738.143000 | Missing | Excluded |
| Italy | 4,870.226185 | 4,918.616 | Provisional actual |
| Latvia | 157.496000 | 129.356 | Evaluated |

All quantities are expressed in million cubic metres.

### 11.4 Recommended Forecast Performance

| Metric | Result |
|---|---:|
| Reporting countries | 5 |
| Evaluated countries | 4 |
| Evaluation coverage | 80% |
| MAE | 32.966123 |
| RMSE | 39.355306 |
| Mean signed error | -18.896123 |
| WAPE | 1.599662% |
| MAPE | 8.156494% |
| MAPE observations | 3 |

MAE, RMSE and mean signed error are expressed in million cubic metres.

MAPE excludes observations with zero actual imports.

Germany is excluded because its October actual is unavailable.

Italy's actual is provisional.

### 11.5 Common-Sample Forecast Comparison

| Forecasting Strategy | Observations | MAE | RMSE | WAPE |
|---|---:|---:|---:|---:|
| Ridge Regression | 4 | 28.904950 | 37.029145 | 1.402596% |
| Recommended Model | 4 | 32.966123 | 39.355306 | 1.599662% |
| Last-Month Naive | 4 | 198.035250 | 299.932508 | 9.609546% |
| Seasonal Naive | 4 | 265.586250 | 408.363279 | 12.887419% |

All strategies are compared on the same four available actual observations.

The Recommended Model represents the original country-specific model selection strategy rather than a separately trained forecasting algorithm.

Ridge Regression achieved the lowest MAE in this single-month evaluation.

This does not establish general model superiority or justify retrospectively changing the original model recommendations.

### 11.6 Provisional Data Sensitivity

| Evaluation Sample | Observations | MAE | RMSE | WAPE |
|---|---:|---:|---:|---:|
| All available actuals | 4 | 32.966123 | 39.355306 | 1.599662% |
| Excluding provisional actuals | 3 | 27.824893 | 35.841253 | 2.510776% |

The sensitivity analysis evaluates the effect of excluding Italy's provisional actual.

The evaluation represents a subsequent-release comparison of preserved forecasts. Original forecast creation timing has not been independently authenticated.

## 12. Cached-Source Refresh Reproducibility

### 12.1 Validation Environment

- Python version: 3.12.8
- Environment: uc2_reproducibility
- Dependency specification: `requirements.txt`
- Validation date: 29 November 2026

### 12.2 Regeneration Procedure

The original generated refresh outputs were moved outside the repository.

Only the two cached source snapshots and their source manifest remained inside the refresh snapshot directory before regeneration.

The analytical mart and forecast evaluation scripts were executed again using the preserved cached source files.

No new source retrieval was required.

The regenerated output files were compared against the backed-up originals using SHA-256 checksums.

### 12.3 Reproducibility Results

| Validation | Result |
|---|---|
| Analytical CSV outputs | 11 |
| Forecast evaluation CSV outputs | 3 |
| Generated JSON validation reports | 2 |
| Original output files | 16 |
| Regenerated output files | 16 |
| Exact SHA-256 matches | 16 |
| Missing files | 0 |
| Unexpected files | 0 |
| Mismatched files | 0 |
| Exact output reproducibility | 100% |
| Cached-source reproducibility | PASSED |

Exact byte-for-byte reproducibility was demonstrated within the existing isolated Python environment.

Fresh-clone validation of the refreshed pipeline remains pending.

Cross-environment reproducibility of the refreshed outputs has not been tested.

### 12.4 Consolidated Validation

Script:

`scripts/finalize_refresh_validation.py`

Execution command:

```bash
python scripts/finalize_refresh_validation.py --snapshot 2026-11-29_121749_UTC --backup "<backup_directory>"
```

The backup directory must contain the original generated outputs against which regenerated outputs are compared.

The script verifies:

- Baseline source checksums.
- Refreshed source checksums.
- Analytical output checksums.
- Forecast evaluation output checksums.
- Original forecast integrity.
- Published actual integrity.
- Exact regenerated output equivalence.

The consolidated validation manifest is generated outside the Processed directory so that the original 16 reproducible outputs remain unchanged.

Final consolidated validation: PASSED.

The analytical validation report retains forecast evaluation as PENDING because it is generated before the separate forecast evaluation stage.

The forecast evaluation report and consolidated validation manifest record the completed forecast evaluation status.

## 13. Source and Validation Evidence Register

| Evidence | Repository Location |
|---|---|
| Master source manifest | `docs/source_manifest.json` |
| Live source probe evidence | `docs/source_probe_results.txt` |
| Baseline reproducibility documentation | `docs/REPRODUCIBILITY.md` |
| Refreshed source manifest | `Data/Refresh/2026-11-29_121749_UTC/source_manifest.json` |
| Consolidated validation manifest | `Data/Refresh/2026-11-29_121749_UTC/final_validation_manifest.json` |
| Analytical validation report | `Data/Refresh/2026-11-29_121749_UTC/Processed/refresh_validation_report.json` |
| Forecast evaluation report | `Data/Refresh/2026-11-29_121749_UTC/Processed/Forecast_Evaluation/october_forecast_evaluation_report.json` |

The machine-readable reports retain the detailed output checksums and full-precision evaluation metrics.

## 14. Known Limitations

1. The original official Eurostat snapshot release date has not been independently verified.
2. The original download dates of the cached baseline files are not established.
3. The cached World Bank workbook contains additional comparison worksheets, preventing certification as an unchanged official historical publication.
4. The selected baseline World Bank gas price series matches the subsequently retrieved workbook, but authentication against the original historical publication remains outstanding.
5. Eurostat reporting completeness differs between countries, partners and observation periods.
6. Ten Eurostat observations remain unavailable in the refreshed snapshot.
7. Selected-partner concentration does not represent the complete supplier universe.
8. Monthly source publication operates with a reporting lag.
9. Historical source observations may be revised.
10. Source-specific licensing exceptions must be respected before wider redistribution.
11. The World Bank workbook retrieval URL may change with future releases.
12. The automated refresh uses a fixed October 2026 analytical endpoint.
13. Automatic discovery of future releases has not been validated.
14. Live source results represent the source state observed on 29 November 2026 and may change in subsequent executions.
15. Germany's October actual is unavailable.
16. Italy's October actual is provisional.
17. Forecast evaluation covers one additional month and four available reporting countries.
18. Original forecast creation timing has not been independently authenticated.
19. MAPE excludes observations with zero actual imports.
20. Exact refreshed output reproducibility has been demonstrated within the existing isolated Python environment.
21. Fresh-clone validation of the refreshed pipeline remains pending.
22. Cross-environment reproducibility of the refreshed outputs has not been tested.
23. A pandas FutureWarning concerning missing-value representations remains non-blocking under the pinned environment.

## 15. References

European Commission, Eurostat. Natural gas imports - monthly data, nrg_ti_gasm.

https://ec.europa.eu/eurostat/web/products-datasets/-/nrg_ti_gasm

European Commission, Eurostat. Statistics API.

https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_ti_gasm

European Commission, Eurostat. Copyright notice and free reuse of data.

https://ec.europa.eu/eurostat/help/copyright-notice

World Bank. Commodity Markets - Commodity Price Data (The Pink Sheet).

https://www.worldbank.org/en/research/commodity-markets

World Bank. Retrieved monthly commodity price workbook.

https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/CMO-Historical-Data-Monthly.xlsx

World Bank. Data Access and Licensing.

https://datacatalog.worldbank.org/public-licenses

Creative Commons. Attribution 4.0 International.

https://creativecommons.org/licenses/by/4.0/

## 16. Documentation and Validation Status

| Milestone | Status |
|---|---|
| Cached source identification | COMPLETE |
| Raw source checksums | COMPLETE |
| Analytical dimension mapping | COMPLETE |
| Temporal coverage documentation | COMPLETE |
| European gas price completeness | PASSED |
| General source licensing documentation | COMPLETE |
| Historical source authentication | PARTIAL |
| Baseline computational reproducibility | PASSED |
| Machine-readable source manifest | COMPLETE |
| Automated cached source integrity verification | PASSED |
| Live Eurostat API connectivity | PASSED |
| Live World Bank workbook retrieval | PASSED |
| Live source probe execution | PASSED |
| Repeat probe checksum consistency | PASSED |
| Live probe evidence preservation | COMPLETE |
| New monthly period identification | COMPLETE |
| Post-probe cached source integrity | PASSED |
| Persistent caching of new source snapshots | COMPLETE |
| Controlled automated source refresh | PASSED |
| JSON-stat decoding | PASSED |
| Historical revision analysis | PASSED |
| Baseline methodology reconciliation | PASSED |
| Refreshed analytical mart | PASSED |
| Dynamic data quality validation | PASSED |
| October forecast evaluation | PASSED |
| Provisional data sensitivity analysis | COMPLETE |
| Cached-source output regeneration | PASSED |
| Exact refreshed output reproducibility | PASSED - 16/16 |
| Consolidated validation manifest | COMPLETE |
| Baseline source and output preservation | PASSED |
| Automatic future-release discovery | NOT VALIDATED |
| Refreshed pipeline fresh-clone validation | PENDING |
| Refreshed pipeline cross-environment validation | NOT TESTED |

Overall status:

PASSED WITH DOCUMENTED LIMITATIONS.

Cached source documentation, computational reproducibility, automated source integrity verification, live source probing, controlled source refresh, historical revision analysis, refreshed analytical mart generation and subsequent-release forecast evaluation have been successfully completed.

All 16 refreshed analytical and forecast evaluation outputs were regenerated with exact SHA-256 checksum equivalence within the existing isolated Python environment.

Historical source authentication remains partial. Fresh-clone validation and automatic discovery of future source releases remain outstanding.

The original baseline sources, analytical outputs, forecasting results and Power BI dashboard remain preserved.
