import argparse, sys
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from staymetrics.transforms import clean_listings
parser = argparse.ArgumentParser()
parser.add_argument("--input", required=True)
parser.add_argument("--output", default="data/processed/listings_clean.parquet")
args = parser.parse_args()
raw = pd.read_csv(args.input, low_memory=False)
clean = clean_listings(raw)
out = Path(args.output)
out.parent.mkdir(parents=True, exist_ok=True)
clean.to_parquet(out, index=False)
print(f"Saved {len(clean):,} rows to {out}; excluded {len(raw)-len(clean):,} rows.")
