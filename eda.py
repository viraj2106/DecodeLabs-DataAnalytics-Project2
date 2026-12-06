"""
DecodeLabs - Data Analytics - Project 2: Exploratory Data Analysis (EDA)
Input : cleaned_dataset.csv (output of Project 1)
Run   : python eda.py   (needs pandas, matplotlib, seaborn)
Output: charts/*.png, eda_summary_tables.txt
"""
import os
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, seaborn as sns

os.makedirs("charts", exist_ok=True)  # create charts folder if missing
sns.set_theme(style="whitegrid")
df = pd.read_csv("cleaned_dataset.csv", parse_dates=["Date"])
out = open("eda_summary_tables.txt", "w")
def say(title, obj):
    print(f"\n=== {title} ===\n{obj}"); out.write(f"\n=== {title} ===\n{obj}\n")

# 1. Basic statistics ------------------------------------------------------
num = ["Quantity", "UnitPrice", "ItemsInCart", "TotalPrice"]
stats = df[num].agg(["count", "mean", "median", "std", "min", "max"]).T.round(2)
stats["skew"] = df[num].skew().round(2)
say("Basic statistics (count, mean, median)", stats)
say("Five-number summary of TotalPrice", df["TotalPrice"].describe().round(2))

# 2. Categorical counts ----------------------------------------------------
for c in ["Product", "OrderStatus", "PaymentMethod", "ReferralSource", "CouponCode"]:
    say(f"Count by {c}", df[c].value_counts().to_frame("orders").assign(pct=lambda x: (x.orders/len(df)*100).round(1)))

# 3. Revenue by group ------------------------------------------------------
prod = df.groupby("Product").agg(orders=("OrderID","count"), revenue=("TotalPrice","sum"),
        avg_order=("TotalPrice","mean"), median_order=("TotalPrice","median"), units=("Quantity","sum")).round(2).sort_values("revenue", ascending=False)
say("Revenue by Product", prod)
status = df.groupby("OrderStatus").agg(orders=("OrderID","count"), revenue=("TotalPrice","sum")).round(2)
status["pct_of_revenue"] = (status.revenue/status.revenue.sum()*100).round(1)
say("Revenue by OrderStatus", status)
say("Revenue by ReferralSource", df.groupby("ReferralSource")["TotalPrice"].agg(["count","sum","mean"]).round(2).sort_values("sum", ascending=False))
say("Revenue by CouponCode", df.groupby("CouponCode")["TotalPrice"].agg(["count","sum","mean"]).round(2))

# 4. Trends ----------------------------------------------------------------
df["YearMonth"] = df["Date"].dt.to_period("M")
monthly = df.groupby("YearMonth")["TotalPrice"].agg(["count","sum"]).round(2)
yearly = df.groupby(df["Date"].dt.year)["TotalPrice"].agg(["count","sum","mean"]).round(2)
say("Yearly trend (2025 = Jan-Jun only)", yearly)
df["Month"] = df["Date"].dt.month
# NOTE: Jul-Dec exist in only 2 years, Jan-Jun in 3 years, so divide by years present per month
yrs_present = df.groupby("Month")["Date"].apply(lambda s: s.dt.year.nunique())
say("Average orders per calendar month (seasonality)", df.groupby("Month")["OrderID"].count().div(yrs_present).round(1))
say("June orders by year", df[df.Month == 6].groupby(df.Date.dt.year)["OrderID"].count())
fy = df[df.Date.dt.year < 2025]  # full years only
say("Revenue by month, 2023-2024 combined", fy.groupby("Month")["TotalPrice"].sum().round(0))

# 5. Outliers: IQR and Z-score ---------------------------------------------
rows = []
for c in num:
    q1, q3 = df[c].quantile([.25, .75]); iqr = q3 - q1
    lo, hi = q1 - 1.5*iqr, q3 + 1.5*iqr
    z = (df[c] - df[c].mean()) / df[c].std()
    rows.append([c, round(lo,2), round(hi,2), int(((df[c]<lo)|(df[c]>hi)).sum()), int((z.abs()>3).sum())])
say("Outliers", pd.DataFrame(rows, columns=["column","IQR_lower","IQR_upper","IQR_outliers","Zscore>3_outliers"]))
say("Top 5 largest orders", df.nlargest(5, "TotalPrice")[["OrderID","Product","Quantity","UnitPrice","TotalPrice","OrderStatus"]])

# 6. Correlation -----------------------------------------------------------
corr = df[num].corr().round(2)
say("Correlation matrix (Pearson)", corr)

# 7. Charts ----------------------------------------------------------------
def save(name): plt.tight_layout(); plt.savefig(f"charts/{name}.png", dpi=130); plt.close()

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
sns.histplot(df["TotalPrice"], bins=30, ax=ax[0], color="#2a9d8f")
ax[0].axvline(df.TotalPrice.mean(), color="red", ls="--", label=f"Mean {df.TotalPrice.mean():.0f}")
ax[0].axvline(df.TotalPrice.median(), color="black", ls="--", label=f"Median {df.TotalPrice.median():.0f}")
ax[0].set_title("TotalPrice is right-skewed: mean > median"); ax[0].legend()
sns.boxplot(x=df["TotalPrice"], ax=ax[1], color="#2a9d8f"); ax[1].set_title("TotalPrice boxplot")
save("01_totalprice_distribution")

fig, ax = plt.subplots(figsize=(7, 4))
p = prod.revenue.sort_values()
ax.barh(p.index, p.values, color=["#e76f51" if i == p.index[-1] else "#9aa5b1" for i in p.index])
ax.set_title(f"{prod.index[0]} leads revenue"); ax.set_xlabel("Total revenue")
save("02_revenue_by_product")

fig, ax = plt.subplots(figsize=(11, 4))
monthly["sum"].plot(ax=ax, color="#264653", marker="o", ms=3)
ax.set_title("Monthly revenue, Jan 2023 - Jun 2025"); ax.set_ylabel("Revenue"); ax.set_xlabel("")
save("03_monthly_revenue_trend")

fig, ax = plt.subplots(figsize=(6, 4))
status.revenue.sort_values().plot.barh(ax=ax, color="#2a9d8f")
ax.set_title("Revenue by order status"); ax.set_xlabel("Revenue")
save("04_revenue_by_status")

fig, ax = plt.subplots(figsize=(6, 4.5))
sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1, ax=ax)
ax.set_title("Correlation heatmap")
save("05_correlation_heatmap")

fig, ax = plt.subplots(figsize=(8, 4))
sns.boxplot(data=df, x="Product", y="TotalPrice", ax=ax, color="#8ecae6"); ax.set_title("Order value by product")
save("06_boxplot_by_product")
out.close()
