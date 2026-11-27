from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW_FILE = ROOT / "data" / "raw" / "listings.csv"
PROCESSED_FILE = ROOT / "data" / "processed" / "listings_clean.parquet"
REQUIRED_COLUMNS = [
    "id", "name", "neighbourhood_cleansed", "latitude", "longitude",
    "room_type", "price", "minimum_nights", "number_of_reviews",
    "availability_365"
]
OPTIONAL_NUMERIC = [
    "reviews_per_month", "review_scores_rating",
    "calculated_host_listings_count", "number_of_reviews_ltm"
]
