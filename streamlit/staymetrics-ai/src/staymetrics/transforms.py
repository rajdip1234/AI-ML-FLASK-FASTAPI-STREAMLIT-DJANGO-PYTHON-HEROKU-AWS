import re
import numpy as np
import pandas as pd
from .config import REQUIRED_COLUMNS, OPTIONAL_NUMERIC

def parse_price(value):
    if pd.isna(value):
        return np.nan
    if isinstance(value, (int, float, np.number)):
        return float(value)
    cleaned = re.sub(r"[^0-9.]", "", str(value).replace(",", ""))
    try:
        return float(cleaned) if cleaned else np.nan
    except ValueError:
        return np.nan

def validate_columns(df):
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Dataset is missing required columns: {', '.join(missing)}")

def clean_listings(df):
    """Clean a summary listings dataframe without inventing values."""
    validate_columns(df)
    out = df.copy().drop_duplicates(subset=["id"], keep="last")
    out["price"] = out["price"].map(parse_price)
    numeric = [
        "latitude", "longitude", "minimum_nights", "number_of_reviews",
        "availability_365", *OPTIONAL_NUMERIC
    ]
    for col in numeric:
        if col in out.columns:
            out[col] = pd.to_numeric(out[col], errors="coerce")
    for col in ["name", "neighbourhood_cleansed", "room_type"]:
        out[col] = out[col].astype("string").str.strip()
    out = out[out["id"].notna()]
    out = out[out["price"].gt(0) & out["price"].lt(10000)]
    out = out[out["latitude"].between(-90, 90) & out["longitude"].between(-180, 180)]
    out = out[out["availability_365"].between(0, 365)]
    out["price_band"] = pd.cut(
        out["price"], bins=[0, 75, 150, 300, 600, np.inf],
        labels=["<$75", "$75–150", "$150–300", "$300–600", "$600+"]
    )
    return out.reset_index(drop=True)

def add_outlier_flags(df):
    out = df.copy()
    if out.empty:
        out["price_outlier"] = False
        return out
    q1, q3 = out["price"].quantile([.25, .75])
    out["price_outlier"] = out["price"] > q3 + 1.5 * (q3 - q1)
    return out
