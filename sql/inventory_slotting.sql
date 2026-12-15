-- SQLite Dark-Store Stockout Risk & Margin Exposure
SELECT
    sku_category,
    COUNT(*) AS store_sku_pairs,
    SUM(stockout_risk_flag) AS at_risk_pairs,
    ROUND(100.0 * SUM(stockout_risk_flag) / COUNT(*), 2) AS stockout_risk_pct,
    ROUND(SUM(projected_lost_margin_inr), 2) AS total_margin_at_risk_inr
FROM inventory
GROUP BY sku_category
ORDER BY total_margin_at_risk_inr DESC;
