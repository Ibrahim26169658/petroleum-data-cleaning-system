import pandas as pd
import numpy as np


def clean_data(df):
    cleaned = df.copy()

    cleaned = cleaned.drop_duplicates()

    cleaned["Date"] = pd.to_datetime(
        cleaned["Date"],
        errors="coerce"
    )

    numeric_columns = [
        "Oil_rate",
        "Gas_rate",
        "Water_rate",
        "Pressure",
        "Water_cut"
    ]

    for column in numeric_columns:
        cleaned[column] = pd.to_numeric(
            cleaned[column],
            errors="coerce"
        )

    for column in [
        "Oil_rate",
        "Gas_rate",
        "Water_rate"
    ]:
        cleaned.loc[
            cleaned[column] < 0,
            column
        ] = np.nan

    cleaned.loc[
        (cleaned["Water_cut"] < 0) |
        (cleaned["Water_cut"] > 100),
        "Water_cut"
    ] = np.nan

    return cleaned


def detect_outliers(df, columns):
    results = {}

    for column in columns:
        data = df[column].dropna()

        if data.empty:
            results[column] = {
                "count": 0,
                "lower_bound": None,
                "upper_bound": None,
                "values": [],
                "indices": []
            }
            continue

        q1 = data.quantile(0.25)
        q3 = data.quantile(0.75)

        iqr = q3 - q1

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        outlier_mask = (
            (data < lower) |
            (data > upper)
        )

        outliers = data[outlier_mask]

        results[column] = {
            "count": int(len(outliers)),
            "lower_bound": float(lower),
            "upper_bound": float(upper),
            "values": outliers.tolist(),
            "indices": outliers.index.tolist()
        }

    return results
