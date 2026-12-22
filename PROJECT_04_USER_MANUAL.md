
# PROJECT 04 — PETROLEUM DATA CLEANING SYSTEM
# COMPLETE TECHNICAL AND USER MANUAL

**Organization:** KADAB Energy Group  
**Project Number:** 04  
**Document Version:** 1.0.0  
**Software Version:** 1.0.0  
**Classification:** Educational Petroleum Data Engineering Project  
**Data Type:** Synthetic / Simulated Data

---

# TABLE OF CONTENTS

1. Introduction
2. Project Purpose and Objectives
3. System Requirements
4. Installation and Setup
5. Project Folder Structure
6. Dataset Description and CSV Format
7. Loading Petroleum Production Data
8. Original Data Validation
9. Data Cleaning Procedures
10. Missing-Value Handling
11. Duplicate Detection and Removal
12. Negative Production Validation
13. Water-Cut Validation
14. IQR Outlier Detection
15. CSV and JSON Export
16. Chart Generation and Interpretation
17. Running the Application
18. Running Automated Tests
19. Troubleshooting
20. Limitations and Safety Disclaimer

---

## 1. INTRODUCTION

The Petroleum Data Cleaning System is a Python-based application developed to improve the quality and reliability of petroleum production datasets.

Petroleum production data may contain missing values, duplicate records, invalid measurements, inconsistent formats, and statistical outliers.

These problems can affect subsequent analysis if they are not identified and handled appropriately.

This project provides an automated workflow for inspecting, validating, cleaning, and preparing petroleum production data.

## 2. PROJECT PURPOSE AND OBJECTIVES

The main purpose is to prepare petroleum production datasets for further engineering analysis.

Objectives:

- Load petroleum production CSV files.
- Inspect the original dataset.
- Identify missing and invalid measurements.
- Detect duplicate well-date records.
- Identify negative production values.
- Validate water-cut percentages.
- Detect statistical outliers.
- Export cleaned datasets.
- Generate reports and visualizations.

## 3. SYSTEM REQUIREMENTS

Minimum software requirements:

| Component | Requirement |
|---|---|
| Operating system | Windows, Linux, macOS, or Google Colab |
| Python | 3.8 or later |
| Pandas | Installed through requirements.txt |
| NumPy | Installed through requirements.txt |
| Matplotlib | Installed through requirements.txt |
| Pytest | Installed through requirements.txt |

An internet connection is required when installing packages from online repositories.

## 4. INSTALLATION AND SETUP

## 4.1 Obtain the project

Clone the public GitHub repository using:

```bash
git clone https://github.com/Ibrahim26169658/petroleum-data-cleaning-system.git
```

Alternatively, download the repository ZIP file from GitHub and extract it.

## 4.2 Enter the project directory

After cloning, run:

```bash
cd petroleum-data-cleaning-system
```

## 4.3 Install Python dependencies

Ensure Python and pip are installed. From the project directory, run:

```bash
pip install -r requirements.txt
```

This installs pandas, numpy, matplotlib, and pytest.

In Google Colab, use:

```python
!pip install -r requirements.txt
```

## 5. PROJECT FOLDER STRUCTURE

The project separates application code, datasets, reports, tests, and documentation.

- `main.py`: Main application entry point.
- `src/`: Source-code modules.
- `data/raw/`: Original production dataset.
- `data/processed/`: Cleaned production dataset.
- `reports/`: Cleaning reports and detected outliers.
- `reports/charts/`: Generated charts.
- `tests/`: Automated tests.
- `README.md`: Project overview and setup information.
- `PROJECT_04_USER_MANUAL.md`: Detailed user manual.
- `requirements.txt`: Python dependencies.

## 6. DATASET AND CSV FORMAT

The application uses a CSV dataset containing petroleum production records.

| Column | Description |
|---|---|
| Well | Well identification |
| Date | Production record date |
| Oil_rate | Oil production rate |
| Gas_rate | Gas production rate |
| Water_rate | Water production rate |
| Pressure | Recorded pressure |
| Water_cut | Water cut percentage |

Example:

```csv
Well,Date,Oil_rate,Gas_rate,Water_rate,Pressure,Water_cut
TAURA-01,2026-01-01,110,550,25,2100,18.5
TAURA-01,2026-01-02,115,570,27,2110,19.0
```

These are illustrative records, not verified field measurements. Column names and formats must match the application requirements.

## 7. LOADING PETROLEUM DATA

The application loads the original dataset from:

`data/raw/production_data.csv`

The data loader imports the CSV records for processing using pandas.

To use another dataset, place the CSV file in the raw data directory and ensure that its column names and data formats match the application. Update the configured input path if necessary.

## 8. ORIGINAL DATA VALIDATION

The validation module examines the original dataset before cleaning.

It checks:

1. Missing well names.
2. Missing or invalid dates.
3. Duplicate well-date records.
4. Missing or nonnumeric values in production parameters.
5. Negative oil production rates.
6. Negative gas production rates.
7. Negative water production rates.
8. Water-cut values below 0 or above 100.

The validation module converts dates and numeric fields for checking purposes. Invalid dates and nonnumeric values are counted as invalid.

Important: Validation reports duplicate well-date records but does not remove them. The cleaning module separately removes exact duplicate rows.

The current validation code does not explicitly reject negative pressure values or blank text strings in well names.

## 9. DATA CLEANING PROCEDURES

The cleaning module prepares petroleum production records for analysis.

The clean_data() function performs the following operations:

1. Creates a copy of the original DataFrame.
2. Removes exact duplicate rows using drop_duplicates().
3. Converts the Date column to datetime values. Invalid dates become NaT.
4. Converts Oil_rate, Gas_rate, Water_rate, Pressure and Water_cut to numeric values. Invalid numeric entries become NaN.
5. Converts negative Oil_rate, Gas_rate and Water_rate values to NaN.
6. Converts Water_cut values below 0 or above 100 to NaN.

The function returns the cleaned DataFrame.

The original raw dataset is not overwritten by this function.

The main application exports the cleaned dataset to data/processed/cleaned_production_data.csv.

The cleaning process does not automatically establish whether a production value is physically correct.

## 10. MISSING-VALUE HANDLING

Missing values are represented by NaN for numeric fields and NaT for invalid or missing dates.

The cleaning process can create missing values when:

- A numeric field contains text or another invalid numeric value.
- Oil_rate, Gas_rate or Water_rate contains a negative value.
- Water_cut is below 0 or above 100.
- A date cannot be converted to a valid datetime value.

The application does not automatically replace these missing values with zero, averages or estimated measurements.

The cleaning report counts all missing values remaining in the cleaned DataFrame.

The missing_values.png chart visualizes missing values remaining after cleaning.

Users should investigate missing values and consult the original records before using the dataset for further engineering analysis.

## 11. DUPLICATE DETECTION AND REMOVAL

The cleaning module removes exact duplicate rows using pandas drop_duplicates().

An exact duplicate is a row in which all column values match another row.

The validation module separately identifies records that share the same well name and production date.

These are two different checks:

- Duplicate well-date records are reported during original data validation.
- Exact duplicate rows are removed during cleaning.

The cleaning report records:

- Original record count.
- Cleaned record count.
- Records removed.
- Exact duplicate rows remaining after cleaning. This is different from repeated well-date records reported during validation.

A repeated well-date does not automatically mean that two entire rows are identical. Users should investigate repeated well-date records before interpreting the dataset.

## 12. NEGATIVE PRODUCTION VALIDATION

The system checks for negative values in:

- Oil_rate
- Gas_rate
- Water_rate

Negative production values may indicate invalid input or special recording circumstances.

They should be investigated before engineering interpretation.

## 13. WATER-CUT VALIDATION

Water cut represents the percentage of produced liquid that is water.

The system checks that water-cut values fall within the range of 0–100%.

Values outside this range are flagged as invalid.

## 14. IQR OUTLIER DETECTION

The system uses the Interquartile Range (IQR) method to identify statistical outliers.

The calculation is:

IQR = Q3 - Q1

Lower boundary = Q1 - 1.5 × IQR

Upper boundary = Q3 + 1.5 × IQR

Values below the lower boundary or above the upper boundary are flagged.

### 14.1 Outlier interpretation

An outlier is not automatically an error.

A high production value may represent a genuine production event.

The system exports detected outlier records separately for investigation instead of automatically deleting them.

## 15. CSV AND JSON EXPORT

The application generates the following outputs.

### 15.1 Cleaned production CSV

Location:

`data/processed/cleaned_production_data.csv`

Contains the processed production dataset.

### 15.2 Cleaning report

Location:

`reports/cleaning_report.json`

Contains a summary of the cleaning process, including:

- Original Records
- Cleaned Records
- Records Removed
- Missing Values Remaining
- Duplicate Records Remaining
- Total Outliers Detected

### 15.3 Detected outliers

Location:

`reports/detected_outliers.csv`

Contains records identified as statistical outliers.

These records should be reviewed before deciding whether they represent errors or genuine production events.

## 16. CHART GENERATION AND INTERPRETATION

The application generates charts to help users understand data-quality results.

Expected chart files include:

- `oil_production_outliers.png`: Visualizes oil production and detected outliers.
- `outlier_counts.png`: Shows the number of detected outliers by variable.
- `missing_values.png`: Visualizes missing values remaining in the cleaned production dataset.

Charts are stored in `reports/charts/`.

Users should inspect the charts alongside the cleaning report and original dataset. A chart alone does not establish that a production measurement is correct.

## 17. RUNNING THE APPLICATION

Open a terminal in the project directory.

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the main application:

```bash
python main.py
```

The application processes the configured input dataset and generates the outputs defined by the project code.

## 18. RUNNING AUTOMATED TESTS

Automated tests check whether important application functions behave as expected.

Install the dependencies first, then run:

```bash
pytest -v
```

Review the test summary for passed, failed, or skipped tests. A passing test suite does not prove that the application is suitable for operational field decisions.

## 19. TROUBLESHOOTING

Common problems and possible solutions:

**FileNotFoundError**

Check that the input CSV exists at the configured path.

**ModuleNotFoundError**

Install the dependencies using `pip install -r requirements.txt`.

**Missing CSV columns**

Check that the dataset contains the expected column names.

**Invalid numeric values**

Inspect the original CSV for text, missing values, or invalid numeric entries.

**No charts generated**

Check that the application completed its processing and that the reports directory is writable.

**Tests fail**

Read the failure messages, identify the affected test, and inspect the corresponding source code before changing anything.

## 20. LIMITATIONS AND SAFETY DISCLAIMER

This project is an educational petroleum production data-cleaning and preprocessing system.

It is designed to demonstrate data validation, cleaning, duplicate checks, outlier detection, reporting, and visualization.

Important limitations:

- It does not certify petroleum production data.
- Statistical outliers are not automatically measurement errors.
- Cleaning results depend on the input dataset and implemented rules.
- Synthetic data must not be presented as actual field measurements.
- Results require review by qualified petroleum engineering and data professionals before any practical use.

**Safety disclaimer:** This software is not a certified engineering system and must not be used as the sole basis for drilling, production, reservoir, well-control, safety, or financial decisions.

Users are responsible for independently checking source data and obtaining appropriate professional review.

---

**KADAB ENERGY GROUP**

ENERGY FIRST. INNOVATION BEYOND.

Project 04 — Petroleum Data Cleaning and Preprocessing System

