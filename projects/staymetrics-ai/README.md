# StayMetrics AI
Airbnb Market Intelligence & Investment Analytics

## Challenge objective
Use real public data to investigate neighbourhood pricing, room-type positioning, listing concentration, availability and unusual market patterns. The app includes interactive charts, filters and CSV export.

## Dataset
1. Visit https://insideairbnb.com/get-the-data/
2. Find New York City, New York, United States.
3. Download the summary `listings.csv` (not `listings.csv.gz`).
4. Save it as `data/raw/listings.csv`.
5. Record the snapshot date in your published project notes. The portal lists a 14 September 2026 NYC snapshot at the time this starter was prepared.

The raw data is not bundled or fabricated. Review Inside Airbnb data policies before redistribution.

## Run on Windows
```cmd
py -3.12 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python scripts/profile_data.py --input data/raw/listings.csv
python scripts/build_dataset.py --input data/raw/listings.csv
streamlit run app/Home.py
```

## Questions
1. How does median nightly asking price vary by neighbourhood?
2. How do price and review scores relate, and where are exceptions?
3. How does room-type mix vary?
4. How concentrated is supply geographically?
5. Which listings have unusually high asking prices?

## Dashboard
KPI cards, neighbourhood ranking, price-vs-rating scatter, room-type mix, availability histogram, geographic map, exception table, filters and CSV export.

## Data caveats
- Asking price is not realised revenue.
- `availability_365` is not occupancy.
- Reviews and ratings are imperfect demand/quality proxies.
- Do not claim `price × (365 - availability_365)` is actual revenue.
- Snapshot data does not establish causation.
- Avoid exposing host-identifying fields in public exports/screenshots.

## Engineering
The repository includes modular transformations, profiling, Parquet output, unit tests, Docker and GitHub Actions CI. Run tests with `pytest -q`.

## Deployment
Deploy the repository to Streamlit Community Cloud. Make the real dataset available through an appropriate private or approved deployment mechanism. Do not commit large raw data files to a public Git repository.

Docker:
```cmd
docker build -t staymetrics-ai .
docker run --rm -p 8501:8501 -v "%cd%/data:/app/data" staymetrics-ai
```

## Senior-level roadmap
Add FastAPI + Pydantic, PostgreSQL, DuckDB, versioned ingestion, data-quality gates, explainable anomaly detection, and a React/Next.js frontend. Implement authentication and audit logs when multi-user requirements justify them.

Data source: Inside Airbnb, https://insideairbnb.com/
