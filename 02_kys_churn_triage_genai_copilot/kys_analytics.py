import pandas as pd


def score_and_analyze(input_csv: str = "kys_synthetic_students.csv") -> pd.DataFrame:
    df = pd.read_csv(input_csv)

    # 1. Behavioral Churn Risk Score (0 to 100)
    bucket_risk_map = {
        "Champions": 5,
        "Strong Retainers": 12,
        "Will Retain": 25,
        "Can Retain": 42,
        "On the Fence": 65,
        "Dropping Off": 82,
        "Dropped Off": 95,
    }

    base_score = df["engagement_bucket"].map(bucket_risk_map).fillna(50)
    inactivity_boost = (df["days_since_last_active"].clip(0, 30) / 30.0) * 15
    low_attendance_penalty = ((60 - df["attendance_pct"]).clip(lower=0) / 60.0) * 12

    df["churn_risk_score"] = (
        (base_score * 0.75 + inactivity_boost + low_attendance_penalty)
        .clip(0, 100)
        .round(1)
    )

    df["risk_tier"] = pd.cut(
        df["churn_risk_score"],
        bins=[-1, 35, 68, 100],
        labels=["Low", "Medium", "High"],
    )

    df["revenue_at_risk_inr"] = df.apply(
        lambda r: r["fee_paid_inr"] if r["risk_tier"] == "High" else 0, axis=1
    )

    # 2. Exam-wise High-Risk & Revenue-at-Risk Summary
    exam_summary = (
        df.groupby("exam", observed=False)
        .agg(
            total_students=("student_id", "count"),
            high_risk_students=("risk_tier", lambda s: (s == "High").sum()),
            revenue_at_risk_inr=("revenue_at_risk_inr", "sum"),
            avg_days_inactive=("days_since_last_active", "mean"),
        )
        .reset_index()
    )
    exam_summary["high_risk_share_pct"] = (
        (exam_summary["high_risk_students"] / exam_summary["total_students"]) * 100
    ).round(1)
    exam_summary["avg_days_inactive"] = exam_summary["avg_days_inactive"].round(1)
    exam_summary = exam_summary.sort_values("revenue_at_risk_inr", ascending=False)

    # 3. Bucket-wise Calling Efficiency Summary
    bucket_summary = (
        df.groupby("engagement_bucket", observed=False)
        .agg(
            students=("student_id", "count"),
            total_dialed=("calls_dialed", "sum"),
            connected=("call_connected", "sum"),
            gt_2min=("connected_gt_2min", "sum"),
            avg_risk_score=("churn_risk_score", "mean"),
        )
        .reset_index()
    )
    bucket_summary["connect_rate_pct"] = (
        (bucket_summary["connected"] / bucket_summary["total_dialed"].replace(0, pd.NA))
        * 100
    ).round(1)
    bucket_summary["gt_2min_of_connected_pct"] = (
        (bucket_summary["gt_2min"] / bucket_summary["connected"].replace(0, pd.NA))
        * 100
    ).round(1)
    bucket_summary["avg_risk_score"] = bucket_summary["avg_risk_score"].round(1)

    df.to_csv("kys_scored_students.csv", index=False)

    print("=== EXAM-WISE HIGH-RISK & REVENUE AT RISK ===")
    print(exam_summary.to_string(index=False))
    print("\n=== BUCKET-WISE CALLING & RISK SUMMARY ===")
    print(bucket_summary.to_string(index=False))
    print("\nSaved -> kys_scored_students.csv")
    return df


if __name__ == "__main__":
    scored_df = score_and_analyze()