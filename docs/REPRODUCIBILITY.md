Computational Reproducibility Report



1\. Project Information



Project: Global Trade Energy Intelligence

Use Case: UC2 – Natural Gas Import Dependency and Forecasting

Validation Date: 29 November 2026

Validation Platform: Microsoft Windows

Validated Implementation Commit: c16ae94

Reference Dataset Commit: 61d1275

Validation Status: PASSED



2\. Objective



The objective of this validation is to demonstrate that the analytical and forecasting pipeline can independently regenerate its target datasets from cached source data in an isolated Python environment.



The validation evaluates data integrity, dependency compatibility, notebook portability, computational reproducibility and consistency of analytical results.



3\. Execution Environment



The reproducibility test was conducted using a newly created Conda environment named `uc2\_reproducibility`.



| Component | Version |

|---|---|

| Python | 3.12.8 |

| pandas | 2.2.2 |

| NumPy | 1.26.4 |

| scikit-learn | 1.5.1 |

| SciPy | 1.13.1 |

| openpyxl | 3.1.5 |

| nbconvert | 7.16.4 |

| nbformat | 5.10.4 |

| ipykernel | 6.28.0 |



The primary Python dependencies are recorded in the repository's `requirements.txt` file.



Dependency compatibility was checked using `python -m pip check`, which reported no broken requirements.



4\. Reproducibility Methodology



The validation was conducted through the following stages:



1\. Created a separate clone of the GitHub repository.

2\. Verified the integrity of 21 tracked data files using SHA-256 checksums.

3\. Checked the reproducible notebooks for hardcoded Windows drive paths.

4\. Created an isolated Python environment.

5\. Installed the specified Python dependencies.

6\. Verified dependency compatibility.

7\. Verified the six committed reference datasets against their recorded SHA-256 checksums and file sizes.

8\. Backed up and removed all six target output datasets.

9\. Executed Script 1 and Script 2 sequentially using Jupyter nbconvert.

10\. Verified the independently regenerated datasets.

11\. Confirmed that only the designated verification cell was modified during the validation improvement.

12\. Committed and published the validated implementation to GitHub.



5\. Dual Verification Framework



Two complementary verification methods are employed.



&#x20;5.1 Strict Data Integrity Verification



SHA-256 checksums and recorded file sizes are used to verify the integrity of committed reference datasets.



The original reference manifest is preserved without modification.



All six committed reference datasets successfully passed strict integrity verification.



&#x20;5.2 Computational Reproducibility Verification



Regenerated datasets are first compared against their recorded SHA-256 checksums.



When an exact checksum match is unavailable, the regenerated dataset is compared against the verified committed reference dataset using pandas DataFrame equality testing.



The comparison evaluates:



\- Dataset dimensions

\- Column names and ordering

\- Data types

\- Non-numerical values

\- Missing-value consistency

\- Numerical equivalence



The numerical comparison uses:



\- Absolute tolerance: 1e-8

\- Relative tolerance: 0



Any difference exceeding the permitted tolerance causes the validation to fail.



6\. Numerical Tolerance Justification



During isolated-environment testing, extremely small numerical differences were observed in forecasting-related datasets.



These differences are consistent with floating-point computation variability. Differences in underlying numerical libraries are a possible explanation, although the precise cause was not independently established.



The largest observed numerical difference was approximately 3.0013e-11, which is approximately 333 times smaller than the adopted absolute tolerance of 1e-8.



The observed differences did not alter the reported model rankings or model performance metrics at six-decimal precision.



The tolerance was introduced as a documented project-level verification criterion without modifying the forecasting methodology, original reference datasets or Power BI dashboard.



7\. Validation Results



| Dataset | Maximum Observed Difference | Verification Result |

|---|---:|---|

| uc2\_analysis\_validated.csv | 0 | Exact SHA-256 match |

| uc2\_early\_warning\_validated.csv | 0 | Exact SHA-256 match |

| uc2\_forecast\_model\_comparison.csv | 4.3769e-12 | Numerical equivalence |

| uc2\_forecast\_country\_metrics.csv | 8.9813e-12 | Numerical equivalence |

| uc2\_forecast\_test\_predictions.csv | 3.0013e-11 | Numerical equivalence |

| uc2\_october\_2026\_forecasts.csv | 7.2760e-12 | Numerical equivalence |



The maximum differences were measured during the preliminary isolated-environment comparison. The subsequent clean regeneration test confirmed that all six datasets satisfied the revised verification criteria.



Final Validation Summary



| Validation Criterion | Result |

|---|---|

| Tracked data file integrity | 21/21 Passed |

| Committed reference integrity | 6/6 Passed |

| Notebook execution | 2/2 Passed |

| Independent target dataset regeneration | 6/6 Passed |

| Exact SHA-256 matches | 2/6 |

| Additional numerical equivalence matches | 4/6 |

| Overall computational reproducibility | PASSED |



8\. Reproduction Instructions



&#x20;Step 1: Clone the Repository



Clone the project repository using GitHub Desktop or Git.



Repository:



https://github.com/Chakri0318-R/Global-Trade-Energy-Intelligence



Access authorization is required because the repository is private.



Open a terminal in the cloned repository's root directory.



&#x20;Step 2: Create the Python Environment



```bash

conda create --name uc2\_reproducibility python=3.12.8 -y

conda activate uc2\_reproducibility

```



&#x20;Step 3: Install Dependencies



```bash

python -m pip install -r requirements.txt

python -m pip check

```



&#x20;Step 4: Register the Jupyter Kernel



```bash

python -m ipykernel install --user --name uc2\_reproducibility --display-name "Python (UC2 Reproducibility)"

```



&#x20;Step 5: Prepare a Clean Regeneration Test



In the cloned repository, back up the six target CSV datasets listed in Section 7 and remove them from the following directory:



`Data/Processed/Reproducible Pipeline/`



Retain the cached raw source files and the original reproducibility manifest.



Do not remove the committed reference datasets from Git history.



&#x20;Step 6: Execute Script 1



```bash

jupyter nbconvert --to notebook --execute "Notebooks/Reproducible Pipeline/UC2 Script1\_reproducibility\_test.ipynb" --ExecutePreprocessor.kernel\_name=uc2\_reproducibility --ExecutePreprocessor.timeout=600 --output "Script1\_Validation.ipynb"

```



&#x20;Step 7: Execute Script 2



```bash

jupyter nbconvert --to notebook --execute "Notebooks/Reproducible Pipeline/UC2 Script2\_reproducibility\_test.ipynb" --ExecutePreprocessor.kernel\_name=uc2\_reproducibility --ExecutePreprocessor.timeout=600 --output "Script2\_Validation.ipynb"

```



&#x20;Step 8: Inspect the Verification Results



Open the executed Script 2 notebook and inspect the final reproducibility verification cell.



The observed validation output was:



```text

FINAL REPRODUCIBILITY VERIFICATION: PASSED

Verified datasets: 6

Exact SHA-256 matches: 2

Numerically equivalent matches: 4

Absolute numerical tolerance: 1e-08

```



The number of exact checksum matches may vary across computational environments. However, all six datasets must satisfy either exact matching or the documented numerical equivalence criterion.



&#x20;9. Validation Limitations



\- The completed test establishes reproducibility using cached source datasets.

\- Live API ingestion and automated source refresh are outside the scope of this completed validation.

\- Universal byte-for-byte reproducibility across different operating systems and numerical environments is not established.

\- The requirements file pins primary dependencies but is not a complete environment lockfile.

\- Git-based reference verification requires an accessible Git repository containing the committed reference datasets.

\- The verification results apply to the six designated CSV datasets and do not establish independent regeneration of every repository artifact.

\- Power BI refresh portability was not evaluated as part of this test.



10\. Conclusion



The Global Trade Energy Intelligence analytical and forecasting pipeline successfully regenerated all six designated datasets in an isolated Python environment.



Two datasets achieved exact SHA-256 matches, while four forecasting-related datasets satisfied the documented numerical equivalence criterion.



The validation demonstrates computational reproducibility of the cached-data pipeline while maintaining strict integrity checks for committed reference datasets.



Final Status: PASSED – Cached-Data Computational Reproducibility Verified.



