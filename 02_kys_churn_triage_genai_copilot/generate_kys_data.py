import random
import numpy as np
import pandas as pd

SEED = 42
random.seed(SEED)
np.random.seed(SEED)

EXAMS = [
    "NDA",
    "CDS",
    "AFCAT",
    "CAPF",
    "Agniveer",
    "CGCAT (AC)",
    "Territorial Army",
]

BUCKETS = [
    "Champions",
    "Strong Retainers",
    "Will Retain",
    "Can Retain",
    "On the Fence",
    "Dropping Off",
    "Dropped Off",
]

BUCKET_WEIGHTS = [0.06, 0.10, 0.18, 0.20, 0.18, 0.16, 0.12]
BATCH_TYPES = ["Morning Live", "Evening Live", "Weekend Recorded+Live", "Target Crash"]

SCENARIOS = [
    (
        "Backlog",
        "Prep Meter - Backlog Killer",
        False,
        "Backlog kaafi badh gaya hai, live classes ke saath pace match nahi ho pa raha.",
    ),
    (
        "Doubt Solving",
        "Saarthi Doubt Support",
        False,
        "Practice aur mock test ke doubts clear nahi ho pa rahe hain, stuck feel ho raha hai.",
    ),
    (
        "Batch Timing / Fit",
        "Course Switch / Batch Alignment",
        True,
        "College ya job schedule ke saath batch timings clash kar rahi hain.",
    ),
    (
        "Consistency / Planner",
        "Tracker 360 - Study Planner",
        False,
        "Daily routine break ho raha hai aur weekly study targets poore nahi ho pa rahe.",
    ),
    (
        "Faculty / Content Fit",
        "1:1 Mentorship & Academic Guidance",
        True,
        "Exam strategy aur subject approach ko lekar guidance chahiye taaki restart kar sakoon.",
    ),
    (
        "Healthy / On Track",
        "No Intervention Needed (Monitor)",
        False,
        "Padhai aur practice normal chal rahi hai, bas revision plan aur strong karna hai.",
    ),
]


def generate_students(n: int = 5000) -> pd.DataFrame:
    rows = []
    for i in range(1, n + 1):
        student_id = f"DEF-{100000 + i}"
        exam = random.choice(EXAMS)
        bucket = np.random.choice(BUCKETS, p=BUCKET_WEIGHTS)
        batch_type = random.choice(BATCH_TYPES)

        if bucket in ("Champions", "Strong Retainers"):
            attendance_pct = round(np.clip(np.random.normal(85, 7), 62, 100), 1)
            watch_completion_pct = round(np.clip(np.random.normal(83, 9), 58, 100), 1)
            days_inactive = int(np.clip(np.random.poisson(2), 0, 6))
            dialed = int(np.random.choice([0, 1, 2], p=[0.65, 0.25, 0.10]))
            connected = 1 if dialed > 0 and random.random() < 0.65 else 0
            gt_2min = 1 if connected and random.random() < 0.72 else 0
            scenario = SCENARIOS[5]
        elif bucket in ("Will Retain", "Can Retain"):
            attendance_pct = round(np.clip(np.random.normal(66, 11), 35, 92), 1)
            watch_completion_pct = round(np.clip(np.random.normal(62, 13), 30, 90), 1)
            days_inactive = int(np.clip(np.random.poisson(6), 1, 16))
            dialed = int(np.random.choice([1, 2, 3], p=[0.40, 0.40, 0.20]))
            connected = 1 if random.random() < 0.58 else 0
            gt_2min = 1 if connected and random.random() < 0.52 else 0
            scenario = random.choice(SCENARIOS[:5])
        else:
            attendance_pct = round(np.clip(np.random.normal(33, 14), 5, 68), 1)
            watch_completion_pct = round(np.clip(np.random.normal(29, 15), 0, 65), 1)
            days_inactive = int(np.clip(np.random.normal(17, 7), 4, 42))
            dialed = int(np.random.choice([1, 2, 3, 4], p=[0.25, 0.35, 0.25, 0.15]))
            connected = 1 if random.random() < 0.45 else 0
            gt_2min = 1 if connected and random.random() < 0.36 else 0
            scenario = random.choice(SCENARIOS[:5])

        barrier, mapped_support, cm_escalation, note = scenario
        fee_paid_inr = int(np.random.choice([2499, 3499, 4499, 5499]))

        rows.append(
            {
                "student_id": student_id,
                "exam": exam,
                "batch_type": batch_type,
                "engagement_bucket": bucket,
                "attendance_pct": attendance_pct,
                "watch_completion_pct": watch_completion_pct,
                "days_since_last_active": days_inactive,
                "calls_dialed": dialed,
                "call_connected": connected,
                "connected_gt_2min": gt_2min,
                "fee_paid_inr": fee_paid_inr,
                "true_barrier": barrier,
                "mapped_support_action": mapped_support,
                "cm_escalation_flag": cm_escalation,
                "call_or_feedback_note": note,
            }
        )

    return pd.DataFrame(rows)


if __name__ == "__main__":
    df = generate_students()
    df.to_csv("kys_synthetic_students.csv", index=False)
    print(f"Generated {len(df)} records -> kys_synthetic_students.csv")