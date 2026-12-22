import pandas as pd


def validate_data(df):

    issues = {}

    issues["Missing well names"] = int(
        df["Well"].isna().sum()
    )

    dates = pd.to_datetime(
        df["Date"],
        errors="coerce"
    )

    issues["Missing or invalid dates"] = int(
        dates.isna().sum()
    )

    issues["Duplicate well-date records"] = int(
        pd.DataFrame({
            "Well": df["Well"],
            "Date": dates
        }).duplicated(subset=["Well", "Date"]).sum()
    )

    numeric_columns = [
        "Oil_rate",
        "Gas_rate",
        "Water_rate",
        "Pressure",
        "Water_cut"
    ]

    for column in numeric_columns:

        values = pd.to_numeric(
            df[column],
            errors="coerce"
        )

        issues[f"Missing or invalid {column}"] = int(
            values.isna().sum()
        )

    for column in [
        "Oil_rate",
        "Gas_rate",
        "Water_rate"
    ]:

        values = pd.to_numeric(
            df[column],
            errors="coerce"
        )

        issues[f"Negative {column}"] = int(
            (values < 0).sum()
        )

    water_cut = pd.to_numeric(
        df["Water_cut"],
        errors="coerce"
    )

    issues["Invalid water cut"] = int(
        (
            (water_cut < 0) |
            (water_cut > 100)
        ).sum()
    )

    return issues
