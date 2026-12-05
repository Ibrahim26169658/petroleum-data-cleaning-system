
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd
import numpy as np

from src.data_cleaning import clean_data, detect_outliers


def sample_data():
    return pd.DataFrame({
        "Well": ["TAURA-01", "TAURA-01", "KANO-01"],
        "Date": ["2026-01-01", "2026-01-01", "2026-01-02"],
        "Oil_rate": [100, 100, -50],
        "Gas_rate": [500, 500, 600],
        "Water_rate": [20, 20, 30],
        "Pressure": [2000, 2000, 2100],
        "Water_cut": [20, 20, 30]
    })


def test_duplicate_removal():
    cleaned = clean_data(sample_data())
    assert len(cleaned) == 2


def test_negative_production():
    cleaned = clean_data(sample_data())
    assert cleaned["Oil_rate"].isna().sum() == 1


def test_missing_value_preservation():
    df = sample_data()
    df.loc[2, "Gas_rate"] = np.nan
    cleaned = clean_data(df)
    assert cleaned["Gas_rate"].isna().sum() == 1


def test_invalid_water_cut():
    df = sample_data()
    df.loc[2, "Water_cut"] = 150
    cleaned = clean_data(df)
    assert pd.isna(cleaned.loc[2, "Water_cut"])


def test_outlier_detection():
    df = pd.DataFrame({
        "Oil_rate": [100, 105, 110, 115, 120, 10000]
    })
    result = detect_outliers(df, ["Oil_rate"])
    assert result["Oil_rate"]["count"] == 1

