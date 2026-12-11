import json
import os
import pandas as pd

SUPPORTED_ACTIONS = [
    "Prep Meter - Backlog Killer",
    "Saarthi Doubt Support",
    "Course Switch / Batch Alignment",
    "Tracker 360 - Study Planner",
    "1:1 Mentorship & Academic Guidance",
    "No Intervention Needed (Monitor)",
]


def _get_gemini_api_key() -> str | None:
    key = os.getenv("GEMINI_API_KEY")
    if key:
        return key
    try:
        from google.colab import userdata

        return userdata.get("GEMINI_API_KEY")
    except Exception:
        return None


def fallback_triage(note: str, risk_tier: str) -> dict:
    text = (note or "").lower()
    if "backlog" in text or "pace" in text:
        barrier, action, escalate = "Backlog", "Prep Meter - Backlog Killer", False
    elif "doubt" in text or "stuck" in text or "mock" in text:
        barrier, action, escalate = "Doubt Solving", "Saarthi Doubt Support", False
    elif "timing" in text or "clash" in text or "job" in text or "college" in text:
        barrier, action, escalate = "Batch Timing / Fit", "Course Switch / Batch Alignment", True
    elif "routine" in text or "schedule" in text or "target" in text:
        barrier, action, escalate = "Consistency / Planner", "Tracker 360 - Study Planner", False
    elif "strategy" in text or "guidance" in text or "approach" in text:
        barrier, action, escalate = "Faculty / Content Fit", "1:1 Mentorship & Academic Guidance", True
    else:
        barrier, action, escalate = "Healthy / On Track", "No Intervention Needed (Monitor)", False

    priority = (
        "P0"
        if (risk_tier == "High" or escalate)
        else ("P1" if risk_tier == "Medium" else "P2")
    )
    return {
        "diagnosed_barrier": barrier,
        "recommended_action": action,
        "cm_escalation_needed": escalate,
        "triage_priority": priority,
        "triage_source": "rule_fallback",
    }


def genai_triage_note(note: str, risk_tier: str, exam: str, bucket: str) -> dict:
    api_key = _get_gemini_api_key()
    if not api_key:
        return fallback_triage(note, risk_tier)

    try:
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=api_key)
        prompt = f"""
You are a KYS (Know Your Students) retention analyst for an Indian Defence exam EdTech category.
Analyze the student note and return ONLY valid JSON with keys:
- diagnosed_barrier: one of ["Backlog", "Doubt Solving", "Batch Timing / Fit", "Consistency / Planner", "Faculty / Content Fit", "Healthy / On Track"]
- recommended_action: one of {SUPPORTED_ACTIONS}
- cm_escalation_needed: boolean (true only if batch/schedule/mentorship/category escalation is needed)
- triage_priority: one of ["P0", "P1", "P2"]

Context -> Exam: {exam}, Bucket: {bucket}, Risk Tier: {risk_tier}
Student Note: "{note}"
"""
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.0,
                response_mime_type="application/json",
            ),
        )
        parsed = json.loads(response.text)
        if parsed.get("recommended_action") not in SUPPORTED_ACTIONS:
            return fallback_triage(note, risk_tier)
        parsed["triage_source"] = "gemini-2.5-flash"
        return parsed
    except Exception:
        return fallback_triage(note, risk_tier)


def run_triage_sample(
    input_csv: str = "kys_scored_students.csv", limit: int = 30
) -> pd.DataFrame:
    df = pd.read_csv(input_csv)
    target_df = (
        df[df["risk_tier"].isin(["High", "Medium"])]
        .sort_values("churn_risk_score", ascending=False)
        .head(limit)
        .copy()
    )

    results = [
        genai_triage_note(
            note=row["call_or_feedback_note"],
            risk_tier=str(row["risk_tier"]),
            exam=str(row["exam"]),
            bucket=str(row["engagement_bucket"]),
        )
        for _, row in target_df.iterrows()
    ]

    res_df = pd.DataFrame(results)
    cols = [
        "student_id",
        "exam",
        "engagement_bucket",
        "risk_tier",
        "fee_paid_inr",
        "call_or_feedback_note",
    ]
    out = pd.concat([target_df[cols].reset_index(drop=True), res_df], axis=1)
    out.to_csv("kys_genai_triaged_sample.csv", index=False)

    print(f"Triaged {len(out)} high-priority students -> kys_genai_triaged_sample.csv")
    print(
        out[
            [
                "student_id",
                "exam",
                "risk_tier",
                "diagnosed_barrier",
                "recommended_action",
                "cm_escalation_needed",
                "triage_source",
            ]
        ]
        .head(10)
        .to_string(index=False)
    )
    return out


if __name__ == "__main__":
    triaged_df = run_triage_sample()