import argparse, json, sys
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from staymetrics.profiling import profile_dataframe
parser = argparse.ArgumentParser()
parser.add_argument("--input", required=True)
args = parser.parse_args()
df = pd.read_csv(args.input, low_memory=False)
print(json.dumps(profile_dataframe(df), indent=2, default=str))
