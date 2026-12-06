"""Load and prepare the credit-card customer data for segmentation (INL2)."""

from pathlib import Path

import numpy as np
import pandas as pd

CUSTOMERS_FILE = "Customer Data.csv"
ID_COLUMN = "CUST_ID"
# PURCHASES equals ONEOFF_PURCHASES + INSTALLMENTS_PURCHASES in 99.8% of rows.
REDUNDANT_COLUMNS: tuple[str, ...] = ("PURCHASES",)
FREQUENCY_COLUMNS: tuple[str, ...] = (
    "BALANCE_FREQUENCY",
    "PURCHASES_FREQUENCY",
    "ONEOFF_PURCHASES_FREQUENCY",
    "PURCHASES_INSTALLMENTS_FREQUENCY",
    "CASH_ADVANCE_FREQUENCY",
)
# Heavy-tailed, non-negative columns (amounts, counts, ratios): log1p shrinks the tail.
LOG_COLUMNS: tuple[str, ...] = (
    "BALANCE",
    "ONEOFF_PURCHASES",
    "INSTALLMENTS_PURCHASES",
    "CASH_ADVANCE",
    "CASH_ADVANCE_TRX",
    "PURCHASES_TRX",
    "CREDIT_LIMIT",
    "PAYMENTS",
    "MINIMUM_PAYMENTS",
    "PAYMENT_RATIO",
    "UTILIZATION",
)


def load_customers(data_dir: Path) -> pd.DataFrame:
    """Read the raw customer table, indexed by customer id.

    Args:
        data_dir: Folder holding ``Customer Data.csv``.

    Returns:
        One row per customer, the 17 behavioural variables as columns.

    Raises:
        ValueError: If a customer id appears twice.
    """
    raw = pd.read_csv(data_dir / CUSTOMERS_FILE)
    if raw[ID_COLUMN].duplicated().any():
        msg = "Duplicated customer ids"
        raise ValueError(msg)
    return raw.set_index(ID_COLUMN)


def build_features(raw: pd.DataFrame) -> pd.DataFrame:
    """Clean the raw table and derive the clustering features (unscaled).

    Drops customers without a credit limit, fills missing minimum payments with
    the median, caps frequencies at 1, drops redundant columns, adds three
    ratios that map to product recommendations, and applies ``log1p`` to the
    heavy-tailed columns. Scaling is left to the modeling pipeline.

    Args:
        raw: Output of ``load_customers``.

    Returns:
        One row per kept customer, 19 numeric features, no missing value.
    """
    customers = raw.dropna(subset=["CREDIT_LIMIT"]).copy()
    customers["MINIMUM_PAYMENTS"] = customers["MINIMUM_PAYMENTS"].fillna(
        customers["MINIMUM_PAYMENTS"].median()
    )
    frequencies = list(FREQUENCY_COLUMNS)
    customers[frequencies] = customers[frequencies].clip(upper=1.0)

    customers["UTILIZATION"] = customers["BALANCE"] / customers["CREDIT_LIMIT"]
    customers["PAYMENT_RATIO"] = customers["PAYMENTS"] / customers["MINIMUM_PAYMENTS"]
    spending = customers["CASH_ADVANCE"] + customers["PURCHASES"]
    # A customer with neither cash advance nor purchases has no cash-advance share: 0.
    customers["CASH_ADVANCE_SHARE"] = (
        customers["CASH_ADVANCE"] / spending.where(spending > 0)
    ).fillna(0.0)

    customers = customers.drop(columns=list(REDUNDANT_COLUMNS))
    logged = list(LOG_COLUMNS)
    customers[logged] = np.log1p(customers[logged])
    return customers
