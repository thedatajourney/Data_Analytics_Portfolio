"""
HR Employee Attrition Analysis
Generates 5,000 synthetic employee records with realistic attrition
drivers (overtime, satisfaction, tenure, salary band, commute), then
reports segment attrition rates, a rule-based risk score for current
employees, and estimated replacement cost.
All data is synthetic (fixed seed). No real employee data.
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(11)
N = 5_000

department = rng.choice(["Sales", "Engineering", "Operations", "HR", "Finance"],
                        size=N, p=[0.30, 0.35, 0.20, 0.07, 0.08])
role = rng.choice(["Executive", "Senior Executive", "Manager", "Senior Manager"],
                  size=N, p=[0.45, 0.32, 0.17, 0.06])
tenure = np.clip(rng.gamma(2.2, 1.8, size=N), 0.1, 20).round(1)
salary = (rng.lognormal(np.log(700_000), 0.55, size=N)
          * np.where(role == "Manager", 1.7, 1.0)
          * np.where(role == "Senior Manager", 2.6, 1.0)).round(-3)
salary_band = pd.qcut(pd.Series(salary).rank(method="first"), 4,
                      labels=["Q1 (lowest)", "Q2", "Q3", "Q4 (highest)"])
overtime = rng.choice(["Yes", "No"], size=N, p=[0.28, 0.72])
satisfaction = rng.integers(1, 6, size=N)          # 1 = very low, 5 = very high
commute_km = np.clip(rng.gamma(2.0, 7.0, size=N), 1, 60).round(0)

# Attrition probability from interpretable drivers (logit)
logit = (-2.6
         + 0.85 * (overtime == "Yes")
         + 0.45 * (satisfaction <= 2)
         - 0.30 * (satisfaction >= 4)
         + 0.55 * (tenure < 2)
         - 0.35 * (tenure >= 6)
         + 0.40 * (np.asarray(salary_band) == "Q1 (lowest)")
         + 0.30 * (commute_km > 25)
         + 0.35 * (department == "Sales"))
p_attr = 1 / (1 + np.exp(-logit))
attrition = (rng.random(N) < p_attr).astype(int)

df = pd.DataFrame({
    "employee_id": range(1, N + 1), "department": department, "job_role": role,
    "tenure_years": tenure, "annual_salary_inr": salary,
    "salary_band": np.asarray(salary_band), "overtime": overtime,
    "satisfaction_score": satisfaction, "commute_km": commute_km,
    "attrition": attrition,
})
df["tenure_band"] = pd.cut(df["tenure_years"], [0, 2, 5, 10, 100],
                            labels=["0-2 yrs", "2-5 yrs", "5-10 yrs", "10+ yrs"])

print(f"Employees: {N:,} | Leavers: {attrition.sum():,} | "
      f"Overall attrition: {attrition.mean():.1%}")

def segment_table(col):
    t = df.groupby(col, observed=True)["attrition"].agg(
        employees="count", leavers="sum", attrition_pct=lambda s: round(100 * s.mean(), 1))
    print(f"\nAttrition by {col}:\n{t.to_string()}")
    return t

for col in ["department", "job_role", "tenure_band", "overtime",
            "salary_band", "satisfaction_score"]:
    segment_table(col)

# --- Replacement cost: 75% of annual salary per leaver ---
df["replacement_cost_inr"] = np.where(df["attrition"] == 1,
                                      0.75 * df["annual_salary_inr"], 0)
cost = df.groupby("department")["replacement_cost_inr"].sum().sort_values(ascending=False)
print(f"\nEstimated total replacement cost: INR {cost.sum():,.0f}")
print((cost / 1e7).round(2).rename("cost_inr_crore").to_string())

# --- Rule-based risk score for current employees ---
cur = df[df["attrition"] == 0].copy()
cur["risk_score"] = (
    25 * (cur["overtime"] == "Yes")
    + 20 * (cur["satisfaction_score"] <= 2)
    + 15 * (cur["tenure_years"] < 2)
    + 15 * (cur["salary_band"] == "Q1 (lowest)")
    + 10 * (cur["commute_km"] > 25)
    + 15 * (cur["department"] == "Sales")
)
cur["risk_tier"] = pd.cut(cur["risk_score"], [-1, 24, 49, 100],
                           labels=["Low", "Medium", "High"])
print("\nCurrent-employee risk cohorts:")
print(cur["risk_tier"].value_counts().to_string())
print("\nRecommended actions: High = manager 1:1 + retention plan; "
      "Medium = workload/satisfaction check-in; Low = standard engagement.")

df.to_csv("hr_employees.csv", index=False)
cur.sort_values("risk_score", ascending=False).to_csv("hr_attrition_risk.csv", index=False)
print("Wrote hr_employees.csv, hr_attrition_risk.csv")
