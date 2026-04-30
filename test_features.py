"""
tests/test_features.py
Unit tests for the feature engineering and preprocessing pipeline.
"""

import numpy as np
import pandas as pd
import pytest

from src.features.engineering import engineer_features, get_feature_columns


@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "control_id":           ["CTL-0001", "CTL-0002"],
        "risk_rating_hist":     [0.80, 0.20],
        "days_since_last_test": [200, 10],
        "deficiency_count_12m": [5, 0],
        "erp_system":           ["SAP", "NetSuite"],
        "itgc_flag":            [1, 0],
        "owner_tenure_months":  [3, 60],
        "auto_test_coverage":   [0.10, 0.95],
        "label_risk_tier":      ["Critical", "Low"],
    })


def test_engineer_features_adds_all_columns(sample_df):
    df_out = engineer_features(sample_df)
    expected = ["risk_velocity", "deficiency_density", "auto_gap_score",
                "owner_risk_profile", "erp_complexity_index"]
    for col in expected:
        assert col in df_out.columns, f"Missing engineered feature: {col}"


def test_risk_velocity_range(sample_df):
    df_out = engineer_features(sample_df)
    assert (df_out["risk_velocity"] >= 0).all()
    assert (df_out["risk_velocity"] <= 1).all()


def test_auto_gap_score_amplified_for_itgc(sample_df):
    df_out = engineer_features(sample_df)
    itgc_row = df_out[df_out["itgc_flag"] == 1]["auto_gap_score"].values[0]
    non_itgc_row = df_out[df_out["itgc_flag"] == 0]["auto_gap_score"].values[0]
    # ITGC with low coverage should score higher than non-ITGC with high coverage
    assert itgc_row > non_itgc_row


def test_erp_complexity_sap_highest(sample_df):
    df_out = engineer_features(sample_df)
    sap_score = df_out[df_out["erp_system"] == "SAP"]["erp_complexity_index"].values[0]
    netsuite_score = df_out[df_out["erp_system"] == "NetSuite"]["erp_complexity_index"].values[0]
    assert sap_score > netsuite_score


def test_feature_columns_consistent(sample_df):
    df_out = engineer_features(sample_df)
    feat_cols = get_feature_columns()
    raw_cols = ["erp_system"]  # encoded separately
    for col in feat_cols:
        assert col in df_out.columns or col == "erp_system_enc", f"Column {col} missing"


def test_no_nulls_after_engineering(sample_df):
    df_out = engineer_features(sample_df)
    engineered = ["risk_velocity", "deficiency_density", "auto_gap_score",
                  "owner_risk_profile", "erp_complexity_index"]
    assert df_out[engineered].isnull().sum().sum() == 0
