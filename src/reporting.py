
def generate_cleaning_report(
    original_df,
    cleaned_df,
    outlier_results
):

    report = {
        "Original Records": int(len(original_df)),
        "Cleaned Records": int(len(cleaned_df)),
        "Records Removed": int(
            len(original_df) - len(cleaned_df)
        ),
        "Missing Values Remaining": int(
            cleaned_df.isnull().sum().sum()
        ),
        "Duplicate Records Remaining": int(
            cleaned_df.duplicated().sum()
        ),
        "Total Outliers Detected": int(
            sum(
                result["count"]
                for result in outlier_results.values()
            )
        )
    }

    return report

