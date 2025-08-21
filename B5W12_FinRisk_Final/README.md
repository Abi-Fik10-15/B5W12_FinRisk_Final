
# B5W12 — Final Submission: Financial Risk & Performance Analysis

This repository contains the **final version** of the project improving last week's submission. It includes:
- Data loading & preprocessing
- Exploratory Data Analysis (EDA)
- Core risk metrics: Sharpe Ratio, VaR, Expected Shortfall
- Clear code organization, tests, and visuals

## Project Structure
```
src/            # Modules for data loading, preprocessing, EDA, and metrics
notebooks/      # Walkthrough notebook
data/           # Raw and processed datasets
reports/figures # Plots
scripts/        # Run pipeline end-to-end
tests/          # Unit tests for metrics
```
## Quickstart
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Run pipeline for AAPL data
python scripts/run_pipeline.py --symbol AAPL --start 2020-01-01 --end 2025-08-16
```

Outputs:
- `data/processed/summary.csv`
- `data/processed/metrics.csv`
- Figures in `reports/figures/`
