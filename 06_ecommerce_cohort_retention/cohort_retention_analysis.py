"""
E-commerce Cohort & Retention Analysis
Generates synthetic orders for 8,000 customers acquired over 12 months
(channel-dependent, decaying repeat-purchase probability), then builds
the monthly cohort retention matrix, channel-quality table, and
cumulative revenue per customer.
All data is synthetic (fixed seed). No real customer data.
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(23)
N_CUSTOMERS = 8_000
MONTHS = pd.period_range("2025-01", periods=12, freq="M")
CHANNELS = ["Organic", "Paid Search", "Social", "Email", "Referral"]
# Monthly repeat probability by channel (before decay) and AOV (INR)
repeat_p = {"Organic": 0.42, "Paid Search": 0.34, "Social": 0.26,
            "Email": 0.48, "Referral": 0.52}
aov = {"Organic": 1600, "Paid Search": 1500, "Social": 1100,
       "Email": 1800, "Referral": 2000}

rows, order_id = [], 1
for cust_id in range(1, N_CUSTOMERS + 1):
    cohort_idx = rng.integers(0, 12)                      # acquisition month
    channel = rng.choice(CHANNELS, p=[0.26, 0.30, 0.22, 0.12, 0.10])
    for age in range(0, 12 - cohort_idx):                 # months since first order
        if age == 0:
            active = True                                 # first order
        else:
            p = repeat_p[channel] * (0.82 ** (age - 1))   # decay over time
            active = rng.random() < p
        if active:
            month = MONTHS[cohort_idx + age]
            rows.append({
                "order_id": order_id, "customer_id": cust_id,
                "cohort_month": str(MONTHS[cohort_idx]),
                "order_month": str(month), "cohort_age": age,
                "channel": channel,
                "amount_inr": round(float(rng.lognormal(np.log(aov[channel]), 0.5)), 2),
            })
            order_id += 1

orders = pd.DataFrame(rows)
cohort_sizes = orders[orders["cohort_age"] == 0].groupby("cohort_month")["customer_id"].nunique()

# --- Retention matrix (% of cohort active at each age) ---
active = (orders.groupby(["cohort_month", "cohort_age"])["customer_id"]
          .nunique().unstack(fill_value=0))
retention = (active.div(cohort_sizes, axis=0) * 100).round(1)
print("Cohort sizes:")
print(cohort_sizes.to_string())
print("\nRetention matrix (% of cohort active):")
print(retention.to_string())
for age in [1, 3, 6]:
    col = retention[age].replace(0, np.nan) if age in retention else pd.Series(dtype=float)
    print(f"Average Month-{age} retention: {col.mean():.1f}%")

# --- Channel quality ---
cust = orders.groupby("customer_id").agg(
    channel=("channel", "first"), orders_n=("order_id", "count"),
    revenue=("amount_inr", "sum"), max_age=("cohort_age", "max")).reset_index()
channel_q = cust.groupby("channel").agg(
    customers=("customer_id", "count"),
    repeat_rate_pct=("orders_n", lambda s: round(100 * (s > 1).mean(), 1)),
    avg_orders=("orders_n", lambda s: round(s.mean(), 2)),
    revenue_per_customer_inr=("revenue", lambda s: round(s.mean(), 0)),
).sort_values("repeat_rate_pct", ascending=False)
print("\nChannel quality:")
print(channel_q.to_string())

# --- Cumulative revenue per acquired customer by cohort age ---
rev = (orders.groupby("cohort_age")["amount_inr"].sum() / N_CUSTOMERS).round(0)
print("\nCumulative revenue per acquired customer (INR) by cohort age:")
print(rev.cumsum().to_string())

orders.to_csv("ecommerce_orders.csv", index=False)
retention.to_csv("cohort_retention_matrix.csv")
print("Wrote ecommerce_orders.csv, cohort_retention_matrix.csv")
