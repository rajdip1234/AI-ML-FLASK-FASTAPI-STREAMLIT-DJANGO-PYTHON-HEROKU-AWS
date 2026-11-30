# StayMetrics AI
## Airbnb Market Intelligence & Investment Analytics

StayMetrics AI is an interactive Streamlit dashboard for exploring New York City Airbnb listing data. It helps investigate neighbourhood pricing, room-type positioning, listing concentration, availability patterns, and unusual asking prices.

This guide explains how to download the source code, prepare the dataset, run the project on Windows, optionally publish changes to your own GitHub repository, and deploy the dashboard on Streamlit Community Cloud.

---

## 1. Project overview

### Challenge objective

Use public Inside Airbnb data to investigate:

1. How median nightly asking price varies by neighbourhood.
2. How price and review scores relate, and where exceptions appear.
3. How room-type mix varies across neighbourhoods.
4. How geographically concentrated listing supply is.
5. Which listings have unusually high asking prices.

### Dashboard features

The dashboard includes KPI cards, neighbourhood rankings, price-versus-rating analysis, room-type mix, availability distribution, a geographic view, an exception table, interactive filters, and CSV export.

### Technology

- Python 3.12
- Streamlit
- Pandas and NumPy
- Parquet for processed data
- Plotly / dashboard visualisations (as used by the project requirements)
- pytest for automated tests
- Docker and GitHub Actions configuration

---

## 2. Repository and project folder

The original project is stored in this repository:

- GitHub repository: https://github.com/rajdip1234/AI-ML-FLASK-FASTAPI-STREAMLIT-DJANGO-PYTHON-HEROKU-AWS
- Project directory: `streamlit/staymetrics-ai`
- App entry point: `streamlit/staymetrics-ai/app/Home.py`

If you fork or download the project, use your own local folder path. The commands in this guide assume that your terminal is opened in the `staymetrics-ai` project root, the folder containing `app`, `data`, `scripts`, and `src`.

### Download the source code

**Option A: Download the whole repository as ZIP**

1. Open the [GitHub repository](https://github.com/rajdip1234/AI-ML-FLASK-FASTAPI-STREAMLIT-DJANGO-PYTHON-HEROKU-AWS).
2. Select **Code → Download ZIP**.
3. Extract the ZIP.
4. Open the `streamlit\staymetrics-ai` folder in CMD or PowerShell.

**Option B: Clone the repository with Git**

```cmd
git clone --branch master https://github.com/rajdip1234/AI-ML-FLASK-FASTAPI-STREAMLIT-DJANGO-PYTHON-HEROKU-AWS.git
cd AI-ML-FLASK-FASTAPI-STREAMLIT-DJANGO-PYTHON-HEROKU-AWS\streamlit\staymetrics-ai
```

If you fork the repository, replace the URL with your own fork URL. If the default branch is not `master`, replace `master` with the branch name shown on your GitHub repository page.

---

## 3. Requirements

For the Windows instructions below, install:

- Windows 10 or later
- Python 3.12 (including the Python Launcher `py`)
- Git for Windows (only needed for Git clone/push workflows)
- Internet access for downloading dependencies and the dataset

Check Python:

```cmd
py -3.12 --version
```

If this command is not recognised, install Python 3.12 and enable the Python Launcher during installation. Reopen CMD after installation.

---

## 4. Download the correct Airbnb dataset

### Important: use Detailed Listings data

This project requires the `neighbourhood_cleansed` column. The Inside Airbnb **summary** file named `listings.csv` does not contain all the detailed listing fields needed by this pipeline.

Download **`listings.csv.gz` (Detailed Listings data)** for:

- City: New York City
- Region: New York
- Country: United States
- Snapshot used when this guide was prepared: 14 September 2026

Official data portal:

https://insideairbnb.com/get-the-data/

Direct download for the 14 September 2026 NYC detailed listings snapshot:

https://data.insideairbnb.com/united-states/ny/new-york-city/2026-09-14/data/listings.csv.gz

The data portal can change as new snapshots are published. If the direct link no longer works, open the official portal, find **New York City, New York, United States**, and download the latest **`listings.csv.gz` / Detailed Listings data**. Record the snapshot date in your project notes.

### Save the file in the correct location

Create this folder if it does not already exist:

```text
data/
└── raw/
    └── listings.csv.gz
```

The expected file path is:

`data\raw\listings.csv.gz`

Do not rename the compressed file to `listings.csv`. The preparation command below extracts it to `data\raw\listings.csv`.

### Dataset licensing and privacy

Inside Airbnb publishes the dataset under its stated terms and data licence. Review the [Inside Airbnb data page](https://insideairbnb.com/get-the-data/) and its [terms](https://insideairbnb.com/terms/) before redistributing raw data. Do not publish host-identifying or personal fields in screenshots, exports, or public examples.

---

## 5. Run the dashboard on Windows (CMD)

Open CMD in the project root, for example:

`D:\your-folder\staymetrics-ai`

The project root must contain `app`, `data`, `scripts`, and `src`.

### One-command setup, dataset preparation, and launch

Paste the following as **one continuous line** in CMD:

```cmd
if not exist ".venv\Scripts\python.exe" py -3.12 -m venv .venv && call .venv\Scripts\activate.bat && python -m pip install --upgrade pip && python -m pip install -r app\requirements.txt && python -c "import gzip,shutil; s=gzip.open(r'data/raw/listings.csv.gz','rb'); d=open(r'data/raw/listings.csv','wb'); shutil.copyfileobj(s,d); s.close(); d.close(); print('Detailed CSV extracted')" && python -c "import csv; f=open(r'data/raw/listings.csv',encoding='utf-8'); h=next(csv.reader(f)); f.close(); assert 'neighbourhood_cleansed' in h, 'Wrong CSV: required column missing'; print('Dataset schema verified')" && python scripts\build_dataset.py --input data\raw\listings.csv && set "PYTHONPATH=src" && python -m streamlit run app\Home.py
```

This command:

1. Creates `.venv` if it does not exist.
2. Activates the virtual environment.
3. Updates pip and installs dependencies from `app\requirements.txt`.
4. Extracts the detailed compressed CSV to `data\raw\listings.csv`.
5. checks that the required `neighbourhood_cleansed` column exists.
6. Builds the processed dataset.
7. Starts Streamlit and opens the dashboard in your browser.

The command expects `data\raw\listings.csv.gz` to have already been downloaded. It re-extracts the CSV each time it runs.

### Run again after initial setup

Once the environment and dataset have been prepared, use:

```cmd
call .venv\Scripts\activate.bat && set "PYTHONPATH=src" && python -m streamlit run app\Home.py
```

To stop the local server, press `Ctrl+C` in the CMD window.

### Optional: profile the raw dataset

If you want to inspect the raw data before building the processed dataset:

```cmd
.venv\Scripts\python.exe scripts\profile_data.py --input data\raw\listings.csv
```

### Verify the processed output

After the build script finishes, inspect:

```cmd
dir data\processed
```

The current project output is expected to include a cleaned Parquet file such as `listing_clean.parquet`. Use the exact filename generated by your copy of `scripts\build_dataset.py`.

---

## 6. Project structure

The important project files and folders are:

```text
staymetrics-ai/
├── app/
│   ├── Home.py
│   └── requirements.txt
├── assets/
├── data/
│   ├── raw/
│   │   └── listings.csv.gz
│   └── processed/
│       └── listing_clean.parquet
├── scripts/
│   ├── profile_data.py
│   └── build_dataset.py
├── src/
│   └── staymetrics/
├── tests/
├── .gitignore
├── Dockerfile
├── README.md
├── pyproject.toml
└── GUIDE.md
```

The exact contents may evolve as the project is updated. The raw CSV created during extraction is `data/raw/listings.csv`; it is not shown above because the compressed file is the download artifact and the extracted file can be regenerated.

---

## 7. Run automated tests

From the project root, with the virtual environment active:

```cmd
python -m pytest -q
```

If pytest is not installed in the environment, check that it is listed in `app\requirements.txt` or install it into the active virtual environment:

```cmd
python -m pip install pytest
```

---

## 8. Upload your own copy to GitHub (optional)

This section is for someone who wants to publish a copy under their **own GitHub account and repository**. It is not required just to run the dashboard.

### 8.1 Create your own repository

1. Sign in to https://github.com/.
2. Create a new repository, for example `staymetrics-ai`.
3. Choose the repository visibility you want.
4. If you already have the project files locally, create the GitHub repository without adding a second README, `.gitignore`, or licence file. This avoids an unrelated initial-history merge.
5. Copy your repository URL. It will look like:

`https://github.com/YOUR_GITHUB_USERNAME/YOUR_REPOSITORY_NAME.git`

### 8.2 Configure Git identity (once per computer)

Replace the values with your own GitHub display name and email:

```cmd
git config --global user.name "Your Name" && git config --global user.email "your-github-email@example.com"
```

The Git commit identity email does not have to be your public contact email. You can use a GitHub-provided `noreply` address if you want to keep your email private.

### 8.3 Initialise and push the project

Run from the local `staymetrics-ai` project root. Replace the remote URL and branch name as needed:

```cmd
git init && git branch -M main && git add . && git commit -m "Add StayMetrics AI dashboard" && git remote add origin https://github.com/YOUR_GITHUB_USERNAME/YOUR_REPOSITORY_NAME.git && git push -u origin main
```

If the project is already a Git clone with an existing `origin`, do not run `git remote add origin` again. Check the configured remote first:

```cmd
git remote -v
```

For later updates:

```cmd
git add -A && git commit -m "Update StayMetrics AI" && git push
```

### 8.4 If you want the project inside a subfolder of an existing repository

For example, the original repository uses:

`streamlit\staymetrics-ai`

Set your own repository root and project destination in PowerShell. The following is an example **maintainer workflow**, not a command that every person needs to run. Replace the source folder, repository folder, repository URL, GitHub username, and branch to match your computer and repository.

**Copy project source files, excluding local environments and datasets:**

```powershell
$ErrorActionPreference='Stop'; $src='D:\PATH\TO\staymetrics-ai'; $repo='D:\PATH\TO\YOUR-CLONED-REPOSITORY'; $dest=Join-Path $repo 'streamlit\staymetrics-ai'; if(!(Test-Path $src)){throw 'Source project folder not found'}; if(!(Test-Path (Join-Path $repo '.git'))){throw 'Destination is not a Git repository'}; New-Item -ItemType Directory -Force -Path $dest | Out-Null; robocopy $src $dest /E /R:2 /W:2 /XD (Join-Path $src '.venv') (Join-Path $src '.git') (Join-Path $src '__pycache__') (Join-Path $src '.pytest_cache') (Join-Path $src 'data\raw') (Join-Path $src 'data\processed') /XF '*.pyc' '.env'; if($LASTEXITCODE -ge 8){throw 'File copy failed'}; git -C $repo add -A -- streamlit/staymetrics-ai; git -C $repo commit -m 'Add StayMetrics AI project'; git -C $repo push origin main
```

If your branch is `master`, replace `main` with `master` in the push command. Check `git status` and resolve any errors before retrying.

**Copy the compressed raw dataset and processed output separately (optional):**

```powershell
$ErrorActionPreference='Stop'; $src='D:\PATH\TO\staymetrics-ai'; $repo='D:\PATH\TO\YOUR-CLONED-REPOSITORY'; $dest=Join-Path $repo 'streamlit\staymetrics-ai'; if(!(Test-Path (Join-Path $src 'data\raw\listings.csv.gz'))){throw 'Compressed dataset not found'}; New-Item -ItemType Directory -Force -Path (Join-Path $dest 'data\raw'),(Join-Path $dest 'data\processed') | Out-Null; Copy-Item (Join-Path $src 'data\raw\listings.csv.gz') (Join-Path $dest 'data\raw') -Force; Copy-Item (Join-Path $src 'data\processed\*') (Join-Path $dest 'data\processed') -Force; git -C $repo add -f -- streamlit/staymetrics-ai/data/raw/listings.csv.gz streamlit/staymetrics-ai/data/processed; git -C $repo commit -m 'Add StayMetrics AI datasets'; git -C $repo push origin main
```

Use the same branch name for your repository. The `-f` option overrides ignore rules for the named dataset paths; use it only when you have checked that the data may be redistributed and that the files are within GitHub's limits.

### Git and data file guidance

- Do not upload `.venv`, `.git`, `__pycache__`, `.pytest_cache`, `.pyc`, or `.env`.
- Keep credentials and API keys out of Git. Use Streamlit secrets for deployment secrets.
- The extracted `data/raw/listings.csv` is a duplicate representation of the compressed source and can be regenerated from `listings.csv.gz`.
- The raw and processed data may be excluded by `.gitignore`. Do not force-add them without reviewing the data terms, file size, and repository policy.
- GitHub blocks ordinary Git files larger than 100 MB. Git LFS may be appropriate for large versioned data, subject to its storage and bandwidth quotas.
- For a public portfolio repository, prefer keeping raw data out of Git and using a documented, permitted data download or an approved storage location. Ensure the app can access the data at runtime.

---

## 9. Deploy to Streamlit Community Cloud

Official service:

https://share.streamlit.io/

Official deployment documentation:

https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app

### Before deploying

1. Push the project code to a GitHub repository that Streamlit Community Cloud can access.
2. Ensure `app/requirements.txt` exists and lists the app's Python dependencies.
3. Ensure the application can find its processed dataset in the deployed environment.
4. Do not assume files on your computer are available in the cloud. Community Cloud receives the repository contents, not your local hard drive.
5. If the dataset is not committed to the repository, configure an approved hosted download or storage mechanism and update the app's data-loading code to use it. Do not put private credentials in source code.

### Deploy steps

1. Open https://share.streamlit.io/.
2. Sign in with GitHub and authorise access to the repository.
3. Select **Create app**.
4. Choose **Deploy a public app from GitHub** (wording may vary).
5. Select your repository.
6. Select the branch, such as `main` or `master`.
7. Set the **Main file path** to the path of the Streamlit entry point, relative to the repository root.

For the original repository, use:

`streamlit/staymetrics-ai/app/Home.py`

For a repository containing the project at its root, use:

`app/Home.py`

8. Deploy the app and review the deployment logs if it fails.
9. Open the generated `*.streamlit.app` URL and test the dashboard filters, charts, map, and downloads.

### Important: data paths on Community Cloud

Community Cloud runs the app from the repository root. Paths in the app must therefore be valid relative to that root. For a nested project, the app's code should correctly resolve paths to `streamlit/staymetrics-ai/data/...`; do not assume the current working directory is automatically the app subfolder.

If the app currently uses paths such as `data/processed/listing_clean.parquet` relative to the project root, verify that the code resolves them correctly on Community Cloud. If necessary, construct paths relative to the Python file's location (for example, using `pathlib.Path(__file__).resolve()` and the appropriate parent directories).

The app's processed data must be present at deployment or downloaded from an approved source at runtime. A local-only dataset will cause a missing-file error in the cloud.

---

## 10. Docker (optional)

Run these commands from the project root if Docker Desktop is installed and running:

```cmd
docker build -t staymetrics-ai .
docker run --rm -p 8501:8501 -v "%cd%/data:/app/data" staymetrics-ai
```

Then open:

http://localhost:8501

The volume mount makes the local `data` folder available inside the container. Confirm that the Dockerfile's working directory and data paths match the project layout.

---

## 11. Data caveats and responsible interpretation

- Asking price is not realised revenue.
- `availability_365` is not occupancy.
- Reviews and ratings are imperfect proxies for demand and quality.
- Do not claim that `price × (365 - availability_365)` is actual revenue.
- Snapshot data does not establish causation.
- High asking prices are not necessarily successful or profitable listings.
- Avoid exposing host-identifying fields or personal information in public exports and screenshots.
- Record the dataset snapshot date whenever publishing results so that readers can understand the time period represented.

---

## 12. Engineering roadmap

Potential next improvements:

- Add a FastAPI service with Pydantic validation.
- Store curated data in PostgreSQL and use DuckDB for analytical queries.
- Add versioned ingestion and reproducible data snapshots.
- Add data-quality checks and automated validation gates.
- Add explainable anomaly detection for unusual listing patterns.
- Build a React or Next.js frontend if a separate web interface is needed.
- Add authentication and audit logs only when multi-user requirements justify them.

---

## 13. Troubleshooting

### `Dataset is missing required columns: neighbourhood_cleansed`

You probably downloaded the summary `listings.csv`. Download the detailed `listings.csv.gz` file and extract it using the one-command setup in Section 5.

### `FileNotFoundError` for `listings.csv.gz`

Confirm that the file exists at:

`data\raw\listings.csv.gz`

Make sure CMD is open in the project root.

### `No module named streamlit` or another missing package

Activate `.venv` and install the project's requirements:

```cmd
call .venv\Scripts\activate.bat && python -m pip install -r app\requirements.txt
```

### Streamlit starts but reports a missing Parquet file

Run the dataset extraction and build steps in Section 5. Confirm the output exists in `data\processed`.

### Git push is rejected

Run:

```cmd
git status
git pull --rebase origin main
```

Replace `main` with your actual branch if needed. Resolve any merge conflicts before pushing again. Do not use force-push as a routine fix.

### Community Cloud deployment fails

Check the deployment logs, repository access, branch, main file path, dependency file, and whether the processed dataset is available to the deployed app.

---

## 14. Useful links

| Resource | Link |
|---|---|
| Project GitHub repository | https://github.com/rajdip1234/AI-ML-FLASK-FASTAPI-STREAMLIT-DJANGO-PYTHON-HEROKU-AWS |
| StayMetrics AI folder | https://github.com/rajdip1234/AI-ML-FLASK-FASTAPI-STREAMLIT-DJANGO-PYTHON-HEROKU-AWS/tree/master/streamlit/staymetrics-ai |
| Inside Airbnb data portal | https://insideairbnb.com/get-the-data/ |
| NYC detailed listings snapshot (14 Sep 2026) | https://data.insideairbnb.com/united-states/ny/new-york-city/2026-09-14/data/listings.csv.gz |
| Inside Airbnb terms | https://insideairbnb.com/terms/ |
| Streamlit Community Cloud | https://share.streamlit.io/ |
| Streamlit deployment guide | https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app |
| Streamlit file organisation | https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/file-organization |
| Streamlit app management | https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app |
| Git download | https://git-scm.com/downloads |
| Python downloads | https://www.python.org/downloads/ |

---

**Data source:** Inside Airbnb — https://insideairbnb.com/
