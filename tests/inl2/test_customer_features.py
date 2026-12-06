import numpy as np
import pandas as pd
import pytest

from applied_ml.inl2.data import build_features, load_customers

RAW_COLUMNS = {
    "BALANCE": [100.0, 2000.0, 50.0, 10.0],
    "BALANCE_FREQUENCY": [1.0, 0.5, 1.0, 1.0],
    "PURCHASES": [300.0, 0.0, 0.0, 30.0],
    "ONEOFF_PURCHASES": [200.0, 0.0, 0.0, 30.0],
    "INSTALLMENTS_PURCHASES": [100.0, 0.0, 0.0, 0.0],
    "CASH_ADVANCE": [0.0, 500.0, 0.0, 0.0],
    "PURCHASES_FREQUENCY": [0.5, 0.0, 0.0, 0.1],
    "ONEOFF_PURCHASES_FREQUENCY": [0.3, 0.0, 0.0, 0.1],
    "PURCHASES_INSTALLMENTS_FREQUENCY": [0.2, 0.0, 0.0, 0.0],
    "CASH_ADVANCE_FREQUENCY": [0.0, 1.5, 0.0, 0.0],
    "CASH_ADVANCE_TRX": [0, 3, 0, 0],
    "PURCHASES_TRX": [5, 0, 0, 1],
    "CREDIT_LIMIT": [1000.0, 1000.0, 500.0, np.nan],
    "PAYMENTS": [200.0, 0.0, 0.0, 10.0],
    "MINIMUM_PAYMENTS": [100.0, np.nan, 300.0, 50.0],
    "PRC_FULL_PAYMENT": [0.0, 0.0, 0.0, 1.0],
    "TENURE": [12, 12, 6, 12],
}


@pytest.fixture
def raw():
    return pd.DataFrame(
        RAW_COLUMNS, index=pd.Index(["A", "B", "C", "D"], name="CUST_ID")
    )


def test_load_indexes_customers_by_id(tmp_path, raw):
    raw.reset_index().to_csv(tmp_path / "Customer Data.csv", index=False)

    assert list(load_customers(tmp_path).index) == ["A", "B", "C", "D"]


def test_load_rejects_duplicated_ids(tmp_path, raw):
    duplicated = raw.reset_index()
    duplicated.loc[1, "CUST_ID"] = "A"
    duplicated.to_csv(tmp_path / "Customer Data.csv", index=False)

    with pytest.raises(ValueError, match="Duplicated"):
        load_customers(tmp_path)


def test_build_drops_customers_without_credit_limit(raw):
    assert list(build_features(raw).index) == ["A", "B", "C"]


def test_build_leaves_no_missing_value_and_drops_purchases(raw):
    features = build_features(raw)

    assert not features.isna().any().any()
    assert "PURCHASES" not in features.columns


def test_build_fills_missing_minimum_payment_with_median(raw):
    features = build_features(raw)

    assert features.loc["B", "MINIMUM_PAYMENTS"] == pytest.approx(np.log1p(200.0))


def test_build_caps_frequencies_at_one(raw):
    assert build_features(raw).loc["B", "CASH_ADVANCE_FREQUENCY"] == 1.0


def test_build_derives_ratios(raw):
    features = build_features(raw)

    assert features.loc["B", "UTILIZATION"] == pytest.approx(np.log1p(2.0))
    assert features.loc["B", "CASH_ADVANCE_SHARE"] == pytest.approx(1.0)
    assert features.loc["A", "PAYMENT_RATIO"] == pytest.approx(np.log1p(2.0))


def test_build_sets_zero_cash_share_without_any_spending(raw):
    assert build_features(raw).loc["C", "CASH_ADVANCE_SHARE"] == 0.0
