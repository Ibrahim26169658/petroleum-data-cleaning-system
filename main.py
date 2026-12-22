import os
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from src.data_loader import load_production_data
from src.data_cleaning import clean_data, detect_outliers
from src.validation import validate_data
from src.reporting import generate_cleaning_report


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

RAW_FILE = os.path.join(
    BASE_DIR, "data/raw/production_data.csv"
)

PROCESSED_DIR = os.path.join(
    BASE_DIR, "data/processed"
)

REPORT_DIR = os.path.join(
    BASE_DIR, "reports"
)

CHART_DIR = os.path.join(
    REPORT_DIR, "charts"
)

os.makedirs(PROCESSED_DIR, exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)
os.makedirs(CHART_DIR, exist_ok=True)


def generate_charts(cleaned_df, outliers):

    # Chart 1: Oil production and detected outliers
    plt.figure(figsize=(12, 5))

    positions = np.arange(len(cleaned_df))

    plt.plot(
        positions,
        cleaned_df["Oil_rate"],
        marker="o",
        markersize=3,
        label="Oil production"
    )

    outlier_indices = outliers["Oil_rate"]["indices"]

    index_positions = {
        index: position
        for position, index in enumerate(cleaned_df.index)
    }

    valid_positions = [
        index_positions[index]
        for index in outlier_indices
        if index in index_positions
    ]

    if valid_positions:
        plt.scatter(
            valid_positions,
            cleaned_df.loc[
                [cleaned_df.index[position] for position in valid_positions],
                "Oil_rate"
            ],
            marker="x",
            s=100,
            label="Detected outlier"
        )

    plt.title("Oil Production and Detected Outliers")
    plt.xlabel("Record position")
    plt.ylabel("Oil rate")
    plt.legend()
    plt.tight_layout()

    plt.savefig(
        os.path.join(CHART_DIR, "oil_production_outliers.png"),
        dpi=150
    )
    plt.close()

    # Chart 2: Outlier counts by column
    plt.figure(figsize=(10, 5))

    columns = list(outliers.keys())
    counts = [
        outliers[column]["count"]
        for column in columns
    ]

    plt.bar(columns, counts)
    plt.title("Outlier Counts by Production Parameter")
    plt.xlabel("Parameter")
    plt.ylabel("Number of outliers")
    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig(
        os.path.join(CHART_DIR, "outlier_counts.png"),
        dpi=150
    )
    plt.close()

    # Chart 3: Missing values after cleaning
    plt.figure(figsize=(10, 5))

    missing_counts = cleaned_df.isna().sum()

    plt.bar(
        missing_counts.index,
        missing_counts.values
    )

    plt.title("Missing Values After Data Cleaning")
    plt.xlabel("Production parameter")
    plt.ylabel("Missing values")
    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig(
        os.path.join(CHART_DIR, "missing_values.png"),
        dpi=150
    )
    plt.close()


def main():

    print("PETROLEUM DATA CLEANING SYSTEM")
    print("=" * 45)

    # 1. Load raw data
    raw_df = load_production_data(RAW_FILE)
    print("Raw dataset loaded:", len(raw_df), "records")

    # 2. Validate original data before cleaning
    validation = validate_data(raw_df)

    print("\\nORIGINAL DATA VALIDATION")
    for issue, count in validation.items():
        print(f"{issue}: {count}")

    # 3. Clean data
    cleaned_df = clean_data(raw_df)
    print("\\nData cleaning completed:", len(cleaned_df), "records")

    # 4. Detect outliers
    columns = [
        "Oil_rate",
        "Gas_rate",
        "Water_rate",
        "Pressure",
        "Water_cut"
    ]

    outliers = detect_outliers(cleaned_df, columns)

    # 5. Generate cleaning report
    report = generate_cleaning_report(
        raw_df,
        cleaned_df,
        outliers
    )

    # 6. Export cleaned data
    cleaned_df.to_csv(
        os.path.join(
            PROCESSED_DIR,
            "cleaned_production_data.csv"
        ),
        index=False
    )

    # 7. Export cleaning report
    with open(
        os.path.join(REPORT_DIR, "cleaning_report.json"),
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(report, file, indent=4)

    # 8. Export exact outlier rows
    outlier_indices = sorted({
        index
        for result in outliers.values()
        for index in result["indices"]
    })

    all_outliers = cleaned_df.loc[outlier_indices]

    all_outliers.to_csv(
        os.path.join(REPORT_DIR, "detected_outliers.csv"),
        index=False
    )

    # 9. Generate charts
    generate_charts(cleaned_df, outliers)

    print("\\nCLEANING REPORT")
    for key, value in report.items():
        print(f"{key}: {value}")

    print("\\nOUTLIER SUMMARY")
    for column, result in outliers.items():
        print(f"{column}: {result['count']}")

    print("\\nCHARTS GENERATED")
    print("1. oil_production_outliers.png")
    print("2. outlier_counts.png")
    print("3. missing_values.png")

    print("\\nAPPLICATION COMPLETED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
