import os
import numpy as np
import pandas as pd

def generate_qcom_data(seed=606):
    rng = np.random.default_rng(seed)
    stores = [f"DARK-{10+i}" for i in range(15)]
    skus = ["Dairy & Eggs", "Fresh Produce", "Snacks & Beverages", "Personal Care", "Staples"]
    rows = []
    for st in stores:
        for sku in skus:
            avg_daily_demand = rng.uniform(35, 190)
            lead_time_days = rng.uniform(0.8, 2.5)
            current_stock = max(0, rng.normal(avg_daily_demand * 2.1, avg_daily_demand * 0.7))
            unit_margin_inr = {"Dairy & Eggs": 18, "Fresh Produce": 24, "Snacks & Beverages": 22, "Personal Care": 48, "Staples": 31}[sku]
            safety_stock = avg_daily_demand * lead_time_days * 1.25
            stockout_risk = 1 if current_stock < safety_stock else 0
            lost_units = max(0, round(safety_stock - current_stock, 1)) if stockout_risk else 0.0
            rows.append({
                "dark_store_id": st,
                "sku_category": sku,
                "avg_daily_demand_units": round(avg_daily_demand, 1),
                "lead_time_days": round(lead_time_days, 2),
                "current_stock_units": round(current_stock, 1),
                "recommended_safety_stock": round(safety_stock, 1),
                "unit_margin_inr": unit_margin_inr,
                "stockout_risk_flag": stockout_risk,
                "projected_lost_margin_inr": round(lost_units * unit_margin_inr, 2)
            })
    df = pd.DataFrame(rows)
    os.makedirs("data", exist_ok=True)
    df.to_csv("data/dark_store_inventory.csv", index=False)
    return df

if __name__ == "__main__":
    df = generate_qcom_data()
    print(f"Generated {len(df)} dark-store SKU inventory rows.")
