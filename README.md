

&#x20;Global Trade Energy Intelligence



&#x20;European Natural Gas Import Dependency Analysis and Forecasting



An end-to-end Business Intelligence and Data Science project integrating public energy trade data, supplier dependency analysis, machine learning, automated data retrieval and interactive Power BI dashboards.



\---



&#x20;1. Project Overview



This project investigates European natural gas import dependency, supplier concentration, historical changes in trade exposure and short-term import forecasting.



It combines Python-based data engineering and statistical modelling with Power BI to support evidence-based decision-making in energy procurement, supply chain risk management and strategic planning.



The project was developed as part of the MSc Business Intelligence \& Data Science Field Project at the International School of Management (ISM), Munich.



\*\*Use Case:\*\* UC2 – Public Data



\---



&#x20;2. Business Objectives



\- Analyse natural gas import patterns across selected European reporting countries.

\- Identify supplier concentration and potential dependency risks.

\- Monitor changes in supplier exposure over time.

\- Examine natural gas prices alongside import developments.

\- Forecast next-month natural gas import quantities.

\- Compare machine learning models against established forecasting baselines.

\- Develop a reproducible analytical pipeline using public data sources.

\- Communicate analytical findings through interactive management dashboards.



\---



&#x20;3. Analytical Scope



| Parameter | Specification |

|---|---|

| Baseline analysis period | January 2021 – September 2026 |

| Baseline monthly periods | 69 |

| Extended analysis period | January 2021 – October 2026 |

| Extended monthly periods | 70 |

| Reporting countries | Belgium, Cyprus, Germany, Italy, Latvia |

| Selected trading partners | Albania, Canada, Russia, Switzerland, United Kingdom |

| Commodity | Natural gas |

| Import measurement unit | Million cubic metres |

| Data frequency | Monthly |

| Baseline analytical mart | 345 rows |

| Refreshed analytical mart | 350 rows |



Supplier concentration indicators are calculated within the selected partner universe and should not be interpreted as concentration across all global suppliers.



Published total imports are used separately to assess selected-partner coverage and support total-import forecasting.



\---



&#x20;4. Public Data Sources



&#x20;Eurostat



\*\*Dataset:\*\* Natural gas imports – monthly data



\*\*Dataset identifier:\*\* `nrg\_ti\_gasm`



\*\*Source:\*\*



https://ec.europa.eu/eurostat/web/products-datasets/-/nrg\_ti\_gasm



\*\*Statistics API:\*\*



https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg\_ti\_gasm



Selected dimensions:



| Dimension | Code |

|---|---|

| Frequency | M |

| Product | G3000 |

| Unit | MIO\_M3 |

| Reporting countries | BE, CY, DE, IT, LV |

| Selected partners | AL, CA, RU, CH, UK |



&#x20;World Bank



\*\*Dataset:\*\* Commodity Price Data – The Pink Sheet



\*\*Selected variable:\*\* Natural gas, Europe



\*\*Unit:\*\* USD per million British thermal units (USD/MMBtu)



\*\*Source:\*\*



https://www.worldbank.org/en/research/commodity-markets



Detailed source provenance, release information, data limitations and SHA-256 checksums are documented in:



\- \[Source Documentation](docs/sources.md)

\- \[Source Manifest](docs/source\_manifest.json)



\---



&#x20;5. Technology Stack



| Technology | Application |

|---|---|

| Python | Data processing and analytical modelling |

| Pandas | Data transformation and validation |

| NumPy | Numerical computations |

| Scikit-learn | Machine learning and forecasting |

| Jupyter Notebook | Exploratory analysis and reproducible execution |

| Requests | Public data retrieval |

| OpenPyXL | Excel data processing |

| Microsoft Power BI | Interactive dashboards and business reporting |

| Git | Version control |

| GitHub | Repository management and project collaboration |

| SHA-256 | Data integrity and reproducibility verification |



\---



&#x20;6. Project Architecture



```mermaid

flowchart TD

&#x20;   A\[Eurostat Natural Gas Import Data] --> C\[Source Retrieval and Validation]

&#x20;   B\[World Bank Natural Gas Prices] --> C

&#x20;   C --> D\[Data Cleaning and Transformation]

&#x20;   D --> E\[Analytical Data Mart]

&#x20;   E --> F\[Supplier Dependency Analysis]

&#x20;   E --> G\[Forecasting Models]

&#x20;   F --> H\[Power BI Dashboards]

&#x20;   G --> H

&#x20;   C --> I\[Versioned Source Snapshots]

&#x20;   I --> J\[Historical Revision Analysis]

&#x20;   J --> K\[Refreshed Analytical Mart]

&#x20;   K --> L\[Forecast Evaluation]

&#x20;   L --> M\[Reproducibility Validation]

```



The baseline analytical pipeline and the subsequent source-refresh pipeline are maintained separately to preserve the original analytical results and enable transparent comparison with updated public data.



\---



&#x20;7. Analytical Methodology



&#x20;7.1 Data Preparation



\- Filter relevant reporting countries, trading partners, products and measurement units.

\- Transform monthly trade observations into an analytical structure.

\- Preserve the distinction between reported zero values and missing observations.

\- Retain relevant source status flags.

\- Align trade observations with monthly European natural gas prices.

\- Validate analytical keys, temporal coverage and numerical consistency.



&#x20;7.2 Supplier Dependency Analysis



The project uses the following indicators:



\- Natural gas import quantities.

\- Selected-partner import shares.

\- Selected-partner coverage of published total imports.

\- Herfindahl-Hirschman Index (HHI).

\- Largest supplier share.

\- Twelve-month changes in supplier exposure.

\- Supplier concentration and exposure indicators.



HHI is calculated as the sum of squared supplier shares:



$$

HHI = 10,000 \\sum\_{i=1}^{n} s\_i^2

$$



Where each supplier share is expressed as a fraction of selected-partner imports.



&#x20;7.3 Price Context Analysis



European natural gas prices are incorporated to provide market context for observed import developments.



The analysis does not establish a causal relationship between gas prices and import quantities.



&#x20;7.4 Forecasting Methodology



Three forecasting approaches are evaluated:



1\. Last-Month Naive

2\. Seasonal Naive

3\. Ridge Regression



The forecasting framework uses historical import quantities, lagged observations, available price information and temporal features.



A chronological evaluation strategy is used to respect the time-dependent nature of the data and avoid using future observations as forecasting inputs.



Model performance is assessed using:



\- Mean Absolute Error (MAE)

\- Root Mean Squared Error (RMSE)



Country-specific forecast recommendations are retained in the original forecasting outputs.



\---



&#x20;8. Baseline Forecasting Results



The baseline chronological evaluation covers 59 valid forecast observations.



| Forecasting model | MAE | RMSE |

|---|---:|---:|

| Last-Month Naive | 268.25 | 407.79 |

| Ridge Regression | 277.93 | 437.49 |

| Seasonal Naive | 444.31 | 729.84 |



All error measurements are expressed in million cubic metres.



The Last-Month Naive model achieved the lowest aggregate error during the baseline evaluation.



The results demonstrate the importance of comparing machine learning approaches against simple forecasting benchmarks rather than assuming that a more complex model will necessarily perform better.



\---



&#x20;9. Power BI Dashboard



The project includes a six-page interactive Power BI dashboard.



| Page | Analytical focus |

|---|---|

| 1 | Executive Overview |

| 2 | Import Dependency Analysis |

| 3 | Supplier Exposure Shift |

| 4 | Natural Gas Price and Import Context |

| 5 | Forecast Model Performance |

| 6 | October 2026 Forecast |



The dashboard supports management-level monitoring of import developments, supplier concentration, changes in exposure and forecasting results.



&#x20;Dashboard Files



\- \[Power BI Interactive Dashboard](Dashboards/Global%20Trade%20Energy%20Intelligence.pbix)

\- \[Dashboard PDF Preview](Dashboards/Final%20Power%20BI%20Dash%20Boards.pdf)



Microsoft Power BI Desktop is required to open the interactive PBIX file.



The dashboard represents the preserved baseline analysis. The subsequent October source refresh and forecast evaluation are available as separate analytical outputs.



\---



&#x20;10. Automated Source Refresh



A controlled public data refresh was executed on 29 November 2026.



\*\*Refresh identifier:\*\*



`2026-11-29\_121749\_UTC`



The refresh pipeline retrieves Eurostat observations through its Statistics API and downloads the World Bank monthly commodity price workbook.



The refreshed sources are stored separately from the original datasets.



&#x20;Refresh Results



| Indicator | Result |

|---|---:|

| Refreshed monthly periods | 70 |

| Expected Eurostat observations | 2,100 |

| Valid Eurostat observations | 2,090 |

| Missing Eurostat observations | 10 |

| Flagged Eurostat observations | 6 |

| Valid monthly gas prices | 70 |

| Original analytical mart rows | 345 |

| Refreshed analytical mart rows | 350 |

| Additional analytical rows | 5 |



The refresh includes the published TOTAL partner category in addition to the five selected trading partners.



&#x20;Historical Revisions



Comparison of the original and refreshed sources identified:



\- Six previously missing observations that became available.

\- Two historical numerical revisions.

\- Four additional status-only revisions.

\- No numerical changes in the 69 historical European natural gas price observations within the applied numerical tolerance.



The original cached datasets, forecasting outputs and baseline analytical results were preserved.



\---



&#x20;11. October 2026 Forecast Evaluation



The preserved October 2026 forecasts were compared against subsequently retrieved published import observations.



Actual observations were available for four of the five reporting countries.



| Evaluation indicator | Result |

|---|---:|

| Available actual observations | 4 |

| Evaluation coverage | 80% |

| Recommended forecast MAE | 32.97 |

| Recommended forecast RMSE | 39.36 |

| Recommended forecast WAPE | 1.60% |



&#x20;Common-Sample Model Comparison



| Forecasting strategy | MAE | RMSE |

|---|---:|---:|

| Ridge Regression | 28.90 | 37.03 |

| Recommended country-level forecasts | 32.97 | 39.36 |

| Last-Month Naive | 198.04 | 299.93 |

| Seasonal Naive | 265.59 | 408.36 |



The October evaluation uses a limited sample of four countries and should not be interpreted as evidence of general forecasting superiority.



Germany was excluded because its October actual observation was unavailable. Italy's October observation was provisional, while Cyprus reported zero imports.



The evaluation preserves the original forecasts without model retraining or retrospective forecast adjustment. The original forecast creation time has not been independently authenticated.



\---



&#x20;12. Repository Structure



```text

Global-Trade-Energy-Intelligence/

|

|-- Data/

|   |-- Raw/

|   |-- Processed/

|   |   |-- Original Power BI Data Sets/

|   |   |-- Reproducible Pipeline/

|   |-- Refresh/

|       |-- 2026-11-29\_121749\_UTC/

|           |-- Source snapshots

|           |-- Source manifest

|           |-- Final validation manifest

|           |-- Processed/

|               |-- Forecast\_Evaluation/

|

|-- Notebooks/

|   |-- Original EDA/

|   |-- Reproducible Pipeline/

|

|-- Dashboards/

|   |-- Global Trade Energy Intelligence.pbix

|   |-- Final Power BI Dash Boards.pdf

|

|-- docs/

|   |-- sources.md

|   |-- source\_manifest.json

|   |-- source\_probe\_results.txt

|   |-- REPRODUCIBILITY.md

|   |-- REFRESH\_VALIDATION.md

|

|-- scripts/

|   |-- verify\_sources.py

|   |-- source\_probe.py

|   |-- refresh\_sources.py

|   |-- build\_refreshed\_mart.py

|   |-- evaluate\_october\_forecasts.py

|   |-- finalize\_refresh\_validation.py

|

|-- requirements.txt

|-- .gitattributes

|-- .gitignore

|-- README.md

```



The Original EDA and Original Power BI Data Sets directories preserve earlier analytical development artifacts.



The Reproducible Pipeline directories contain the validated baseline computational workflow and its reference outputs.



\---



&#x20;13. Installation and Execution



&#x20;13.1 Clone the Repository



```bash

git clone https://github.com/Chakri0318-R/Global-Trade-Energy-Intelligence.git

cd Global-Trade-Energy-Intelligence

```



Repository access is required while the repository remains private.



GitHub Desktop can also be used to clone the repository.



&#x20;13.2 Create the Python Environment



The validated Python version is 3.12.8.



Using Anaconda Prompt:



```bash

conda create --name uc2\_reproducibility python=3.12.8 -y

conda activate uc2\_reproducibility

python -m pip install -r requirements.txt

python -m pip check

```



Register the Jupyter kernel:



```bash

python -m ipykernel install --user --name uc2\_reproducibility --display-name "Python (UC2 Reproducibility)"

```



&#x20;13.3 Verify Cached Source Integrity



```bash

python scripts/verify\_sources.py

```



This verifies the original cached datasets against their documented file sizes and SHA-256 checksums.



&#x20;13.4 Execute the Baseline Analytical Pipeline



Run the following notebooks sequentially:



1\. `Notebooks/Reproducible Pipeline/UC2 Script1\_reproducibility\_test.ipynb`

2\. `Notebooks/Reproducible Pipeline/UC2 Script2\_reproducibility\_test.ipynb`



Alternatively, execute them from the command line:



```bash

jupyter nbconvert --to notebook --execute "Notebooks/Reproducible Pipeline/UC2 Script1\_reproducibility\_test.ipynb" --ExecutePreprocessor.kernel\_name=uc2\_reproducibility --ExecutePreprocessor.timeout=600 --output "Script1\_Executed.ipynb"

```



```bash

jupyter nbconvert --to notebook --execute "Notebooks/Reproducible Pipeline/UC2 Script2\_reproducibility\_test.ipynb" --ExecutePreprocessor.kernel\_name=uc2\_reproducibility --ExecutePreprocessor.timeout=600 --output "Script2\_Executed.ipynb"

```



The baseline verification procedure requires access to the committed reference outputs through Git.



Execute computational tests in a separate working copy to preserve the committed reference datasets.



\---



&#x20;14. Public Source Retrieval and Cached Replay



&#x20;14.1 Probe Public Data Sources



```bash

python scripts/source\_probe.py --case UC2

```



This checks public source accessibility and identifies the latest available periods returned by the configured sources.



&#x20;14.2 Retrieve a Controlled Source Refresh



```bash

python scripts/refresh\_sources.py

```



The refresh script retrieves the configured analytical period and creates a timestamped source snapshot with integrity metadata.



The validated refresh is configured through October 2026. Automatic discovery and ingestion of all future releases have not been validated.



&#x20;14.3 Reproduce the Validated Refresh



The existing cached snapshot can be processed without downloading the public sources again.



Use a separate clean working copy containing the committed baseline reference outputs.



```bash

python scripts/build\_refreshed\_mart.py --snapshot 2026-11-29\_121749\_UTC

```



```bash

python scripts/evaluate\_october\_forecasts.py --snapshot 2026-11-29\_121749\_UTC

```



The forecast evaluation requires the original committed forecast dataset to remain byte-identical to its reference checksum.



If the baseline notebooks have already been executed and generated numerically equivalent but byte-different outputs, restore the committed forecast reference before running the refresh evaluation.



Detailed cached replay and validation instructions are available in:



\[Refresh Validation Documentation](docs/REFRESH\_VALIDATION.md)



\---



&#x20;15. Computational Reproducibility



The project incorporates source integrity verification, pinned Python dependencies, deterministic processing and analytical output validation.



&#x20;Baseline Reproducibility



The baseline analytical pipeline was executed in an isolated Python environment.



| Validation indicator | Result |

|---|---:|

| Reference datasets verified | 6/6 |

| Exact SHA-256 matches | 2/6 |

| Numerically equivalent datasets | 4/6 |

| Absolute numerical tolerance | 1e-8 |

| Overall baseline validation | PASSED |



Minor floating-point differences were observed in forecasting outputs across the tested environments. These differences remained within the specified numerical tolerance.



&#x20;Refreshed Pipeline Reproducibility



The refreshed pipeline was regenerated from cached source snapshots in the original project and subsequently in a clean Git worktree.



| Validation indicator | Result |

|---|---:|

| Baseline source files verified | 2/2 |

| Refreshed source files verified | 2/2 |

| Analytical CSV outputs verified | 11/11 |

| Forecast CSV outputs verified | 3/3 |

| Total reproducible outputs | 16/16 |

| Exact SHA-256 matches | 16/16 |

| Missing output files | 0 |

| Unexpected output files | 0 |

| Overall cached replay validation | PASSED |



The clean-worktree validation was performed on commit `742c6f8` using the existing validated Python environment.



An independent fresh GitHub clone of the refreshed pipeline and cross-environment byte-identical refresh reproduction have not been established.



&#x20;Supporting Documentation



\- \[Computational Reproducibility](docs/REPRODUCIBILITY.md)

\- \[Refresh Validation](docs/REFRESH\_VALIDATION.md)

\- \[Consolidated Refresh Validation Manifest](Data/Refresh/2026-11-29\_121749\_UTC/final\_validation\_manifest.json)



\---



&#x20;16. Business Value



The analytical framework supports:



\- Energy procurement planning.

\- Supplier concentration monitoring.

\- Import dependency assessment.

\- Supply chain risk identification.

\- Short-term import planning.

\- Monitoring of historical source revisions.

\- Transparent comparison of forecasting strategies.

\- Management-level communication through interactive dashboards.



The project demonstrates how publicly available datasets can be transformed into a reproducible business intelligence solution.



\---



&#x20;17. Limitations



\- Supplier concentration metrics represent the selected trading partners rather than the complete global supplier universe.

\- Missing observations and provisional source values can affect analytical coverage.

\- Historical public data may be revised after initial publication.

\- The original Eurostat snapshot release date has not been independently established.

\- The original World Bank workbook contains additional worksheets, limiting verification of its original publisher-file provenance.

\- Historical European gas prices were reconciled against the refreshed workbook within the specified numerical tolerance.

\- Price and import relationships are descriptive rather than causal.

\- Forecast accuracy may vary across countries, periods and market conditions.

\- The October forecast evaluation contains only four available actual observations.

\- The validated refresh uses a configured analytical period and workbook URL.

\- The refreshed analytical outputs have not been incorporated into the preserved baseline Power BI dashboard.

\- The refreshed pipeline was validated in a clean Git worktree using the existing Python environment, rather than across independent computing environments.



\---



&#x20;18. Academic Context



\*\*Institution:\*\* International School of Management (ISM), Munich



\*\*Programme:\*\* MSc Business Intelligence \& Data Science



\*\*Module:\*\* Field Project



\*\*Use Case:\*\* UC2 – Public Data



\*\*Project:\*\* Global Trade Energy Intelligence



The repository documents the analytical development, source provenance, forecasting methodology, computational validation and business intelligence outputs of the academic field project.



\---



&#x20;19. References



1\. Eurostat. Natural gas imports – monthly data (`nrg\_ti\_gasm`).

&#x20;  https://ec.europa.eu/eurostat/web/products-datasets/-/nrg\_ti\_gasm



2\. World Bank. Commodity Markets – Commodity Price Data (The Pink Sheet).

&#x20;  https://www.worldbank.org/en/research/commodity-markets



3\. Scikit-learn. Ridge Regression.

&#x20;  https://scikit-learn.org/stable/modules/generated/sklearn.linear\_model.Ridge.html



4\. Microsoft. Power BI Documentation.

&#x20;  https://learn.microsoft.com/en-us/power-bi/



5\. Python Documentation.

&#x20;  https://docs.python.org/3/



\---



&#x20;Data Attribution



The project uses publicly available data published by Eurostat and the World Bank.



The underlying source datasets remain subject to their respective publishers' attribution requirements, licensing conditions and applicable usage restrictions.



This repository is intended for academic analysis and educational purposes.



