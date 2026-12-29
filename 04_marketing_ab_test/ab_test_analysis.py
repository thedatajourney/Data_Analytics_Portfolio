"""
Marketing Campaign A/B Test Analysis
Generates a synthetic landing-page experiment (40,000 users, 50/50 split,
built-in treatment effect), then runs an SRM check, a two-proportion
z-test, confidence intervals, segment breakdowns, and revenue impact.
All data is synthetic (fixed seed). No real user data.
"""
import numpy as np
import pandas as pd
from scipy import stats

rng = np.random.default_rng(7)
N = 40_000

group = rng.choice(["A_control", "B_treatment"], size=N, p=[0.5, 0.5])
channel = rng.choice(["Paid Search", "Social", "Email", "Organic"], size=N,
                     p=[0.35, 0.30, 0.15, 0.20])
device = rng.choice(["Mobile", "Desktop", "Tablet"], size=N, p=[0.62, 0.33, 0.05])

# True conversion: base by channel, treatment lift +18% relative
base = {"Paid Search": 0.085, "Social": 0.055, "Email": 0.120, "Organic": 0.070}
p_conv = np.array([base[c] for c in channel])
p_conv = np.where(group == "B_treatment", p_conv * 1.18, p_conv)
p_conv = np.where(device == "Mobile", p_conv * 0.92, p_conv)
converted = (rng.random(N) < p_conv).astype(int)
revenue = np.where(converted == 1,
                   rng.lognormal(np.log(2200), 0.6, size=N).round(2), 0.0)

df = pd.DataFrame({"user_id": range(1, N + 1), "group": group,
                   "channel": channel, "device": device,
                   "converted": converted, "revenue_inr": revenue})

# --- 1) Sample-ratio mismatch check (expected 50/50) ---
counts = df["group"].value_counts().sort_index()
chi2, srm_p = stats.chisquare(counts.values)
print(f"Group sizes: {counts.to_dict()} | SRM chi2={chi2:.3f}, p={srm_p:.4f} "
      f"({'OK' if srm_p > 0.01 else 'SRM DETECTED - investigate assignment'})")

# --- 2) Two-proportion z-test ---
g = df.groupby("group")["converted"].agg(["count", "sum", "mean"])
n_a, x_a, p_a = g.loc["A_control"]
n_b, x_b, p_b = g.loc["B_treatment"]
p_pool = (x_a + x_b) / (n_a + n_b)
se_pool = np.sqrt(p_pool * (1 - p_pool) * (1 / n_a + 1 / n_b))
z = (p_b - p_a) / se_pool
p_value = 2 * (1 - stats.norm.cdf(abs(z)))
se_diff = np.sqrt(p_a * (1 - p_a) / n_a + p_b * (1 - p_b) / n_b)
lift = p_b - p_a
ci_low, ci_high = lift - 1.96 * se_diff, lift + 1.96 * se_diff

print(f"\nControl   A: n={int(n_a):,} conversions={int(x_a):,} rate={p_a:.4%}")
print(f"Treatment B: n={int(n_b):,} conversions={int(x_b):,} rate={p_b:.4%}")
print(f"Absolute lift: {lift * 100:+.2f} pp | Relative lift: {lift / p_a:+.1%}")
print(f"z={z:.3f}, p-value={p_value:.4g} | 95% CI for lift: "
      f"[{ci_low * 100:+.2f} pp, {ci_high * 100:+.2f} pp]")

# --- 3) Segment breakdowns ---
for dim in ["channel", "device"]:
    seg = (df.groupby([dim, "group"])["converted"].mean().unstack() * 100).round(2)
    seg["lift_pp"] = (seg["B_treatment"] - seg["A_control"]).round(2)
    print(f"\nConversion % by {dim}:\n{seg.to_string()}")

# --- 4) Revenue impact ---
rev = df.groupby("group")["revenue_inr"].agg(["sum", "mean"])
rpv_a, rpv_b = rev.loc["A_control", "mean"], rev.loc["B_treatment", "mean"]
print(f"\nRevenue per visitor: A=INR {rpv_a:,.2f} | B=INR {rpv_b:,.2f} "
      f"({rpv_b - rpv_a:+,.2f})")
print(f"Projected extra revenue per 10,000 visitors at full rollout: "
      f"INR {(rpv_b - rpv_a) * 10_000:,.0f}")

# --- 5) Decision ---
if p_value < 0.05 and lift > 0:
    print("\nDECISION: Ship Treatment B - significant positive lift.")
elif p_value < 0.05:
    print("\nDECISION: Do not ship - Treatment B significantly hurts conversion.")
else:
    print("\nDECISION: Inconclusive - no significant difference; run longer or iterate.")

df.to_csv("ab_test_users.csv", index=False)
print("Wrote ab_test_users.csv")
