
# Petroleum Production Data Cleaning and Preprocessing System

**Organization:** KADAB Energy Group  
**Project:** Petroleum Data Cleaning System  
**Project Number:** 04  
**Version:** 1.0.0  
**Classification:** Educational Petroleum Data Engineering Project  
**Data Type:** Synthetic / Simulated Petroleum Production Data

---

## 1. Project Overview

Petroleum production datasets may contain missing values, duplicate records, invalid measurements, and statistical outliers.

This project provides a Python-based workflow for loading, inspecting, validating, cleaning, analyzing, and exporting petroleum production data.

The system is designed to improve data quality and prepare datasets for further petroleum engineering analysis.

## 2. Key Features

- Import petroleum production data from CSV files.
- Detect missing and invalid values.
- Identify and remove duplicate well-date records.
- Detect negative production measurements.
- Validate water-cut values.
- Detect statistical outliers using the Interquartile Range (IQR) method.
- Export cleaned production data.
- Generate JSON cleaning reports.
- Export detected outlier records.
- Generate data-quality charts.
- Run automated tests using pytest.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Pytest | Automated testing |

## 4. Dataset Description

The project uses synthetic petroleum production data representing five simulated wells:

- TAURA-01
- TAURA-02
- KANO-01
- KANO-02
- BUK-01

The original generated dataset contains 150 records before additional data-quality issues are introduced.

The raw dataset used in the current verification contains 152 records because two duplicate records were included.

### Dataset columns

| Column | Description |
|---|---|
| Well | Well identifier |
| Date | Production date |
| Oil_rate | Oil production rate |
| Gas_rate | Gas production rate |
| Water_rate | Water production rate |
| Pressure | Production pressure |
| Water_cut | Water cut percentage |

The dataset is simulated and does not represent actual field measurements.

## 5. Project Workflow

The system follows this general workflow:

1. Load the raw production CSV file.
2. Inspect the original dataset.
3. Validate original data quality.
4. Identify duplicate records.
5. Clean invalid production measurements.
6. Validate water-cut values.
7. Detect statistical outliers.
8. Generate a cleaning report.
9. Export cleaned production data.
10. Export detected outliers.
11. Generate visualization charts.

## 6. Data Cleaning Procedures

The cleaning process includes:

- Removing duplicate records.
- Converting dates into valid date formats.
- Converting measurement columns into numeric values.
- Handling invalid and negative production measurements.
- Checking water-cut values against the valid percentage range.

Missing values are not automatically replaced with invented production measurements. Their remaining presence is reported.

## 7. Original Data Validation

The validation module examines the original dataset before cleaning.

It checks:

- Missing well names.
- Missing or invalid dates.
- Duplicate well-date records.
- Missing or invalid numeric measurements.
- Negative oil, gas, and water production.
- Water-cut values outside the 0–100% range.

This helps identify data-quality problems before cleaning changes the dataset.

## 8. Outlier Detection

The project uses the Interquartile Range method.

The calculation is:

- IQR = Q3 - Q1
- Lower boundary = Q1 - 1.5 × IQR
- Upper boundary = Q3 + 1.5 × IQR

Values outside these boundaries are flagged as statistical outliers.

**Important:** Statistical outliers are not automatically deleted. They are exported separately for investigation.

## 9. Installation

### Requirements

- Python 3.8 or later.
- pip package installer.

### Install dependencies

Open a terminal in the project directory and run:

```bash
pip install -r requirements.txt

```

## 10. Running the Application

Open a terminal in the project directory.

Run the application using:

```bash
python main.py
```

The application loads the configured production dataset, validates the original records, cleans the data, detects statistical outliers, generates a cleaning report, exports results, and creates charts.

## 11. Running Automated Tests

Install the project dependencies and run:

```bash
pytest -v
```

Pytest displays the results of the automated tests, including passed and failed tests.

## 12. Project Folder Structure

```text
petroleum-data-cleaning-system-main/
├── README.md
├── PROJECT_04_USER_MANUAL.md
├── main.py
├── requirements.txt
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── validation.py
│   └── reporting.py
├── data/
│   ├── raw/
│   │   └── production_data.csv
│   └── processed/
│       └── cleaned_production_data.csv
├── reports/
│   ├── cleaning_report.json
│   ├── detected_outliers.csv
│   └── charts/
└── tests/
    └── test_data_cleaning.py
```

## 13. Generated Outputs

The application generates the following outputs:

| Output | Description |
|---|---|
| cleaned_production_data.csv | Cleaned production dataset |
| cleaning_report.json | Summary of cleaning results |
| detected_outliers.csv | Records identified as outliers |
| oil_production_outliers.png | Oil production and outlier chart |
| outlier_counts.png | Outlier counts by parameter |
| missing_values.png | Missing values remaining after cleaning |

CSV and JSON reports are stored in the reports directory or data/processed directory as appropriate. Charts are stored in reports/charts/.

## 14. Limitations

- Statistical outliers are not automatically measurement errors.
- Invalid values may become NaN or NaT during cleaning.
- The application does not automatically estimate missing measurements.
- The validation and cleaning rules are limited to the implemented checks.
- The application does not certify petroleum production data.
- Results depend on the quality and format of the input dataset.

## 15. Educational Disclaimer

This project is an educational petroleum data-cleaning and preprocessing system.

It is not a certified engineering application. Its outputs must not be used as the sole basis for drilling, production, reservoir, well-control, safety, or financial decisions.

All results should be independently reviewed by qualified professionals before practical engineering use.

## 16. Company Information

**KADAB ENERGY GROUP**

ENERGY FIRST. INNOVATION BEYOND.

Project 04 is part of the petroleum engineering software development work under KADAB Energy Group.

## 17. Detailed User Manual

For detailed installation instructions, dataset guidance, validation procedures, cleaning operations, outlier detection, report interpretation, troubleshooting, and limitations, see:

`PROJECT_04_USER_MANUAL.md`

---

**End of README**
