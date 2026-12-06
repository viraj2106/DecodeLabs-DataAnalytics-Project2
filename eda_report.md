# Project 2: Exploratory Data Analysis (EDA) - Executive Summary

**Dataset:** 1,200 e-commerce orders, Jan 2023 to Jun 2025 (cleaned output of Project 1)
**Total gross revenue:** 1,264,762 | **Tools:** Python (pandas, matplotlib, seaborn)

## 1. Problem statement
What does the order data say about sales performance, order value, and order quality, and where should the business look first?

## 2. Methodology
Used the cleaned dataset from Project 1 (no nulls, no duplicates). Calculated count, mean, median and spread; checked distribution shape; flagged outliers with both IQR and Z-score; compared monthly, yearly and category trends; checked correlations between numeric columns.

## 3. Key findings

**Order value is right-skewed, so use the median.** Mean order = 1,054 but median = 824 (skew 0.89). A few big orders pull the average up, so the median is the fairer "typical order".

| Column | Count | Mean | Median | Min | Max |
|---|---|---|---|---|---|
| Quantity | 1200 | 2.95 | 3 | 1 | 5 |
| UnitPrice | 1200 | 356.41 | 364.21 | 11.39 | 699.93 |
| ItemsInCart | 1200 | 5.48 | 5 | 1 | 10 |
| TotalPrice | 1200 | 1053.97 | 823.62 | 11.39 | 3456.40 |

**Sales and order value are declining.**
- Revenue fell 13.1% from 2023 (552,643) to 2024 (480,236); orders fell from 510 to 459.
- Like-for-like Jan-Jun comparison (2025 has only 6 months): revenue 286.5k (2023), 257.1k (2024), 231.9k (2025), about 10% lower each year.
- Average order value also slipped: 1,084 (2023), 1,046 (2024), 1,004 (2025).

**41% of orders are cancelled or returned.** 497 of 1,200 orders (41.4%) were Cancelled or Returned, worth 519,674 or 41.1% of gross revenue. Only 19.2% are Delivered. Revenue figures above are gross, so real revenue is much lower.

**June is the only clear seasonal peak.** June had 45, 53 and 49 orders in 2023, 2024 and 2025, against about 40 in a typical month. June 2023-24 revenue (117,569) was about 37% above the average month. Other months are fairly flat.

**Outliers are genuine big orders, not errors.** IQR flagged 8 orders above 3,330 (all Quantity = 5 with high unit price; together 27,033 or 2.1% of revenue). Z-score flagged none. Quantity x UnitPrice checks out for all of them, so they are kept as real high-value orders to investigate, not deleted.

**Products are close, Phone trails.** Chair (195.6k), Printer (195.6k) and Laptop (192.1k) lead. Phone is lowest (151.7k, 156 orders, lowest typical order at 692 median), about 29% below Chair.

**Correlation (Pearson):** TotalPrice vs UnitPrice 0.72, vs Quantity 0.62, vs ItemsInCart 0.39. Quantity vs ItemsInCart 0.65. UnitPrice and Quantity are unrelated (0.01). Note TotalPrice is calculated as Quantity x UnitPrice, so its correlations with those two are mechanical, not a discovery. Correlation is a clue, not a verdict.

**Things that do NOT differ much:** Payment method, referral source, coupon code and order status are all split almost evenly (each category 13-26% of orders). Orders with no coupon average 1,043 vs 1,036 to 1,070 with coupons, so coupons show no visible lift in order value. Instagram brings the most revenue (275k) and Facebook the highest average order (1,098), but gaps are small.

## 4. Recommendations
1. Investigate the 41% cancel/return rate first. Even a small reduction protects more revenue than any new campaign.
2. Find out why orders and average order value are falling year on year (pricing, product mix, traffic).
3. Learn what drives the June peak and test repeating it in other months.
4. Review Phone pricing and promotion, since it has the lowest revenue and order value.
5. Review coupon strategy, since discounts show no impact on order value.

## 5. Data notes and limitations
- TotalPrice equals Quantity x UnitPrice exactly, so coupon discounts are not reflected in it.
- OrderStatus is evenly spread, which is unusual for real shop data. Confirm with the data owner how status is recorded.
- 2025 covers only Jan-Jun, so yearly totals are compared like-for-like.
- Findings describe patterns in this dataset and do not prove cause.

Charts are in `charts/`, all tables in `eda_summary_tables.txt`, code in `eda.py`.
