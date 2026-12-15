# Quick-Commerce Dark-Store Inventory & Stockout Optimizer

![Python](https://img.shields.io/badge/Python-3.10+-blue) ![SQL](https://img.shields.io/badge/SQL-SQLite-orange) ![Operations](https://img.shields.io/badge/Domain-Quick%20Commerce-green) ![License](https://img.shields.io/badge/License-MIT-lightgrey)

An **inventory slotting and safety-stock optimization model** for 15 hyperlocal dark stores, flagging SKU-store pairs falling below lead-time-adjusted safety stock and quantifying margin at risk.

## Key Verified Findings
- **Coverage:** Evaluated **75 dark-store × SKU category pairs**.
- **Stockout Exposure:** **36 pairs (48.0%)** are below recommended safety stock, putting **₹107,182.20** of daily margin at risk.
- **Highest-Risk Category:** **Personal Care** accounts for the largest share of margin at risk.

## Visual Outputs
![Margin at Risk by SKU](assets/margin_at_risk_by_sku.png)
![Stock vs Demand Slotting](assets/stock_vs_demand_slotting.png)

## Quick Start
```bash
pip install -r requirements.txt
python src/run_analysis.py
```

---

## Author & Portfolio

**Yash Sharma** — Data Analyst · Business Analyst · MIS & BI Specialist  
📍 Rewari, Haryana, India  
📧 Email: [sharma609406@gmail.com](mailto:sharma609406@gmail.com)  
🌐 Portfolio: [sharma609406-cloud.github.io](https://sharma609406-cloud.github.io)  
💻 GitHub: [github.com/sharma609406-cloud](https://github.com/sharma609406-cloud)
