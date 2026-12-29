"""
Retail Customer Segmentation - RFM Analysis
Generates synthetic retail transactions (3,000 customers, 24 months),
computes Recency/Frequency/Monetary quintile scores, maps customers to
segments, and prints a revenue summary with recommended actions.
All data is synthetic (fixed seed). No real customer data.
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
N_CUSTOMERS = 3_000
START = pd.Timestamp("2024-01-01")
END = pd.Timestamp("2025-12-31")

archetypes = rng.choice(
    ["champion", "loyal", "occasional", "dormant"],
    size=N_CUSTOMERS, p=[0.10, 0.30, 0.40, 0.20],
)
orders_lambda = {"champion": 18, "loyal": 10, "occasional": 4, "dormant": 5}
aov_mean = {"champion": 4500, "loyal": 3000, "occasional": 1800, "dormant": 2500}

rows, order_id = [], 1
for cust_id, arch in enumerate(archetypes, start=1):
    n_orders = max(1, rng.poisson(orders_lambda[arch]))
    for _ in range(n_orders):
        if arch == "dormant":
            day = rng.integers(0, 400)
        elif arch == "champion":
            day = rng.integers(300, 731)
        else:
            day = rng.integers(0, 731)
        rows.append({
            "order_id": order_id,
            "customer_id": cust_id,
            "order_date": START + pd.Timedelta(days=int(day)),
            "amount_inr": round(float(rng.lognormal(np.log(aov_mean[arch]), 0.55)), 2),
            "channel": rng.choice(["Online", "Store", "App"], p=[0.45, 0.35, 0.20]),
        })
        order_id += 1

tx = pd.DataFrame(rows).sort_values("order_date")
snapshot = END + pd.Timedelta(days=1)

rfm = tx.groupby("customer_id").agg(
    recency_days=("order_date", lambda s: (snapshot - s.max()).days),
    frequency=("order_id", "count"),
    monetary_inr=("amount_inr", "sum"),
).reset_index()

rfm["r_score"] = pd.qcut(rfm["recency_days"].rank(method="first"), 5, labels=[5, 4, 3, 2, 1]).astype(int)
rfm["f_score"] = pd.qcut(rfm["frequency"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
rfm["m_score"] = pd.qcut(rfm["monetary_inr"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
rfm["rfm_score"] = rfm["r_score"].astype(str) + rfm["f_score"].astype(str) + rfm["m_score"].astype(str)

def segment(r, f):
    if r >= 4 and f >= 4: return "Champions"
    if r >= 3 and f >= 3: return "Loyal Customers"
    if r >= 4 and f >= 2: return "Potential Loyalists"
    if r == 5 and f == 1: return "New Customers"
    if r >= 3 and f == 1: return "Promising"
    if r == 3 and f == 2: return "Need Attention"
    if r == 2 and f >= 4: return "Can't Lose Them"
    if r == 2 and f >= 2: return "At Risk"
    if r == 2: return "About to Sleep"
    if r == 1 and f >= 3: return "At Risk"
    if r == 1 and f == 2: return "Hibernating"
    return "Lost"

rfm["segment"] = [segment(r, f) for r, f in zip(rfm["r_score"], rfm["f_score"])]

actions = {
    "Champions": "Reward loyalty; early access to new launches",
    "Loyal Customers": "Upsell and cross-sell; loyalty program",
    "Potential Loyalists": "Membership offers to increase frequency",
    "New Customers": "Onboarding journey; second-purchase incentive",
    "Promising": "Brand awareness; limited-time offers",
    "Need Attention": "Reactivate with personalized recommendations",
    "About to Sleep": "Reactivation campaign before churn",
    "At Risk": "Win-back offers; feedback survey",
    "Can't Lose Them": "Personal outreach; high-value win-back",
    "Hibernating": "Low-cost reactivation; avoid heavy discounts",
    "Lost": "Exclude from paid campaigns",
}

summary = rfm.groupby("segment").agg(
    customers=("customer_id", "count"),
    revenue_inr=("monetary_inr", "sum"),
    avg_recency_days=("recency_days", "mean"),
    avg_frequency=("frequency", "mean"),
    avg_monetary_inr=("monetary_inr", "mean"),
).round(1)
summary["customer_pct"] = (summary["customers"] / len(rfm) * 100).round(1)
summary["revenue_pct"] = (summary["revenue_inr"] / rfm["monetary_inr"].sum() * 100).round(1)
summary["recommended_action"] = summary.index.map(actions)
summary = summary.sort_values("revenue_inr", ascending=False)

print(f"Transactions: {len(tx):,} | Customers: {len(rfm):,} | Total revenue: INR {rfm['monetary_inr'].sum():,.0f}")
print(summary.to_string())

tx.to_csv("retail_transactions.csv", index=False)
rfm.to_csv("rfm_segments.csv", index=False)
summary.to_csv("rfm_segment_summary.csv")
print("Wrote retail_transactions.csv, rfm_segments.csv, rfm_segment_summary.csv")
