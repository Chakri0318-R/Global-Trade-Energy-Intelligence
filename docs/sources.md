# Data Source Documentation and Provenance

## 1. Project Information

- Project: Global Trade Energy Intelligence
- Use Case: UC2 - Natural Gas Import Dependency and Forecasting
- Institution: International School of Management (ISM), Munich
- Documentation Version: 1.1.0
- Last Updated: 29 November 2026
- Source Type: Public statistical and commodity market data
- Baseline Analytical Period: January 2021 - September 2026

## 2. Source Overview

The project integrates two publicly accessible datasets to analyse European natural gas import dependency, supplier concentration, market exposure and next-month import forecasting.

| Source | Dataset | Purpose |
|---|---|---|
| Eurostat | nrg_ti_gasm | Monthly natural gas import quantities |
| World Bank | Commodity Price Data - Pink Sheet | European natural gas benchmark prices |

The original cached input files are preserved under `Data/Raw/` to support computational reproducibility and protect the validated analytical results from subsequent source revisions.

Live source probing is performed separately from the baseline analytical pipeline.

## 3. Source 01 - Eurostat

### 3.1 Source Identification

- Publisher: European Commission - Eurostat
- Dataset Code: nrg_ti_gasm
- Dataset Name: Natural gas imports - monthly data
- Source URL: https://ec.europa.eu/eurostat/web/products-datasets/-/nrg_ti_gasm
- Statistics API: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_ti_gasm
- File Format: TSV
- Frequency: Monthly
- Repository File: `Data/Raw/estat_nrg_ti_gasm (1).tsv`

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
| partner | Trading partner | AL, CA, RU, CH, UK |
| unit | Measurement unit | MIO_M3 |
| geo | Reporting country | BE, CY, DE, IT, LV |
| TIME_PERIOD | Monthly observation period | 2021-01 to 2026-09 |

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

Total import quantities and selected-partner contributions must be distinguished when calculating coverage and dependency indicators.

### 3.7 Missing Values and Observation Flags

- A colon (`:`) represents an unavailable observation.
- A numerical zero represents a reported zero.
- Missing observations must not automatically be interpreted as zero imports.
- Statistical flags and qualifiers require consideration during interpretation.
- The latest month column does not guarantee complete reporting-country or partner-level coverage.

### 3.8 Licensing and Attribution

Eurostat generally permits reuse of its statistical data with appropriate attribution, subject to applicable exceptions and dataset-specific conditions.

Modifications to source data must be disclosed.

Official reuse policy:

https://ec.europa.eu/eurostat/help/copyright-notice

Suggested attribution:

Source: European Commission, Eurostat, dataset nrg_ti_gasm, cached project snapshot with monthly columns through September 2026.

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
- Repository File: `Data/Raw/CMO-Historical-Data-Monthly.xlsx`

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

### 4.4 Price Series Completeness

The European natural gas price series was inspected for the selected analytical period.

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

Selected observations:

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

The selected European natural gas price series has passed internal completeness checks. Independent reconciliation against an authenticated official historical release remains outstanding.

### 4.6 Licensing and Attribution

The World Bank's general open-data licensing policy establishes Creative Commons Attribution 4.0 International (CC BY 4.0), together with additional World Bank terms, as the default licence for its own open datasets.

Appropriate attribution and disclosure of modifications are required. Dataset-specific exceptions and third-party rights may apply.

Official licensing policy:

https://datacatalog.worldbank.org/public-licenses

Creative Commons licence:

https://creativecommons.org/licenses/by/4.0/

The specific licensing conditions applicable to every commodity series in the cached workbook have not been independently established.

Suggested attribution:

Source: World Bank, Commodity Price Data (The Pink Sheet), Monthly Prices, Natural gas, Europe, workbook stating an update date of 2 October 2026.

Data have been extracted and transformed for academic analytical purposes.

## 5. Temporal Alignment

| Attribute | Period |
|---|---|
| Eurostat monthly column coverage | January 2008 - September 2026 |
| World Bank monthly period coverage | January 1960 - September 2026 |
| Common source calendar range | January 2008 - September 2026 |
| Potential common monthly periods | 225 |
| Baseline analytical start | January 2021 |
| Baseline analytical end | September 2026 |
| Selected analytical periods | 69 |

The analytical period represents the selected intersection of the two source calendars.

The presence of corresponding monthly periods does not establish that all Eurostat country-partner observations are complete.

The European natural gas price series contains valid numerical observations for all 69 selected months. Import observation availability must be evaluated separately.

## 6. Analytical Integration

The source integration follows the following logical process:

1. Preserve cached source files.
2. Verify source file integrity.
3. Identify relevant source dimensions and variables.
4. Filter the selected countries, partners, energy product and measurement unit.
5. Harmonize monthly observation periods.
6. Evaluate missing values and observation availability.
7. Integrate the European natural gas price series.
8. Construct analytical datasets and the decision mart.
9. Calculate supplier concentration and exposure indicators.
10. Evaluate forecasting models.
11. Export analytical results for Power BI.

European benchmark gas prices provide market context. Their relationship with import quantities must not be interpreted as evidence of causality without additional analysis.

Forecasting inputs must respect chronological availability and avoid the use of future price information.

## 7. Automated Cached Source Integrity Verification

### 7.1 Machine-Readable Manifest

The source metadata and integrity checksums are maintained in:

`docs/source_manifest.json`

Current manifest version: 1.1.0.

The manifest records:

- Source identifiers and URLs.
- Repository-relative file paths.
- File sizes and SHA-256 checksums.
- Source dimensions and analytical scope.
- Available release metadata.
- Provenance limitations.
- Live source probe results.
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

The five missing observation positions have not yet been individually identified.

The latest returned month does not establish complete reporting-country or partner-level coverage for that month.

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

The live workbook retrieval URL may require updating when subsequent releases are published.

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

This provides an opportunity to demonstrate controlled source refresh and evaluate the previously generated October 2026 forecasts against newly published actual observations, subject to data availability and consistent measurement definitions.

The original forecasting results and chronological evaluation must remain unchanged.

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

## 9. Source Refresh and Version Management

The intended controlled source refresh process includes:

1. Retrieve the selected data through the Eurostat public Statistics API.
2. Retrieve the World Bank monthly commodity price workbook.
3. Preserve newly acquired source snapshots separately.
4. Record retrieval timestamps and available publisher release metadata.
5. Generate SHA-256 checksums for the new snapshots.
6. Compare the baseline and refreshed source manifests.
7. Validate schema, observation coverage and data quality.
8. Identify newly available monthly periods and historical revisions.
9. Generate refreshed analytical outputs separately.
10. Document the changes and their analytical implications.

New source releases must not silently overwrite the validated historical snapshots.

Current implementation status:

- Live source retrieval: VERIFIED.
- New monthly period identification: VERIFIED.
- Cached source preservation: VERIFIED.
- Persistent caching of new live snapshots: PENDING.
- Automated refresh pipeline: PENDING.
- Refreshed analytical mart: PENDING.

The live source probe is not equivalent to a complete automated source refresh.

## 10. Known Limitations

1. The original official Eurostat snapshot release date has not been independently verified.
2. The original download dates of the cached files are not established.
3. The cached World Bank workbook contains additional comparison worksheets, preventing certification as an unchanged official publication.
4. Independent reconciliation of cached World Bank price values with an authenticated historical release remains outstanding.
5. Eurostat reporting completeness may differ between countries, partners and observation periods.
6. Five missing observation positions were identified in the live Eurostat response but have not yet been individually classified.
7. Selected-partner concentration does not represent the complete supplier universe.
8. Monthly source publication operates with a reporting lag.
9. Historical source observations may be revised.
10. Source-specific licensing exceptions must be respected before wider redistribution.
11. The World Bank workbook retrieval URL may change with future releases.
12. Live source payloads were retrieved into memory but have not yet been preserved as new cached snapshots.
13. Automated source refresh and refreshed analytical mart generation remain outstanding.
14. Live probe results represent the source state observed on 29 November 2026 and are not guaranteed to remain identical in subsequent executions.

## 11. References

European Commission, Eurostat. Natural gas imports - monthly data, nrg_ti_gasm.

https://ec.europa.eu/eurostat/web/products-datasets/-/nrg_ti_gasm

European Commission, Eurostat. Statistics API.

https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_ti_gasm

European Commission, Eurostat. Copyright notice and free reuse of data.

https://ec.europa.eu/eurostat/help/copyright-notice

World Bank. Commodity Markets - Commodity Price Data (The Pink Sheet).

https://www.worldbank.org/en/research/commodity-markets

World Bank. Data Access and Licensing.

https://datacatalog.worldbank.org/public-licenses

Creative Commons. Attribution 4.0 International.

https://creativecommons.org/licenses/by/4.0/

## 12. Documentation Status

| Milestone | Status |
|---|---|
| Cached source identification | COMPLETE |
| Raw source checksums | COMPLETE |
| Analytical dimension mapping | COMPLETE |
| Temporal coverage documentation | COMPLETE |
| European gas price completeness | PASSED |
| General source licensing documentation | COMPLETE |
| Historical source authentication | PARTIAL |
| Cached-data computational reproducibility | PASSED |
| Machine-readable source manifest | COMPLETE |
| Automated cached source integrity verification | PASSED |
| Live Eurostat API connectivity | PASSED |
| Live World Bank workbook retrieval | PASSED |
| Live source probe execution | PASSED |
| Repeat probe checksum consistency | PASSED |
| Live probe evidence preservation | COMPLETE |
| New monthly period identification | COMPLETE |
| Post-probe cached source integrity | PASSED |
| Persistent caching of new live snapshots | PENDING |
| Automated source refresh | PENDING |
| Refreshed analytical mart | PENDING |

Overall status:

Cached source documentation, computational reproducibility, automated source integrity verification and live source probing have been completed successfully.

Historical source authentication remains partial. Controlled automated refresh and refreshed analytical output generation constitute the next implementation milestone.
