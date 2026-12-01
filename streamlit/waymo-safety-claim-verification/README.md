# Waymo Safety Claim Verification

**Portfolio project:** Independent statistical review of the claim that driverless taxis have about 80% fewer crashes involving airbag deployment.

**Data period:** Through June 2026  
**Primary source:** [Waymo Safety Impact Data Hub](https://waymo.com/safety/impact/)

## Research question

Does the supplied Waymo Safety Impact dataset support the statement that Waymo rider-only vehicles have about 80% fewer crashes involving an airbag deployment than the human-driver benchmark?

## Key finding from official CSV3

The all-location, all-crashes row reports 80 Waymo airbag-deployment crashes and a Waymo rate of 0.2948 incidents per million miles (IPMM).

| Benchmark specification | Human benchmark IPMM | Expected crashes over Waymo exposure | Reduction | 95% CI |
|---|---:|---:|---:|---:|
| Dynamic | 1.6154 | 438.30 | 81.75% | 76.60%–86.02% |
| Non-dynamic | 1.4573 | 395.41 | 79.77% | 74.07%–84.50% |

The supplied CSV3 therefore supports a rounded statement of approximately 80% fewer airbag-deployment crashes under both benchmark specifications. This is a comparative, observational result, not proof of causation.

## Project structure

```text
waymo-safety-claim-verification/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   └── raw/
│       ├── waymo_csv3_collision_comparisons.csv
│       └── waymo_csv4_dynamic_benchmark_v2.csv
├── docs/
│   └── claim_verification_memo.pdf
├── outputs/
│   ├── analysis_summary.json
│   ├── benchmark_comparison.csv
│   └── figures/
│       ├── benchmark_sensitivity.png
│       └── observed_vs_expected.png
└── src/
    └── analyze.py
```

## Run locally on Windows

```bat
py -3.12 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python src\analyze.py
streamlit run app.py
```

Open the local Streamlit URL printed in the terminal.

## Deploy on Streamlit Community Cloud

1. Create a public GitHub repository and upload this project folder.
2. In Streamlit Community Cloud, select **Create app**.
3. Select the repository, branch, and `app.py` as the main file.
4. Deploy. The analysis outputs are committed so the app can render immediately.

For a clean reproducibility run, execute `python src/analyze.py` before deployment.

## Method

1. Filter CSV3 to `Outcome = Any Airbag Deployment`, `County Name = All Locations (mileage blended)`, and `Grouping Type = All Crashes`.
2. Extract the dynamic and non-dynamic benchmark rows.
3. Convert the stored negative percent differences into positive percent reductions.
4. Reverse the confidence interval endpoints when converting the negative difference to a positive reduction.
5. Compare observed Waymo crashes, IPMM, expected benchmark counts, reductions and 95% confidence intervals.
6. Perform a transparent first-pass CSV4 geographic aggregation as a diagnostic, and compare it with the official CSV3 dynamic benchmark.

## Data-quality note: CSV4 reconciliation

A simple S2-cell weighted calculation using `Benchmark Crash Count / HPMS Yearly Vehicle Miles Traveled * Waymo RO Miles`, summed over CSV4 `Outcome = airbag`, produces 1.5388 IPMM. This does **not** match the official CSV3 dynamic benchmark of 1.6154 IPMM. The project records this gap explicitly and does not present the simple aggregation as a successful reproduction of Waymo's dynamic benchmark. Further reconciliation requires reproducing the exact geographic aggregation and benchmark construction rules documented by Waymo and its referenced methodology.

The supplied CSV4 filename includes `v2`. Waymo's October 2, 2026 release notes state that the earlier CSV4 had errors affecting Atlanta benchmark data and the benchmark year, and that corrected CSV3/CSV4 files were republished.

## Limitations

- The comparison is observational and does not establish that automation caused the observed difference.
- Human and autonomous crash datasets are not perfectly equivalent.
- Results depend on outcome definitions, exposure measurement, benchmark construction and reporting practices.
- Confidence intervals quantify statistical uncertainty under the stated method; they do not remove systematic bias or data-source differences.
- The CSV4 first-pass calculation is diagnostic only until its difference from CSV3 is reconciled.

## Sources

- Waymo Safety Impact Data Hub: https://waymo.com/safety/impact/
- Waymo Safety Impact Data Hub Release Notes (October 2, 2026): https://storage.googleapis.com/waymo-uploads/files/documents/safety/safety-impact-data/Waymo_Safety_Impact_Data_Hub_Release_Notes_20261002.pdf

## Suggested portfolio description

Built a reproducible Python and Streamlit research application to independently evaluate a public autonomous-vehicle safety claim. Analyzed Waymo's collision benchmark data, compared dynamic and non-dynamic human baselines, reported 95% confidence intervals, visualized observed versus expected crash counts, and documented a CSV4-to-CSV3 reconciliation gap rather than overstating reproducibility.
