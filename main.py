
import os
import json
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

os.makedirs(PROCESSED_DIR, exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)


def main():

    print("PETROLEUM DATA CLEANING SYSTEM")
    print("=" * 45)

    # 1. Load raw data
    raw_df = load_production_data(RAW_FILE)
    print("Raw dataset loaded:", len(raw_df), "records")

    # 2. Clean data
    cleaned_df = clean_data(raw_df)
    print("Data cleaning completed:", len(cleaned_df), "records")

    # 3. Validate data
    validation = validate_data(cleaned_df)

    print("\nVALIDATION RESULTS")
    for issue, count in validation.items():
        print(f"{issue}: {count}")

    # 4. Detect outliers
    columns = [
        "Oil_rate",
        "Gas_rate",
        "Water_rate",
        "Pressure",
        "Water_cut"
    ]

    outliers = detect_outliers(cleaned_df, columns)

    # 5. Generate report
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
        "w"
    ) as file:
        json.dump(report, file, indent=4)

    # 8. Export outliers
    outlier_frames = []

    for column, result in outliers.items():
        values = result["values"]

        if values:
            outlier_frames.append(
                cleaned_df[
                    cleaned_df[column].isin(values)
                ]
            )

    if outlier_frames:
        import pandas as pd

        all_outliers = pd.concat(
            outlier_frames
        ).drop_duplicates()

        all_outliers.to_csv(
            os.path.join(
                REPORT_DIR,
                "detected_outliers.csv"
            ),
            index=False
        )

    print("\nCLEANING REPORT")
    for key, value in report.items():
        print(f"{key}: {value}")

    print("\nAPPLICATION COMPLETED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
