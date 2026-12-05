
# Petroleum Production Data Cleaning and Preprocessing System

A Python-based data engineering project designed to clean, validate, analyze, and prepare petroleum production datasets for reliable engineering analysis.

## 1. Project Overview

Petroleum production datasets may contain missing values, duplicate records, invalid measurements, and statistical outliers.

This project provides an automated workflow for identifying and handling these data-quality problems.

## 2. Key Features

- CSV data import
- Missing-value detection
- Duplicate-record removal
- Negative production validation
- Water-cut validation
- Statistical outlier detection using the IQR method
- Data cleaning and preprocessing
- Automated data validation
- JSON cleaning reports
- Cleaned CSV export
- Automated testing with Pytest

## 3. Technology Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Pytest

## 4. Dataset

The project uses a simulated petroleum production dataset containing five wells:

- TAURA-01
- TAURA-02
- KANO-01
- KANO-02
- BUK-01

The original dataset contains 150 generated records before deliberate data-quality issues are introduced.

Columns:

| Column | Description |
|---|---|
| Well | Well identification |
| Date | Production date |
| Oil_rate | Daily oil production |
| Gas_rate | Daily gas production |
| Water_rate | Daily water production |
| Pressure | Production pressure |
| Water_cut | Water percentage |

The example dataset is synthetic and does not represent actual field measurements.

## 5. Data Cleaning Workflow

1. Load raw production data.
2. Inspect data quality.
3. Remove exact duplicate records.
4. Convert dates and numeric fields.
5. Handle negative production measurements.
6. Validate water-cut percentages.
7. Detect statistical outliers using IQR.
8. Validate the cleaned dataset.
9. Generate cleaning reports.
10. Export cleaned data.

Missing values are preserved for further investigation rather than automatically imputed.

Statistical outliers are flagged for engineering review, not automatically deleted.

## 6. Project Results

| Indicator | Result |
|---|---:|
| Original records | 152 |
| Cleaned records | 150 |
| Duplicate records removed | 2 |
| Missing values remaining | 6 |
| Duplicate records remaining | 0 |
| Outliers detected | 1 |
| Automated tests passed | 5 |

## 7. Project Structure

```text
petroleum-data-cleaning-system/
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── validation.py
│   └── reporting.py
├── data/
│   ├── raw/
│   └── processed/
├── tests/
│   └── test_data_cleaning.py
├── reports/
├── main.py
├── requirements.txt
└── README.md
