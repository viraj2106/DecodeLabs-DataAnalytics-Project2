# Project 2: Exploratory Data Analysis (DecodeLabs - Data Analytics)

**Goal:** understand patterns, trends and outliers in an e-commerce orders dataset (1,200 rows).
**Input:** `cleaned_dataset.csv` (output of Project 1).

## Files
- `eda.py` - full analysis script (statistics, outliers, trends, correlation, charts)
- `eda_report.md` - executive summary: findings and recommendations
- `eda_summary_tables.txt` - all output tables
- `charts/` - 6 charts (distribution, product revenue, monthly trend, status, correlation, boxplot)

## Headline findings
- Order value is right-skewed (mean 1,054 vs median 824)
- Revenue down 13.1% in 2024 vs 2023; orders and average order value keep falling
- 41% of orders are cancelled or returned
- June is the only clear seasonal peak
- 8 high-value outliers (all Quantity = 5) are genuine orders, kept for investigation

## Run
`pip install pandas matplotlib seaborn` then `python eda.py`
