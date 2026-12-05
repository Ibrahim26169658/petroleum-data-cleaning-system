
import pandas as pd


def load_production_data(file_path):

    try:
        df = pd.read_csv(file_path)

        required_columns = [
            "Well",
            "Date",
            "Oil_rate",
            "Gas_rate",
            "Water_rate",
            "Pressure",
            "Water_cut"
        ]

        missing_columns = [
            column
            for column in required_columns
            if column not in df.columns
        ]

        if missing_columns:
            raise ValueError(
                f"Missing required columns: {missing_columns}"
            )

        return df

    except FileNotFoundError:
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

