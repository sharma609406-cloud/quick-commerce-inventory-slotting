import os, json, sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from generate_data import generate_qcom_data

os.makedirs("assets", exist_ok=True)
os.makedirs("output", exist_ok=True)

df = generate_qcom_data()
conn = sqlite3.connect(":memory:")
df.to_sql("inventory", conn, index=False, if_exists="replace")

cat_df = pd.read_sql_query("""
SELECT
    sku_category,
    COUNT(*) AS store_sku_pairs,
    SUM(stockout_risk_flag) AS at_risk_pairs,
    ROUND(100.0 * SUM(stockout_risk_flag) / COUNT(*), 2) AS stockout_risk_pct,
    ROUND(SUM(projected_lost_margin_inr), 2) AS total_margin_at_risk_inr
FROM inventory
GROUP BY sku_category
ORDER BY total_margin_at_risk_inr DESC;
""", conn)
cat_df.to_csv("output/sku_stockout_risk.csv", index=False)

sns.set_theme(style="whitegrid")
plt.figure(figsize=(9, 5))
sns.barplot(data=cat_df, x="sku_category", y="total_margin_at_risk_inr", palette="magma")
plt.title("Projected Margin at Risk from Stockouts by SKU Category (INR)", fontsize=12, fontweight="bold")
plt.xlabel("SKU Category")
plt.ylabel("Margin at Risk (INR)")
plt.xticks(rotation=18)
plt.tight_layout()
plt.savefig("assets/margin_at_risk_by_sku.png", dpi=150)
plt.close()

plt.figure(figsize=(9, 5))
sns.scatterplot(data=df, x="avg_daily_demand_units", y="current_stock_units", hue="stockout_risk_flag", palette={0: "#16a34a", 1: "#dc2626"})
plt.title("Current Stock vs. Daily Demand (Red = Below Safety Stock)", fontsize=12, fontweight="bold")
plt.xlabel("Avg Daily Demand (Units)")
plt.ylabel("Current Stock (Units)")
plt.tight_layout()
plt.savefig("assets/stock_vs_demand_slotting.png", dpi=150)
plt.close()

summary = {
    "total_store_sku_pairs": int(len(df)),
    "at_risk_pairs": int(df["stockout_risk_flag"].sum()),
    "overall_stockout_risk_pct": round(float(df["stockout_risk_flag"].mean() * 100), 2),
    "total_margin_at_risk_inr": round(float(df["projected_lost_margin_inr"].sum()), 2),
    "highest_risk_category": str(cat_df.iloc[0]["sku_category"])
}
with open("output/qcom_summary.json", "w") as f:
    json.dump(summary, f, indent=2)
print("QCOM_SUMMARY:", json.dumps(summary))
