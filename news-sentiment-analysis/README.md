# News Sentiment Analysis

Financial markets often react to news. This project provides a Python data science workspace for collecting financial news text, scoring sentiment, and correlating sentiment signals with stock price movements.

## Project Goals

- Build a repeatable pipeline to ingest/prepare news text and market price data.
- Compute sentiment scores using common NLP approaches (VADER, TextBlob, NLTK).
- Explore relationships between sentiment and subsequent returns, volatility, and technical indicators.
- Support experimentation through notebooks and reusable source code.

## Repository Structure

- `.github/workflows/` — CI workflow to install dependencies and run unit tests.
- `data/raw/` — local datasets (ignored by git).
- `notebooks/` — Jupyter notebooks for EDA, technical indicators, and correlation analysis.
- `scripts/` — helper scripts.
- `src/` — reusable Python modules.
- `tests/` — unit tests.

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Running Tests

Run the unit test suite with:

```bash
pytest
```

## Notes

- Data in `data/` is intentionally excluded from version control.
- Notebooks are intended for exploratory work; keep reusable logic in `src/` and cover it with tests in `tests/`.
