# News Sentiment Analysis

Financial markets often react to news. This repository is a Python data-science workspace for:

- exploring financial news headline data (EDA)
- scoring headlines with sentiment (VADER)
- computing technical indicators from historical prices
- correlating daily sentiment with daily returns

The workflow is notebook-driven (see **Notebooks**), with reusable code intended to live in `src/`.

## Quickstart

### 1) Create a virtual environment

Windows (PowerShell):

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 2) Add data files

Place raw input files under `data/raw/` (this folder is intentionally excluded from git).

Minimum expected files:

- `data/raw/news.csv`
- `data/raw/AAPL_stock.csv` (or another ticker, but the notebooks currently reference AAPL)

### 3) Run notebooks (from repo root)

Open and run these notebooks in order:

1. `notebooks/task1_eda.ipynb`
2. `notebooks/task2_indicators.ipynb`
3. `notebooks/task3_correlation.ipynb`

Plots are written to `notebooks/plots/`.

## Project Implementation (How it works)

The analysis is split into three tasks:

### Task 1 — News EDA (`notebooks/task1_eda.ipynb`)

- loads and cleans `news.csv`
- explores headline volume over time
- explores publishers and basic text-level stats

### Task 2 — Technical Indicators (`notebooks/task2_indicators.ipynb`)

- loads historical price data
- computes common indicators such as SMA, EMA, RSI, and MACD
- visualizes indicator time series

### Task 3 — Sentiment ↔ Returns Correlation (`notebooks/task3_correlation.ipynb`)

- scores each headline with VADER (compound score in [-1, 1])
- aggregates sentiment to a daily score (per stock/ticker)
- aligns the sentiment series with daily price returns
- computes correlation metrics (e.g., Pearson correlation)

## Data Contract (Expected columns)

This project assumes a lightweight schema so the notebooks can run consistently.

### `data/raw/news.csv`

Expected columns:

- `headline` — headline text
- `publisher` — publisher/source
- `date` — publish timestamp or date (parseable by pandas)
- `stock` — ticker/symbol associated with the headline

### `data/raw/AAPL_stock.csv`

Expected columns:

- `Date` — trading date
- `High`, `Low`, `Close` — price columns used by indicators
- `Adj Close` — used to compute returns

If your CSV uses different column names, update the notebook’s load/rename step accordingly.

## Repository Structure

- `data/raw/` — local datasets (gitignored)
- `notebooks/` — the three analysis notebooks
- `notebooks/plots/` — notebook output plots
- `scripts/` — helper scripts (optional)
- `src/` — reusable Python modules (recommended place for shared logic)
- `tests/` — unit tests

## Running Tests

```bash
pytest
```

## Troubleshooting

- **Jupyter imports fail**: ensure your Jupyter kernel uses the same `.venv` where you installed dependencies.
- **NLTK/TextBlob resources**: some workflows require extra corpora. If you see lookup errors, download required data inside a notebook:

  ```python
  import nltk
  nltk.download("punkt")
  nltk.download("stopwords")
  ```

- **TA-Lib on Windows**: `TA-Lib` can be the trickiest dependency. If installing from `requirements.txt` fails, try `pip install TA-Lib` directly (wheels are commonly available), or follow platform-specific TA-Lib install guidance.

## My Contributions (Documentation)

This update focuses on documentation clarity and reproducibility:

- rewrote this README with a clearer setup/run guide
- documented the expected input data schema (“data contract”)
- documented the notebook-by-notebook implementation so the pipeline is easier to understand and grade

