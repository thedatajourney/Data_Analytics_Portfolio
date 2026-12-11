# KYS Student Churn Triage & GenAI Copilot

An end-to-end retention analytics and Generative AI triage workflow built on **5,000 synthetic Indian Defence EdTech student records** across **NDA, CDS, AFCAT, CAPF, Agniveer, CGCAT (AC), and Territorial Army**.

> **Data Privacy & Ethics Note:** All student records, engagement metrics, calling logs, and feedback notes used in this repository are **100% synthetic and anonymized** to model EdTech retention workflows without using any proprietary or confidential employer data.

---

## Business Problem

After enrolling in a batch, students can disengage due to syllabus backlogs, unresolved doubts, batch or schedule clashes, consistency drops, or strategy/mentorship gaps. Reviewing calling and feedback notes manually does not scale when teams need to prioritise high-risk students and assign the right support intervention quickly.

This project solves that in two layers:
1. **Behavioral Churn Scoring & Calling Diagnostics (`kys_analytics.py`)**
2. **GenAI Barrier Triage, Action Mapping & Fallback (`genai_triage_engine.py`)**

---

## Folder & File Overview

* `generate_kys_data.py` — Generates 5,000 synthetic student records (`kys_synthetic_students.csv`) across 7 exams and 7 KYS engagement buckets.
* `kys_analytics.py` — Computes `churn_risk_score` (0–100), `risk_tier` (`Low`, `Medium`, `High`), `revenue_at_risk_inr`, exam-level risk summaries, and bucket-level call connect vs. `>2 min` meaningful connect metrics.
* `genai_triage_engine.py` — Classifies student barriers, recommends support actions, flags Category Manager escalations, and assigns priority (`P0`/`P1`/`P2`) via Gemini (`gemini-2.5-flash`) with a deterministic rule fallback.
* `README.md` — Project overview, architecture, and run instructions.

---

## Key Analytical & System Design Takeaways

* **Connect Rate vs. Meaningful Connect (`>2 min`):** A call connecting is only the first step; conversations lasting over two minutes are key to diagnosing real student blockers.
* **Risk & Revenue Prioritisation:** Combining engagement buckets, inactivity days, and attendance helps teams focus outreach where churn risk and revenue at risk are highest.
* **Resilient & Cost-Aware GenAI:** Filtering to high/medium-risk cohorts before LLM calls, enforcing valid JSON/action schemas, and keeping a fallback path make the pipeline reliable even without an active API key.

---

## How to Run

```bash
pip install pandas numpy google-genai
python generate_kys_data.py
python kys_analytics.py
python genai_triage_engine.py
