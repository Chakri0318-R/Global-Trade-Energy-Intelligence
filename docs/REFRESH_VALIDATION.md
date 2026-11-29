\# Automated Source Refresh and Validation Report



\## 1. Project Information



| Attribute | Details |

|---|---|

| Project | Global Trade Energy Intelligence |

| Use Case | UC2 - Natural Gas Import Dependency and Forecasting |

| Institution | International School of Management (ISM), Munich |

| Programme | MSc Business Intelligence and Data Science |

| Document Version | 1.0.0 |

| Validation Date | 29 November 2026 |

| Refresh ID | 2026-11-29\_121749\_UTC |

| Baseline Period | January 2021 - September 2026 |

| Refreshed Period | January 2021 - October 2026 |

| Overall Status | PASSED WITH DOCUMENTED LIMITATIONS |



\## 2. Executive Technical Summary



The automated source refresh milestone extends the original natural gas import dependency and forecasting pipeline by incorporating an additional monthly reporting period from publicly accessible statistical sources.



The implementation retrieves updated Eurostat natural gas import observations and the World Bank European natural gas benchmark price series, preserves the retrieved source snapshots, identifies historical revisions, reconstructs the baseline analytical methodology and generates an extended analytical mart.



The preserved October 2026 forecasts are subsequently evaluated against newly available published actual import quantities.



The original cached sources, baseline analytical outputs, forecasting results and Power BI dashboard remain preserved.



Key validation outcomes:



| Validation Component | Result |

|---|---|

| Public source retrieval | 2/2 sources passed |

| Refreshed source integrity | 2/2 sources passed |

| Baseline analytical reconciliation | PASSED |

| Refreshed analytical mart | 350 rows x 25 columns |

| Additional analytical rows | 5 |

| Historical Eurostat changed records | 12 |

| Historical gas price revisions | 0 |

| Dynamic data quality validation | PASSED |

| October forecast evaluation coverage | 80% |

| Recommended forecast MAE | 32.966123 |

| Recommended forecast WAPE | 1.599662% |

| Exact regenerated output matches | 16/16 |

| Consolidated validation | PASSED |

| Fresh-clone validation | PENDING |



The results demonstrate a controlled and reproducible fixed-period source refresh within the existing isolated Python environment.



\## 3. Refresh Objectives



The refresh implementation addresses the following objectives:



1\. Retrieve updated public statistical data programmatically.

2\. Preserve newly retrieved source snapshots.

3\. Record source metadata and SHA-256 checksums.

4\. Extend the analytical period by one month.

5\. Detect historical numerical revisions and observation status changes.

6\. Identify missing observations without replacing them with numerical zeros.

7\. Reconstruct the original analytical methodology.

8\. Validate the refreshed analytical mart.

9\. Evaluate preserved forecasts against subsequently available actual observations.

10\. Demonstrate computational reproducibility using cached refreshed sources.

11\. Maintain the integrity of the original project deliverables.

12\. Produce auditable machine-readable validation evidence.



\## 4. Implementation Architecture



\### 4.1 Logical Workflow



```text

Public Data Sources

&#x20;       |

&#x20;       v

Live Source Probe

&#x20;       |

&#x20;       v

Controlled Source Retrieval

&#x20;       |

&#x20;       v

Timestamped Source Snapshot

&#x20;       |

&#x20;       v

Source Integrity Verification

&#x20;       |

&#x20;       v

JSON-stat Decoding and Price Extraction

&#x20;       |

&#x20;       v

Historical Revision Analysis

&#x20;       |

&#x20;       v

Baseline Methodology Reconciliation

&#x20;       |

&#x20;       v

Refreshed Analytical Mart

&#x20;       |

&#x20;       v

Dynamic Data Quality Validation

&#x20;       |

&#x20;       v

October Forecast Evaluation

&#x20;       |

&#x20;       v

Cached-Source Output Regeneration

&#x20;       |

&#x20;       v

Consolidated Validation Manifest

```



\### 4.2 Implementation Components



| Script | Responsibility |

|---|---|

| scripts/verify\_sources.py | Verify original cached source integrity |

| scripts/source\_probe.py | Inspect public source availability and release metadata |

| scripts/refresh\_sources.py | Retrieve and preserve refreshed source snapshots |

| scripts/build\_refreshed\_mart.py | Decode observations, compare historical data and construct the refreshed mart |

| scripts/evaluate\_october\_forecasts.py | Evaluate preserved forecasts against newly available actuals |

| scripts/finalize\_refresh\_validation.py | Consolidate validation evidence and verify exact output reproducibility |



The source retrieval stage requires internet connectivity.



The analytical mart and forecast evaluation stages operate on locally cached source snapshots and do not require new source retrieval.



\## 5. Source Retrieval and Snapshot Management



\### 5.1 Source Configuration



| Attribute | Eurostat | World Bank |

|---|---|---|

| Dataset | nrg\_ti\_gasm | Commodity Price Data - Pink Sheet |

| Data Type | Natural gas import quantities | European natural gas prices |

| Retrieval Format | JSON-stat | XLSX |

| Frequency | Monthly | Monthly |

| Analytical Start | January 2021 | January 2021 |

| Analytical End | October 2026 | October 2026 |

| Measurement Unit | Million cubic metres | USD/MMBtu |



Eurostat analytical dimensions:



\- Frequency: M

\- Energy product: G3000

\- Measurement unit: MIO\_M3

\- Reporting countries: BE, CY, DE, IT, LV

\- Selected trading partners: AL, CA, RU, CH, UK

\- Published total import category: TOTAL



The TOTAL category is retrieved separately and is not treated as an additional selected supplier.



\### 5.2 Source Snapshot Location



Refresh ID:



`2026-11-29\_121749\_UTC`



Snapshot directory:



`Data/Refresh/2026-11-29\_121749\_UTC/`



The refreshed source files are:



\- `eurostat\_nrg\_ti\_gasm.json`

\- `CMO-Historical-Data-Monthly.xlsx`

\- `source\_manifest.json`



The original cached sources remain under `Data/Raw/`.



\### 5.3 Refreshed Source Integrity



| Attribute | Eurostat | World Bank |

|---|---|---|

| HTTP Status | 200 | 200 |

| Publisher Update | 25 November 2026 | 3 November 2026 |

| File Size | 33,655 bytes | 587,760 bytes |

| Latest Analytical Month | October 2026 | October 2026 |

| Retrieval Status | PASSED | PASSED |

| Snapshot Integrity | PASSED | PASSED |



Eurostat SHA-256:



`bb304846c8b3bdec4238d06f8db8e1e0711f8bf1ca3b9c40860a1de2ac1de2da`



World Bank SHA-256:



`3c8d9d8dbb48342fdbf24777c39a8ce8964cc2fd0958f72f6779e6e4ad99cde2`



Detailed source provenance and attribution are documented in:



`docs/sources.md`



Machine-readable source metadata are maintained in:



`docs/source\_manifest.json`



\## 6. JSON-stat Decoding and Observation Quality



\### 6.1 Decoding Methodology



The Eurostat Statistics API returns observations using the JSON-stat data structure.



The refreshed pipeline decodes observations using the dimension order and category indices supplied by the source response.



Dimension order:



`freq, siec, partner, unit, geo, time`



Dimension sizes:



`\[1, 1, 6, 1, 5, 70]`



The expected observation count is:



1 x 1 x 6 x 1 x 5 x 70 = 2,100.



Missing observation positions are retained as missing values.



Reported numerical zeros are preserved as valid observations.



Statistical status flags are retained for subsequent validation and interpretation.



\### 6.2 Observation Quality Results



| Validation Criterion | Result |

|---|---:|

| Expected observation positions | 2,100 |

| Valid numerical observations | 2,090 |

| Missing observations | 10 |

| Reported zero observations | 1,438 |

| Nonzero observations | 652 |

| Flagged observations | 6 |

| Numerical observation availability | 99.52% |



The six flagged observations are included within the numerical observations and are not additional records.



\### 6.3 Missing Observations



| Reporting Country | Period | Missing Categories | Count |

|---|---|---|---:|

| Germany | March 2024 | AL, CA, RU, UK | 4 |

| Germany | October 2026 | AL, CA, RU, CH, UK, TOTAL | 6 |

| Total | | | 10 |



Germany's October 2026 published total import quantity is unavailable in the refreshed snapshot.



Consequently, its October forecast cannot be evaluated against a published actual observation.



\### 6.4 Provisional Observations



Six observations carry the provisional status flag `p`.



All six relate to Italy in October 2026.



The flagged observations include the five selected trading partners and the published TOTAL category.



Italy's published October total is retained in the primary forecast evaluation and excluded in a separate sensitivity analysis.



\### 6.5 World Bank Price Quality



| Validation Criterion | Result |

|---|---:|

| Expected monthly observations | 70 |

| Valid monthly prices | 70 |

| Missing prices | 0 |

| Completeness | 100% |



The selected European natural gas price series is complete across the refreshed analytical period.



\## 7. Historical Revision Analysis



\### 7.1 Comparison Methodology



The baseline and refreshed source observations are compared across their overlapping analytical period:



January 2021 - September 2026.



Eurostat observations are aligned using:



\- Reporting country.

\- Partner category.

\- Monthly observation period.



The comparison distinguishes:



\- Numerically unchanged observations.

\- Previously missing observations that become available.

\- Previously available observations that become missing.

\- Observations missing in both snapshots.

\- Numerical revisions.

\- Statistical status changes.



The absolute numerical comparison tolerance is 1e-8.



\### 7.2 Eurostat Historical Revision Results



| Revision Category | Records |

|---|---:|

| Numerically unchanged | 2,058 |

| Missing to available | 6 |

| Available to missing | 0 |

| Missing in both snapshots | 4 |

| Numerical revisions | 2 |

| Total compared positions | 2,070 |



Additional status comparison:



| Attribute | Records |

|---|---:|

| Statistical status changes | 6 |

| Status-only changes | 4 |

| Numerical and status changes | 2 |

| Distinct changed records | 12 |



The status-change counts overlap with the numerical comparison categories and must not be added directly to the total compared positions.



All distinct changed records relate to September 2026.



\### 7.3 Germany - Newly Available Historical Data



Six previously missing September 2026 observations became available.



| Partner Category | Baseline | Refreshed |

|---|---:|---:|

| AL | Missing | 0.000 |

| CA | Missing | 0.000 |

| CH | Missing | 0.002 |

| RU | Missing | 0.000 |

| UK | Missing | 0.000 |

| TOTAL | Missing | 6,607.694 |



All quantities are expressed in million cubic metres.



Germany's September total was unavailable in the baseline snapshot.



The original October forecast therefore used an August observation as a carry-forward fallback.



The newly available September observation is documented but is not retrospectively incorporated into the preserved October forecast.



\### 7.4 Italy - Numerical Revisions



| September 2026 Observation | Baseline | Refreshed | Difference |

|---|---:|---:|---:|

| Switzerland imports | 595.117 | 595.118 | 0.001 |

| Published total imports | 4,719.915 | 4,787.950 | 68.035 |



All quantities are expressed in million cubic metres.



Italy's published September total increased by approximately 1.44% relative to the baseline value.



The six September provisional flags present in the baseline snapshot are absent in the refreshed snapshot.



These findings demonstrate that previously published observations may change between source releases.



\### 7.5 World Bank Historical Comparison



| Validation | Result |

|---|---:|

| Overlapping monthly prices | 69 |

| Numerically unchanged prices | 69 |

| Numerical revisions | 0 |

| Missing-value transitions | 0 |



All 69 overlapping European natural gas price observations match within the numerical comparison tolerance.



This provides additional corroboration of the selected baseline price series.



It does not independently authenticate the entire original cached workbook or unrelated commodity series.



\### 7.6 Analytical Implications



Historical source revisions may affect:



\- Published total import quantities.

\- Selected-partner coverage.

\- Supplier exposure indicators.

\- Lagged forecasting inputs.

\- Subsequent model training and evaluation.



Preserving dated source snapshots prevents historical results from being silently overwritten.



Forecasts generated from the original baseline remain separate from any future forecasts generated using revised observations.



\## 8. Refreshed Analytical Mart



\### 8.1 Baseline Methodology Reconciliation



Before constructing the refreshed analytical mart, the implementation reconstructs the baseline analytical methodology using the original cached sources.



The reconstructed baseline is compared against the preserved baseline analytical dataset.



The reconciliation uses an absolute numerical tolerance of 1e-8.



Baseline methodology reconciliation: PASSED.



\### 8.2 Analytical Transformations



The refreshed analytical pipeline applies the following transformations:



1\. Filter the selected reporting countries and trading partners.

2\. Preserve published total import quantities separately.

3\. Align observations using monthly reporting keys.

4\. Distinguish missing observations from reported zeros.

5\. Calculate selected-partner import totals.

6\. Calculate selected-partner coverage where the required observations are available.

7\. Calculate selected-partner import shares.

8\. Calculate supplier concentration using HHI.

9\. Identify the largest selected trading partner.

10\. Calculate twelve-month partner-share changes.

11\. Integrate the European natural gas benchmark price series.

12\. Export the refreshed analytical mart and supporting datasets.



\### 8.3 Analytical Indicator Definitions



Selected-partner coverage:



Selected-partner import total / Published total imports x 100.



Partner share:



Individual selected-partner imports / Selected-partner import total x 100.



Herfindahl-Hirschman Index:



Sum of squared selected-partner percentage shares.



The theoretical HHI scale extends from 0 to 10,000.



With five selected partners and complete positive selected-partner imports, the minimum theoretical HHI is 2,000 under equal shares.



Top partner:



The selected partner with the largest import contribution.



Twelve-month share change:



Current partner share minus the corresponding partner share twelve months earlier, expressed in percentage points.



Undefined indicators remain missing when the required observations or valid denominators are unavailable.



The HHI and partner-share indicators describe the selected partner universe rather than the complete supplier universe.



\### 8.4 Baseline and Refreshed Mart Comparison



| Attribute | Baseline | Refreshed | Change |

|---|---:|---:|---:|

| Monthly periods | 69 | 70 | +1 |

| Reporting countries | 5 | 5 | 0 |

| Selected trading partners | 5 | 5 | 0 |

| Analytical rows | 345 | 350 | +5 |

| Analytical columns | 25 | 25 | 0 |

| Duplicate analytical keys | 0 | 0 | 0 |



The five additional rows represent October 2026 reporting-country records.



A complete analytical key does not imply that every underlying source observation is available.



\### 8.5 Refreshed Mart Evidence



Output:



`Data/Refresh/2026-11-29\_121749\_UTC/Processed/uc2\_analysis\_refreshed.csv`



File size:



50,896 bytes.



SHA-256:



`e176051c09861017c8cc32e85b42adbbe13c74d4795fd188c2b9b9adee4824e5`



The refreshed analytical mart is maintained separately from the original Power BI datasets.



The original dashboard has not been repointed to the refreshed analytical mart.



\## 9. Dynamic Data Quality Validation



\### 9.1 Validation Framework



The refreshed pipeline validates source integrity, analytical consistency and output integrity before recording a successful execution.



| Validation Test | Purpose | Result |

|---|---|---|

| Source file integrity | Detect source file modification | PASSED |

| Dimension validation | Confirm expected source categories | PASSED |

| Monthly key completeness | Confirm expected country-month combinations | PASSED |

| Duplicate-key prevention | Prevent duplicate analytical records | PASSED |

| Partner share totals | Validate applicable share totals | PASSED |

| HHI bounds | Detect invalid concentration values | PASSED |

| Coverage bounds | Detect invalid coverage indicators | PASSED |

| Twelve-month share changes | Validate historical share calculations | PASSED |

| Missing-value propagation | Prevent invalid calculations from missing inputs | PASSED |

| Top-partner validation | Confirm largest selected-partner identification | PASSED |

| Gas price completeness | Confirm monthly benchmark price availability | PASSED |

| Baseline reconciliation | Preserve analytical methodology | PASSED |

| Baseline output integrity | Protect original analytical results | PASSED |

| Refresh snapshot integrity | Protect retrieved source payloads | PASSED |



\### 9.2 Validation Interpretation



A passed data quality test does not imply that the underlying public data contain no missing or provisional observations.



The validation framework checks whether such observations are correctly identified, retained and handled according to the analytical methodology.



The ten missing observations and six provisional observations are documented source characteristics rather than undisclosed processing failures.



\### 9.3 Validation Report



`Data/Refresh/2026-11-29\_121749\_UTC/Processed/refresh\_validation\_report.json`



The report contains analytical validation statuses, observation counts, revision counts and output checksums.



\## 10. October 2026 Forecast Evaluation



\### 10.1 Evaluation Objective



The original baseline pipeline generated October 2026 natural gas import forecasts for the five selected reporting countries.



The refreshed Eurostat release provides published October import quantities for four reporting countries.



The evaluation compares the preserved forecasts with these newly available actual observations.



The original forecasts are not retrained, replaced or adjusted using refreshed historical observations.



Original forecast creation timing has not been independently authenticated.



The exercise is therefore described as a subsequent-release evaluation of preserved forecasts rather than independently authenticated prospective forecasting evidence.



\### 10.2 Forecast Evaluation Methodology



The evaluation aligns forecasts and actual observations using:



\- Reporting country.

\- Target month.



The following rules apply:



1\. Missing actual observations are excluded from error calculations.

2\. Reported numerical zeros are retained.

3\. Provisional actual observations are identified.

4\. Percentage errors are undefined for zero actual observations.

5\. Forecasting strategies are compared on a common evaluation sample.

6\. A separate sensitivity analysis excludes provisional actuals.

7\. Original forecast and actual dataset checksums are verified.



\### 10.3 Country-Level Forecast Evaluation



| Country | Recommended Forecast | Published Actual | Absolute Error | Evaluation Status |

|---|---:|---:|---:|---|

| Belgium | 3,139.965322 | 3,195.300 | 55.334678 | Evaluated |

| Cyprus | 0.000000 | 0.000 | 0.000000 | Evaluated |

| Germany | 6,738.143000 | Missing | Undefined | Excluded |

| Italy | 4,870.226185 | 4,918.616 | 48.389815 | Provisional actual |

| Latvia | 157.496000 | 129.356 | 28.140000 | Evaluated |



All quantities and absolute errors are expressed in million cubic metres.



Germany's forecast is preserved despite the absence of a published actual observation.



Cyprus contributes to absolute-error metrics but is excluded from percentage-error calculations that require a nonzero actual.



\### 10.4 Evaluation Metrics



Mean Absolute Error (MAE):



Mean of the absolute differences between predicted and actual quantities.



Root Mean Squared Error (RMSE):



Square root of the mean squared differences between predicted and actual quantities.



Mean Signed Error:



Mean of predicted quantities minus actual quantities.



Weighted Absolute Percentage Error (WAPE):



Sum of absolute forecast errors divided by the sum of absolute actual quantities, multiplied by 100.



Mean Absolute Percentage Error (MAPE):



Mean absolute percentage error across observations with nonzero actual quantities.



\### 10.5 Recommended Forecast Performance



| Metric | Result |

|---|---:|

| Expected reporting countries | 5 |

| Evaluated reporting countries | 4 |

| Evaluation coverage | 80% |

| MAE | 32.966123 |

| RMSE | 39.355306 |

| Mean signed error | -18.896123 |

| WAPE | 1.599662% |

| MAPE | 8.156494% |

| MAPE observations | 3 |



The negative mean signed error indicates average underprediction across the four evaluated observations.



The WAPE result describes aggregate absolute forecast error relative to aggregate actual quantities.



It must not be interpreted as a general forecast accuracy percentage.



\### 10.6 Common-Sample Model Comparison



| Forecasting Strategy | Observations | MAE | RMSE | WAPE |

|---|---:|---:|---:|---:|

| Ridge Regression | 4 | 28.904950 | 37.029145 | 1.402596% |

| Recommended Model | 4 | 32.966123 | 39.355306 | 1.599662% |

| Last-Month Naive | 4 | 198.035250 | 299.932508 | 9.609546% |

| Seasonal Naive | 4 | 265.586250 | 408.363279 | 12.887419% |



The Recommended Model represents the original country-specific model selection strategy.



It is not a separately trained forecasting algorithm.



Ridge Regression achieves the lowest MAE in this single-month common-sample evaluation.



The original recommended strategy achieves an MAE approximately 83.35% lower than the Last-Month Naive strategy for this evaluation sample.



These results do not establish general model superiority across future reporting periods.



The original chronological model evaluation and country-specific recommendations remain unchanged.



\### 10.7 Provisional Data Sensitivity Analysis



| Evaluation Sample | Observations | MAE | RMSE | WAPE |

|---|---:|---:|---:|---:|

| All available actuals | 4 | 32.966123 | 39.355306 | 1.599662% |

| Excluding provisional actuals | 3 | 27.824893 | 35.841253 | 2.510776% |



Excluding Italy's provisional observation reduces the number of evaluated countries from four to three.



MAE and RMSE decrease, while WAPE increases because the aggregate actual quantity used in the denominator changes.



The sensitivity analysis demonstrates the importance of considering observation status and sample composition when interpreting forecasting metrics.



\### 10.8 Business Interpretation



The October evaluation provides evidence that the preserved forecasting approaches can support short-term import planning.



Potential applications include:



\- Monitoring expected import volumes.

\- Identifying differences between expected and reported imports.

\- Supporting scenario discussions.

\- Reviewing country-specific forecasting performance.

\- Monitoring data availability and reporting delays.

\- Identifying when forecasting inputs require revision.



The results should be used as decision-support information rather than guaranteed future import quantities.



\## 11. Cached-Source Computational Reproducibility



\### 11.1 Validation Environment



| Attribute | Configuration |

|---|---|

| Operating System | Windows |

| Python Version | 3.12.8 |

| Environment Name | uc2\_reproducibility |

| Dependency Specification | requirements.txt |

| Validation Date | 29 November 2026 |



Relevant pinned dependencies:



| Package | Version |

|---|---|

| pandas | 2.2.2 |

| numpy | 1.26.4 |

| scikit-learn | 1.5.1 |

| scipy | 1.13.1 |

| openpyxl | 3.1.5 |

| nbconvert | 7.16.4 |

| nbformat | 5.10.4 |

| ipykernel | 6.28.0 |

| requests | 2.32.3 |



The requirements file specifies the project's direct pinned dependencies and selected supporting packages.



It is not a complete transitive dependency lockfile.



\### 11.2 Regeneration Procedure



The initial generated refresh outputs were moved outside the repository into a separate backup directory.



The refresh snapshot directory retained only:



\- Eurostat JSON-stat source snapshot.

\- World Bank XLSX source snapshot.

\- Refreshed source manifest.



The analytical mart generation and forecast evaluation scripts were executed again.



Both scripts used the cached refreshed source files.



No new source retrieval was invoked.



The regenerated output files were compared against the backed-up originals using SHA-256 checksums.



\### 11.3 Output Reproducibility Register



| Generated Output | Exact SHA-256 Match |

|---|---|

| eurostat\_decoded\_observations.csv | PASS |

| eurostat\_flagged\_observations.csv | PASS |

| eurostat\_historical\_comparison.csv | PASS |

| eurostat\_historical\_revisions.csv | PASS |

| eurostat\_missing\_observations.csv | PASS |

| world\_bank\_monthly\_gas\_prices.csv | PASS |

| world\_bank\_historical\_comparison.csv | PASS |

| world\_bank\_historical\_revisions.csv | PASS |

| uc2\_analysis\_refreshed.csv | PASS |

| uc2\_exposure\_shift\_refreshed.csv | PASS |

| uc2\_october\_2026\_actuals.csv | PASS |

| refresh\_validation\_report.json | PASS |

| uc2\_october\_forecast\_evaluation.csv | PASS |

| uc2\_october\_model\_comparison.csv | PASS |

| uc2\_october\_sensitivity\_analysis.csv | PASS |

| october\_forecast\_evaluation\_report.json | PASS |



\### 11.4 Reproducibility Results



| Validation Criterion | Result |

|---|---:|

| Original output files | 16 |

| Regenerated output files | 16 |

| Exact SHA-256 matches | 16 |

| Missing files | 0 |

| Unexpected files | 0 |

| Mismatched files | 0 |

| Exact output match percentage | 100% |



Cached-source reproducibility: PASSED.



All fourteen generated CSV files and both generated JSON validation reports were reproduced with exact byte-for-byte equivalence.



The result applies to regeneration within the existing isolated Python environment.



Fresh-clone validation and cross-environment reproducibility of the refreshed outputs remain unverified.



\## 12. Consolidated Validation Manifest



\### 12.1 Purpose



The consolidated validation manifest combines the evidence produced by the separate source retrieval, analytical mart, forecast evaluation and reproducibility stages.



The manifest verifies:



\- Baseline source file integrity.

\- Refreshed source file integrity.

\- Analytical output checksums.

\- Forecast evaluation output checksums.

\- Original forecast integrity.

\- Published actual integrity.

\- Exact regenerated output equivalence.



\### 12.2 Implementation



Script:



`scripts/finalize\_refresh\_validation.py`



Output:



`Data/Refresh/2026-11-29\_121749\_UTC/final\_validation\_manifest.json`



The consolidated manifest is stored outside the Processed directory.



This preserves the original sixteen-file reproducibility scope.



The manifest records checksums for all sixteen generated outputs and references the supporting validation reports.



\### 12.3 Stage-Specific Report Interpretation



The analytical validation report contains:



`forecast\_evaluation: PENDING`



This reflects the execution order because the analytical report is generated before the separate forecast evaluation stage.



The analytical validation report is intentionally not modified retrospectively.



The subsequent forecast evaluation report and consolidated validation manifest record the completed forecast evaluation status.



This approach preserves deterministic report generation and avoids invalidating the established output checksums.



\### 12.4 Final Consolidated Results



| Validation | Result |

|---|---|

| Baseline sources verified | 2/2 |

| Refreshed sources verified | 2/2 |

| Analytical CSV outputs verified | 11/11 |

| Forecast CSV outputs verified | 3/3 |

| Total reproducible outputs verified | 16/16 |

| Exact SHA-256 matches | 16/16 |

| Original forecasts | UNCHANGED |

| Generated validation reports | UNCHANGED |

| Final consolidated validation | PASSED |



\## 13. Reproduction Instructions



\### 13.1 Environment Preparation



Execute the following commands from Anaconda Prompt:



```bash

conda create --name uc2\_reproducibility python=3.12.8 -y

conda activate uc2\_reproducibility

python -m pip install -r requirements.txt

python -m pip check

```



If the environment already exists, activate it rather than recreating it.



All subsequent commands must be executed from the repository root.



\### 13.2 Verify Baseline Sources



```bash

python scripts/verify\_sources.py

```



Expected result:



`FINAL SOURCE INTEGRITY CHECK: PASSED`



\### 13.3 Optional Live Source Probe



```bash

python scripts/source\_probe.py --case UC2

```



This step requires internet connectivity.



Live source responses may differ from the original recorded probe because public source releases can change.



\### 13.4 Optional New Source Retrieval



```bash

python scripts/refresh\_sources.py

```



This command retrieves the configured public source data and creates a new timestamped snapshot.



It is not required when reproducing the existing cached November 2026 snapshot.



The validated implementation uses a fixed October 2026 analytical endpoint and a specified World Bank workbook URL.



A newly retrieved snapshot must not be assumed to have identical checksums to the preserved November 2026 snapshot.



\### 13.5 Rebuild the Existing Refreshed Analytical Mart



```bash

python scripts/build\_refreshed\_mart.py --snapshot 2026-11-29\_121749\_UTC

```



Expected analytical results:



\- Baseline analytical rows: 345.

\- Refreshed analytical rows: 350.

\- Additional analytical rows: 5.

\- Baseline methodology reconciliation: PASSED.

\- Dynamic data quality tests: PASSED.



\### 13.6 Evaluate Preserved October Forecasts



```bash

python scripts/evaluate\_october\_forecasts.py --snapshot 2026-11-29\_121749\_UTC

```



Expected evaluation results:



\- Available actual observations: 4.

\- Evaluation coverage: 80%.

\- Recommended forecast MAE: approximately 32.966123.

\- Recommended forecast RMSE: approximately 39.355306.

\- Recommended forecast WAPE: approximately 1.599662%.



The original committed baseline forecast dataset must remain intact.



Regenerating the baseline notebooks in a different numerical environment may produce numerically equivalent forecast files with different byte-level checksums.



The refresh evaluation requires the preserved baseline forecast artifact.



\### 13.7 Verify Exact Output Reproducibility



For a complete regeneration test, preserve the original Processed directory outside the repository before rebuilding the analytical mart and forecast evaluation outputs.



After regeneration, execute:



```bash

python scripts/finalize\_refresh\_validation.py --snapshot 2026-11-29\_121749\_UTC --backup "<backup\_directory>"

```



Replace the backup directory placeholder with the actual location containing the original generated outputs.



Expected result in the validated environment:



`FINAL CONSOLIDATED VALIDATION: PASSED`



The original backup used during development is maintained outside the repository.



It is not required for ordinary use of the cached source snapshots or inspection of the committed validation evidence.



\### 13.8 Fresh-Clone Validation



Fresh-clone validation of the refreshed pipeline remains pending at the time of this report.



The planned procedure is:



1\. Clone the committed repository into a separate directory.

2\. Activate the specified Python environment.

3\. Verify the committed source snapshot checksums.

4\. Preserve or remove the committed generated outputs from the working directory.

5\. Regenerate the analytical mart from cached sources.

6\. Regenerate the October forecast evaluation.

7\. Compare regenerated outputs with the recorded reference checksums.

8\. Document the results without modifying the original development repository.



Exact byte-level equivalence in another environment must be tested rather than assumed.



\## 14. Repository Evidence Register



| Evidence | Repository Path |

|---|---|

| Source documentation | docs/sources.md |

| Master source manifest | docs/source\_manifest.json |

| Baseline reproducibility report | docs/REPRODUCIBILITY.md |

| Live probe evidence | docs/source\_probe\_results.txt |

| Refresh validation documentation | docs/REFRESH\_VALIDATION.md |

| Dependency specification | requirements.txt |

| Source integrity script | scripts/verify\_sources.py |

| Live source probe script | scripts/source\_probe.py |

| Source refresh script | scripts/refresh\_sources.py |

| Refreshed analytical mart script | scripts/build\_refreshed\_mart.py |

| Forecast evaluation script | scripts/evaluate\_october\_forecasts.py |

| Consolidated validation script | scripts/finalize\_refresh\_validation.py |



Snapshot-specific evidence:



`Data/Refresh/2026-11-29\_121749\_UTC/`



```text

2026-11-29\_121749\_UTC/

&#x20;   eurostat\_nrg\_ti\_gasm.json

&#x20;   CMO-Historical-Data-Monthly.xlsx

&#x20;   source\_manifest.json

&#x20;   final\_validation\_manifest.json

&#x20;   Processed/

&#x20;       eurostat\_decoded\_observations.csv

&#x20;       eurostat\_missing\_observations.csv

&#x20;       eurostat\_flagged\_observations.csv

&#x20;       eurostat\_historical\_comparison.csv

&#x20;       eurostat\_historical\_revisions.csv

&#x20;       world\_bank\_monthly\_gas\_prices.csv

&#x20;       world\_bank\_historical\_comparison.csv

&#x20;       world\_bank\_historical\_revisions.csv

&#x20;       uc2\_analysis\_refreshed.csv

&#x20;       uc2\_exposure\_shift\_refreshed.csv

&#x20;       uc2\_october\_2026\_actuals.csv

&#x20;       refresh\_validation\_report.json

&#x20;       Forecast\_Evaluation/

&#x20;           uc2\_october\_forecast\_evaluation.csv

&#x20;           uc2\_october\_model\_comparison.csv

&#x20;           uc2\_october\_sensitivity\_analysis.csv

&#x20;           october\_forecast\_evaluation\_report.json

```



The snapshot contains twenty files:



\- Two retrieved source files.

\- One refreshed source manifest.

\- Sixteen reproducible generated outputs.

\- One consolidated validation manifest.



\## 15. Baseline Preservation and Change Control



The automated refresh implementation is intentionally separated from the original analytical pipeline.



| Original Project Component | Preservation Status |

|---|---|

| Original Eurostat cached source | Integrity verified |

| Original World Bank cached source | Integrity verified |

| Baseline analytical datasets | Integrity verified |

| Original October forecasts | Integrity verified |

| Original model recommendations | Unchanged |

| Original Power BI dashboard | Not modified by refresh scripts |

| Original analytical methodology | Numerically reconciled |



The refreshed analytical outputs are stored separately and do not replace the original Power BI data sources.



Historical revisions are documented rather than silently incorporated into previously generated forecasts.



The baseline and refreshed analytical scopes are maintained separately in the master source manifest.



\## 16. Business and Governance Implications



The controlled refresh implementation demonstrates the importance of maintaining versioned analytical data in business intelligence systems.



\### 16.1 Data Availability Risk



Germany's missing October import observations prevent a complete country-level forecast evaluation.



Decision-makers should distinguish unavailable data from genuine zero import quantities.



\### 16.2 Historical Revision Risk



The newly available German September observations and revised Italian September quantities demonstrate that previously published data may change.



Analytical outputs should therefore retain source version information.



\### 16.3 Forecast Monitoring



Subsequent-release evaluation enables comparison between preserved forecasts and published actual observations.



This supports forecast monitoring without retrospectively modifying original predictions.



\### 16.4 Provisional Data Risk



Italy's provisional October actual demonstrates the need to identify statistical flags when evaluating forecasting performance.



Sensitivity analysis provides an additional view of performance under a restricted evaluation sample.



\### 16.5 Analytical Auditability



Source manifests, checksums, revision reports and reproducible output generation provide evidence supporting analytical transparency and controlled change management.



These mechanisms strengthen the ability to investigate discrepancies between different analytical releases.



\## 17. Known Limitations



1\. The original official Eurostat baseline release date has not been independently verified.

2\. The original download dates of the baseline cached sources are not established.

3\. The cached baseline World Bank workbook cannot be authenticated as an unchanged original publication.

4\. Historical price reconciliation covers only the selected European natural gas price series.

5\. The refreshed Eurostat snapshot contains ten missing observations.

6\. Germany's October 2026 actual import quantity is unavailable.

7\. Italy's October 2026 actual import quantity is provisional.

8\. Selected-partner concentration does not represent the complete supplier universe.

9\. The source refresh uses a fixed October 2026 analytical endpoint.

10\. The World Bank retrieval URL may require updating for future releases.

11\. Automatic discovery of future releases has not been validated.

12\. The October forecast evaluation covers one target month and four available reporting countries.

13\. Original forecast creation timing has not been independently authenticated.

14\. MAPE excludes observations with zero actual quantities.

15\. Single-month forecast results do not establish general model superiority.

16\. The refreshed analytical mart has not replaced the original Power BI datasets.

17\. Exact refreshed output reproducibility has been demonstrated within the existing isolated Python environment.

18\. Fresh-clone validation of the refreshed pipeline remains pending.

19\. Cross-environment reproducibility of refreshed outputs has not been tested.

20\. The dependency specification is not a complete transitive environment lockfile.

21\. A pandas FutureWarning concerning missing-value representations remains non-blocking in the pinned environment.

22\. Dataset-specific licensing exceptions must be considered before wider redistribution.



\## 18. Final Validation Status



| Milestone | Status |

|---|---|

| Public source connectivity | PASSED |

| Automated fixed-period source retrieval | PASSED |

| Persistent source snapshot caching | PASSED |

| Refreshed source manifest | COMPLETE |

| JSON-stat decoding | PASSED |

| Missing observation identification | COMPLETE |

| Provisional observation identification | COMPLETE |

| Historical revision analysis | PASSED |

| Baseline methodology reconciliation | PASSED |

| Refreshed analytical mart generation | PASSED |

| Dynamic data quality validation | PASSED |

| Original forecast integrity | PASSED |

| October forecast evaluation | PASSED |

| Provisional data sensitivity analysis | COMPLETE |

| Cached-source output regeneration | PASSED |

| Exact output reproducibility | PASSED - 16/16 |

| Consolidated validation manifest | COMPLETE |

| Master source manifest update | COMPLETE |

| Human-readable source documentation | COMPLETE |

| Refresh validation documentation | COMPLETE |

| Fresh-clone refresh validation | PENDING |

| Cross-environment refresh validation | NOT TESTED |

| Automatic future-release discovery | NOT VALIDATED |



\## 19. Conclusion



The controlled automated source refresh successfully extends the original analytical period from September 2026 to October 2026 while preserving the original project deliverables.



The implementation retrieves and caches updated public source data, identifies historical revisions, validates missing and provisional observations, reconstructs the baseline analytical methodology and generates an extended analytical mart containing 350 country-month records.



The subsequent-release forecast evaluation provides additional evidence concerning the preserved October forecasting results.



The original recommended forecasting strategy achieves an MAE of 32.966123 million cubic metres and a WAPE of 1.599662% across four available reporting countries.



All sixteen generated analytical and forecast evaluation outputs were reproduced with exact SHA-256 checksum equivalence within the existing isolated Python environment.



The consolidated validation process confirms the integrity of the baseline sources, refreshed source snapshots, original forecasts and generated refresh outputs.



The implementation supports controlled data updates, analytical transparency, historical revision monitoring and reproducible business intelligence workflows.



Overall validation status:



PASSED WITH DOCUMENTED LIMITATIONS.



Fresh-clone validation, cross-environment refresh reproducibility and automatic discovery of future source releases remain outstanding.



\## 20. References



European Commission, Eurostat.



Natural gas imports - monthly data, nrg\_ti\_gasm.



https://ec.europa.eu/eurostat/web/products-datasets/-/nrg\_ti\_gasm



European Commission, Eurostat.



Statistics API.



https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg\_ti\_gasm



World Bank.



Commodity Markets - Commodity Price Data (The Pink Sheet).



https://www.worldbank.org/en/research/commodity-markets



Project source provenance:



`docs/sources.md`



Project source manifest:



`docs/source\_manifest.json`



Baseline computational reproducibility:



`docs/REPRODUCIBILITY.md`



Consolidated refresh validation evidence:



`Data/Refresh/2026-11-29\_121749\_UTC/final\_validation\_manifest.json`



