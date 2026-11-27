from pathlib import Path
import plotly as plt
import sys
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from staymetrics.data import load_listings

st.set_page_config(page_title="StayMetrics AI", page_icon="⌂", layout="wide")
st.markdown("<style>.block-container{padding-top:1.5rem;max-width:1500px}[data-testid=stMetric]{background:#111b2c;border:1px solid #25334b;padding:14px;border-radius:12px}</style>", unsafe_allow_html=True)
st.title("StayMetrics AI")
st.caption("AIRBNB MARKET INTELLIGENCE / NEW YORK CITY / PUBLIC DATA")

try:
    data = load_listings()
except Exception as exc:
    st.error("Real dataset not configured.")
    st.markdown("Download the **summary `listings.csv`** for New York City from [Inside Airbnb](https://insideairbnb.com/get-the-data/) and save it to `data/raw/listings.csv`. Then run `python scripts/build_dataset.py --input data/raw/listings.csv`.")
    st.code(str(exc))
    st.stop()

with st.sidebar:
    st.header("Market filters")
    areas = sorted(data["neighbourhood_cleansed"].dropna().unique().tolist())
    chosen_areas = st.multiselect("Neighbourhood", areas)
    rooms = sorted(data["room_type"].dropna().unique().tolist())
    chosen_rooms = st.multiselect("Room type", rooms, default=rooms)
    max_price = int(max(100, min(2000, data["price"].quantile(.99))))
    price_range = st.slider("Nightly asking price (USD)", 0, max_price, (0, max_price))
    min_reviews = st.number_input("Minimum reviews", min_value=0, value=0, step=1)

df = data.copy()
if chosen_areas:
    df = df[df.neighbourhood_cleansed.isin(chosen_areas)]
if chosen_rooms:
    df = df[df.room_type.isin(chosen_rooms)]
df = df[df.price.between(*price_range) & df.number_of_reviews.ge(min_reviews)]
if df.empty:
    st.warning("No listings match these filters.")
    st.stop()

k1,k2,k3,k4 = st.columns(4)
k1.metric("Listings", f"{len(df):,}")
k2.metric("Median asking price", f"${df.price.median():,.0f}")
rating = df.review_scores_rating.median() if "review_scores_rating" in df else np.nan
k3.metric("Median rating", f"{rating:.2f}/5" if pd.notna(rating) else "N/A")
k4.metric("Median available days", f"{df.availability_365.median():.0f}")

a,b = st.columns(2)
with a:
    st.subheader("Neighbourhood pricing")
    area = df.groupby("neighbourhood_cleansed", observed=True).agg(median_price=("price","median"), listings=("id","count")).query("listings >= 5").sort_values("median_price", ascending=False).head(15).reset_index()
    if not area.empty:
        fig = px.bar(area.sort_values("median_price"), x="median_price", y="neighbourhood_cleansed", orientation="h", color="listings", labels={"median_price":"Median nightly price (USD)", "neighbourhood_cleansed":"Neighbourhood", "listings":"Listings"})
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Insufficient neighbourhood sample size.")
with b:
    st.subheader("Price versus guest rating")
    if "review_scores_rating" in df:
        s = df.dropna(subset=["review_scores_rating"])
        fig = px.scatter(s, x="price", y="review_scores_rating", color="room_type", opacity=.55, hover_data=["neighbourhood_cleansed","number_of_reviews"], labels={"price":"Nightly asking price (USD)","review_scores_rating":"Review score"})
        fig.update_xaxes(range=[0, min(max_price,1000)])
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Review score is unavailable.")

a,b = st.columns(2)
with a:
    st.subheader("Room-type market mix")
    room_mix = df.groupby("room_type", observed=True).size().reset_index(name="listings")
    st.plotly_chart(px.pie(room_mix, names="room_type", values="listings", hole=.55), use_container_width=True)
with b:
    st.subheader("Availability distribution")
    st.plotly_chart(px.histogram(df, x="availability_365", color="room_type", nbins=30, labels={"availability_365":"Available days in next 365"}), use_container_width=True)

st.subheader("Geographic supply")
st.caption("Coordinates are approximate listing locations from the public dataset.")
map_df = df.dropna(subset=["latitude","longitude"])
if len(map_df) > 5000:
    map_df = map_df.sample(5000, random_state=42)
st.map(map_df.rename(columns={"latitude":"lat","longitude":"lon"})[["lat","lon"]], use_container_width=True)

st.subheader("Price exceptions")
q1,q3 = df.price.quantile([.25,.75])
upper = q3 + 1.5*(q3-q1)
exceptions = df[df.price > upper].sort_values("price", ascending=False).head(20)
st.write(f"{int((df.price > upper).sum()):,} listings exceed the IQR upper fence (${upper:,.0f}). These are unusual asking prices, not necessarily errors or investment opportunities.")
cols = [c for c in ["name","neighbourhood_cleansed","room_type","price","review_scores_rating","number_of_reviews"] if c in exceptions]
st.dataframe(exceptions[cols], use_container_width=True, hide_index=True)

st.subheader("Filtered listings")
st.dataframe(df.head(1000), use_container_width=True, hide_index=True)
st.download_button("Download filtered CSV", df.to_csv(index=False).encode("utf-8"), "staymetrics_filtered_listings.csv", "text/csv")
st.caption("Source: Inside Airbnb. Asking price and availability are snapshot measures, not realised revenue or occupancy.")
