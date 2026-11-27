import streamlit as st
import pandas as pd
from .config import RAW_FILE, PROCESSED_FILE
from .transforms import clean_listings, add_outlier_flags

@st.cache_data(show_spinner="Loading and validating listings…")
def load_listings():
    if PROCESSED_FILE.exists():
        df = pd.read_parquet(PROCESSED_FILE)
    elif RAW_FILE.exists():
        df = clean_listings(pd.read_csv(RAW_FILE, low_memory=False))
    else:
        raise FileNotFoundError(f"Download NYC summary listings.csv and save it to {RAW_FILE}")
    return add_outlier_flags(df)
