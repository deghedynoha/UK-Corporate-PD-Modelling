# UK Corporate Probability of Default Modelling

## Project Overview

This project develops a data-driven framework for predicting corporate insolvency risk using UK company financial data.

The objective is to demonstrate practical credit-risk modelling, data engineering, model validation and reproducible analytical workflows relevant to banking.

## Data Sources

- **Moody's FAME:** UK company financial statements covering 2016–2025.
- **Companies House:** Official company information and insolvency records.

The financial dataset contains **102,396 unique companies** before final modelling eligibility and outcome-label checks.

## Technologies

- Python and PySpark
- SQL
- Microsoft Azure and Azure Databricks
- Git and GitHub

## Modelling Approach

The planned models are:

1. Logistic Regression — baseline
2. Random Forest
3. XGBoost

Evaluation will consider discrimination, probability calibration, class imbalance and out-of-time performance.

The primary outcome under development uses creditors' voluntary liquidation (CVL) as a corporate insolvency proxy. This is not identical to the regulatory definition of default used by banks.

## Current Progress

- Financial data ingestion and quality assessment
- Financial ratio engineering and reporting-period checks
- Automated Companies House insolvency-data collection
- GitHub integration for code version control

**Project status:** In development. Final default labels, trained models and validated predictive results are not yet available.

## Repository Contents

- `notebooks/07_financial_feature_engineering.ipynb` — financial variable construction and data-quality analysis

Additional notebooks, documentation and modelling components will be added as the project progresses.