"""
E-Commerce Conversion Rate Analysis
CODTECH Internship - Data Science & Analytics

Analyzes session-level e-commerce data to understand the purchase funnel and
conversion rate by channel, device and month.
"""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # save charts without opening a window
import matplotlib.pyplot as plt

OUT = "outputs"
os.makedirs(OUT, exist_ok=True)

# 1. Load data
df = pd.read_csv("ecommerce_data.csv", parse_dates=["date"])
df["month"] = df["date"].dt.to_period("M").astype(str)
print("Sessions loaded:", len(df))

# 2. Overall funnel: visit -> product view -> cart -> checkout -> purchase
stages = ["viewed_product", "added_to_cart", "started_checkout", "purchased"]
labels = ["Product View", "Add to Cart", "Checkout", "Purchase"]
counts = [len(df)] + [int(df[s].sum()) for s in stages]
overall_cr = df["purchased"].mean() * 100
print(f"Overall conversion rate: {overall_cr:.2f}%")

# 3. Helper: summary table of conversion by any column
def summarize(col):
    g = df.groupby(col).agg(
        sessions=("session_id", "count"),
        cart_adds=("added_to_cart", "sum"),
        purchases=("purchased", "sum"),
        revenue=("order_value", "sum"),
    )
    g["conversion_rate_pct"] = (g["purchases"] / g["sessions"] * 100).round(2)
    g["cart_to_purchase_pct"] = (g["purchases"] / g["cart_adds"] * 100).round(2)
    g["avg_order_value"] = (g["revenue"] / g["purchases"]).round(2)
    return g.reset_index()

channel = summarize("channel").sort_values("conversion_rate_pct", ascending=False)
device = summarize("device").sort_values("conversion_rate_pct", ascending=False)
monthly = summarize("month").sort_values("month")

channel.to_csv(f"{OUT}/channel_summary.csv", index=False)
device.to_csv(f"{OUT}/device_summary.csv", index=False)
monthly.to_csv(f"{OUT}/monthly_summary.csv", index=False)

# 4. Charts
plt.figure(figsize=(8, 5))
plt.barh(["Sessions"] + labels, counts, color="#4C78A8")
plt.gca().invert_yaxis()
plt.title("Purchase Funnel")
plt.xlabel("Number of sessions")
plt.tight_layout(); plt.savefig(f"{OUT}/funnel_chart.png", dpi=150); plt.close()

plt.figure(figsize=(8, 5))
plt.bar(channel["channel"], channel["conversion_rate_pct"], color="#F58518")
plt.title("Conversion Rate by Channel")
plt.ylabel("Conversion rate (%)")
plt.xticks(rotation=25)
plt.tight_layout(); plt.savefig(f"{OUT}/conversion_by_channel.png", dpi=150); plt.close()

plt.figure(figsize=(6, 5))
plt.bar(device["device"], device["conversion_rate_pct"], color="#54A24B")
plt.title("Conversion Rate by Device")
plt.ylabel("Conversion rate (%)")
plt.tight_layout(); plt.savefig(f"{OUT}/conversion_by_device.png", dpi=150); plt.close()

plt.figure(figsize=(9, 5))
plt.plot(monthly["month"], monthly["conversion_rate_pct"], marker="o", color="#E45756")
plt.title("Monthly Conversion Rate Trend")
plt.ylabel("Conversion rate (%)")
plt.xticks(rotation=45)
plt.tight_layout(); plt.savefig(f"{OUT}/monthly_conversion_trend.png", dpi=150); plt.close()

# 5. Key insights
best_ch = channel.iloc[0]
best_dev = device.iloc[0]
peak = monthly.sort_values("conversion_rate_pct").iloc[-1]
print(f"Best channel : {best_ch['channel']} ({best_ch['conversion_rate_pct']}%)")
print(f"Best device  : {best_dev['device']} ({best_dev['conversion_rate_pct']}%)")
print(f"Peak month   : {peak['month']} ({peak['conversion_rate_pct']}%)")
print("Charts and summary CSVs saved in the 'outputs' folder.")
