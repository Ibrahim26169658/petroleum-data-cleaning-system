
def validate_data(df):

    issues = {}

    issues["Missing well names"] = int(
        df["Well"].isna().sum()
    )

    issues["Missing dates"] = int(
        df["Date"].isna().sum()
    )

    issues["Duplicate well-date records"] = int(
        df.duplicated(
            subset=["Well", "Date"]
        ).sum()
    )

    for column in [
        "Oil_rate",
        "Gas_rate",
        "Water_rate"
    ]:
        issues[f"Negative {column}"] = int(
            (df[column] < 0).sum()
        )

    issues["Invalid water cut"] = int(
        (
            (df["Water_cut"] < 0) |
            (df["Water_cut"] > 100)
        ).sum()
    )

    return issues

