Data Source Documentation and Provenance



1\. Project Information



Project: Global Trade Energy Intelligence

Use Case: UC2 – Natural Gas Import Dependency and Forecasting

Institution: International School of Management (ISM), Munich

Documentation Date: 29 November 2026

Source Type: Public statistical and commodity market data

Analytical Period: January 2021 – September 2026



2\. Source Overview



The project integrates two publicly accessible datasets to analyse European natural gas import dependency, supplier concentration, market exposure and next-month import forecasting.



| Source | Dataset | Purpose |

|---|---|---|

| Eurostat | nrg\_ti\_gasm | Monthly natural gas import quantities |

| World Bank | Commodity Price Data – Pink Sheet | European natural gas benchmark prices |



The cached input files are maintained in the repository under `Data/Raw/` to support reproducibility and protect the analytical results from subsequent source revisions.



3\. Source 01 – Eurostat



&#x20;3.1 Source Identification



&#x20; Publisher: European Commission – Eurostat

&#x20; Dataset Code: nrg\_ti\_gasm

&#x20; Dataset Description: Monthly natural gas imports by partner country

&#x20; Source URL: https://ec.europa.eu/eurostat/web/products-datasets/-/nrg\_ti\_gasm

&#x20; Statistics API Endpoint:\*\* https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg\_ti\_gasm

&#x20; File Format: TSV

&#x20; Frequency: Monthly

&#x20; Repository File: `Data/Raw/estat\_nrg\_ti\_gasm (1).tsv`



&#x20;3.2 Snapshot Integrity



| Attribute | Value |

|---|---|

| File size | 29,067,057 bytes |

| Earliest month column | January 2008 |

| Latest month column | September 2026 |

| Monthly columns | 225 |

| Local file modification date | 21 October 2026, 21:04:41 |

| Local file creation date | 23 November 2026, 19:36:43 |

| Official snapshot release date | Not independently verified |



SHA-256 checksum:



`672c4499a40809194da0fbfa1c02c8a08f532d108782da3da9c5d7fb8c0a5b52`



The local filesystem timestamps are retained as supplementary provenance information. They are not treated as verified publication or download dates.



&#x20;3.3 Dataset Structure



The original TSV file contains the following dimension structure:



`freq,siec,partner,unit,geo\\TIME\_PERIOD`



| Dimension | Description | Selected Value |

|---|---|---|

| freq | Observation frequency | M |

| siec | Energy product classification | G3000 |

| partner | Trading partner | AL, CA, RU, CH, UK |

| unit | Measurement unit | MIO\_M3 |

| geo | Reporting country | BE, CY, DE, IT, LV |

| TIME\_PERIOD | Monthly observation period | 2021-01 to 2026-09 |



&#x20;3.4 Reporting Countries



| Country Code | Country |

|---|---|

| BE | Belgium |

| CY | Cyprus |

| DE | Germany |

| IT | Italy |

| LV | Latvia |



&#x20;3.5 Selected Trading Partners



| Partner Code | Country |

|---|---|

| AL | Albania |

| CA | Canada |

| RU | Russia |

| CH | Switzerland |

| UK | United Kingdom |



&#x20;3.6 Measurement and Interpretation



\- Energy product: Natural gas.

\- Product code: G3000.

\- Measurement unit: Million cubic metres.

\- Unit code: MIO\_M3.

\- Observation frequency: Monthly.



The selected reporting countries and partner categories define the bounded analytical scope.



Concentration indicators calculated within the selected partner universe must not be interpreted as concentration across all possible suppliers.



Total import quantities and selected-partner contributions must be distinguished when calculating and interpreting coverage and dependency indicators.



&#x20;3.7 Missing Values and Observation Flags



The Eurostat source contains both missing-value markers and numerical observations.



\- A colon (`:`) represents an unavailable observation.

\- A numerical zero represents a reported zero.

\- Missing observations must not automatically be interpreted as zero imports.

\- Statistical flags and qualifiers require consideration during data interpretation.

\- The latest available month column does not guarantee complete reporting-country or partner-level coverage.



&#x20;3.8 Licensing and Attribution



Eurostat generally permits reuse of its statistical data with appropriate source attribution, subject to applicable exceptions and dataset-specific conditions.



Modifications to source data must be disclosed.



Official reuse policy:



https://ec.europa.eu/eurostat/help/copyright-notice



Suggested attribution:



Source: European Commission, Eurostat, dataset nrg\_ti\_gasm, cached project snapshot with monthly columns through September 2026.



Data have been filtered, transformed and analysed for academic purposes by the project team. Eurostat is not responsible for the modifications, analytical results or interpretations presented in this project.



4\. Source 02 – World Bank



&#x20;4.1 Source Identification



&#x20; Publisher: World Bank

&#x20; Dataset: World Bank Commodity Price Data (The Pink Sheet)

&#x20; Source URL: https://www.worldbank.org/en/research/commodity-markets

&#x20; File Format: XLSX

&#x20; Frequency: Monthly

&#x20; Relevant Worksheet: Monthly Prices

&#x20; Selected Variable: Natural gas, Europe

&#x20; Measurement Unit: Nominal USD per million British thermal units (USD/MMBtu)

&#x20; Repository File: `Data/Raw/CMO-Historical-Data-Monthly.xlsx`



&#x20;4.2 Snapshot Integrity



| Attribute | Value |

|---|---|

| File size | 593,126 bytes |

| Worksheet dimensions | 807 rows × 72 columns |

| Earliest monthly period | January 1960 |

| Latest monthly period | September 2026 |

| Stated workbook update date | 2 October 2026 |

| Relevant worksheet | Monthly Prices |

| Metadata and header rows | 6 |

| Observation rows | 801 |



SHA-256 checksum:



`28224459fbfacf4c6eef5de418fe28751fa31c79e6c9659dfd0bd7079e876045`



The update date was obtained directly from the metadata displayed in the Monthly Prices worksheet.



&#x20;4.3 Relevant Data Fields



| Source Field | Analytical Purpose |

|---|---|

| Monthly period | Temporal alignment |

| Natural gas, Europe | European benchmark gas price |

| USD/MMBtu | Price measurement unit |



The monthly period is represented in the source workbook using the YYYY\\Mmm convention, for example `2026M09`.



The period is harmonized with the Eurostat monthly observation key during preprocessing.



&#x20;4.4 Price Series Completeness



The European natural gas price series was independently inspected for the selected analytical period.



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



&#x20;4.5 Workbook Provenance



The cached workbook contains the following worksheets:



\- Mismatch Details

\- Monthly Prices

\- Monthly Indices

\- Sheet1

\- Description

\- Index Weights



The Mismatch Details worksheet contains evidence of an earlier comparison between workbook versions.



Consequently, the cached workbook cannot currently be certified as a byte-for-byte unchanged copy of the original World Bank publication.



The workbook is preserved because it represents the input used in the validated computational pipeline.



The selected European natural gas price series has passed internal completeness checks. Independent reconciliation against an authenticated official historical release remains outstanding.



&#x20;4.6 Licensing and Attribution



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



5\. Temporal Alignment



| Attribute | Period |

|---|---|

| Eurostat monthly column coverage | January 2008 – September 2026 |

| World Bank monthly period coverage | January 1960 – September 2026 |

| Common source calendar range | January 2008 – September 2026 |

| Potential common monthly periods | 225 |

| Selected analytical start | January 2021 |

| Selected analytical end | September 2026 |

| Selected analytical periods | 69 |



The analytical period represents the selected intersection of the two source calendars.



The presence of corresponding monthly periods does not establish that all Eurostat country-partner observations are complete.



The European natural gas price series contains valid numerical observations for all 69 selected months. Import observation availability must be evaluated separately.



6\. Analytical Integration



The source integration follows the following logical process:



1\. Preserve cached source files.

2\. Verify source file integrity.

3\. Identify relevant source dimensions and variables.

4\. Filter the selected countries, partners, energy product and measurement unit.

5\. Harmonize monthly observation periods.

6\. Evaluate missing values and observation availability.

7\. Integrate the European natural gas price series.

8\. Construct analytical datasets and the decision mart.

9\. Calculate supplier concentration and exposure indicators.

10\. Evaluate forecasting models.

11\. Export analytical results for Power BI.



European benchmark gas prices provide market context. Their relationship with import quantities must not be interpreted as evidence of causality without additional analysis.



Forecasting inputs must respect chronological availability and avoid the use of future price information.



7\. Source Integrity Verification



SHA-256 checksums were independently generated for both cached input files on 29 November 2026.



| Source | File Size (Bytes) | Checksum Recorded |

|---|---:|---|

| Eurostat | 29,067,057 | Yes |

| World Bank | 593,126 | Yes |



The checksums establish the identity and integrity of the cached files used by the project. They do not independently authenticate the files against their original publishers.



The project maintains the cached source files separately from processed datasets and analytical outputs.



Computational reproducibility results are documented in:



`docs/REPRODUCIBILITY.md`



8\. Source Refresh and Version Management



The intended source refresh process includes:



\- Retrieval through the Eurostat public Statistics API.

\- Automated retrieval of the World Bank monthly commodity price workbook.

\- Preservation of newly acquired source snapshots.

\- Recording retrieval timestamps and available publisher release metadata.

\- Generation of new SHA-256 checksums.

\- Comparison of source releases and available monthly periods.

\- Validation of schema, observation coverage and data quality.

\- Controlled regeneration of analytical outputs.



New source releases must not silently overwrite the validated historical snapshots.



Current implementation status: Cached-source computational reproducibility has been verified. Automated source refresh and release comparison have not yet been validated.



9\. Known Limitations



1\. The original official Eurostat snapshot release date has not been independently verified.

2\. The original download dates of the cached files are not established.

3\. The World Bank workbook contains additional comparison worksheets, preventing certification as an unchanged official publication.

4\. Independent reconciliation of the World Bank price values with an authenticated historical release remains outstanding.

5\. Eurostat reporting completeness may differ between countries, partners and observation periods.

6\. Selected-partner concentration does not represent the complete supplier universe.

7\. Monthly source publication operates with a reporting lag.

8\. Historical source observations may be revised.

9\. Source-specific licensing exceptions must be respected before wider redistribution.

10\. Live API ingestion and automated refresh verification remain outstanding.



10\. References



European Commission, Eurostat. Monthly natural gas import dataset, nrg\_ti\_gasm.



https://ec.europa.eu/eurostat/web/products-datasets/-/nrg\_ti\_gasm



European Commission, Eurostat. Copyright notice and free reuse of data.



https://ec.europa.eu/eurostat/help/copyright-notice



World Bank. Commodity Markets – Commodity Price Data (The Pink Sheet).



https://www.worldbank.org/en/research/commodity-markets



World Bank. Data Access and Licensing.



https://datacatalog.worldbank.org/public-licenses



Creative Commons. Attribution 4.0 International.



https://creativecommons.org/licenses/by/4.0/



11\. Documentation Status



\- Cached source identification: COMPLETE

\- Raw source checksums: COMPLETE

\- Analytical dimension mapping: COMPLETE

\- Temporal coverage documentation: COMPLETE

\- European gas price completeness verification: PASSED

\- General source licensing documentation: COMPLETE

\- Historical source provenance: PARTIALLY VERIFIED

\- Cached-data computational reproducibility: PASSED

\- Automated source refresh validation: PENDING



Overall status: Cached source documentation completed, with identified provenance limitations and outstanding refresh requirements.

