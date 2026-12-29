# Data Analytics Portfolio

End-to-end Data Analytics projects using **SQL, Python, Power BI and Generative AI** — from raw data and exploratory analysis to dashboards, churn scoring, and AI-assisted decision workflows.

## Skills & Tools

- **SQL** — funnel analysis, conversion and drop-off analysis, channel/course revenue aggregation
- **Python** — data generation, behavioral scoring, analytics pipelines (pandas, NumPy)
- **Power BI** — interactive dashboards, DAX measures, KPI reporting
- **Generative AI** — LLM-based triage with structured outputs and deterministic fallbacks (Gemini)
- **Analytics** — KPI design, funnel & revenue analysis, churn/risk scoring, revenue-at-risk prioritization

## Projects

### 1. [EdTech Sales Funnel & Revenue Analysis (SQL + Power BI)](./01_edtech_sales_funnel)

End-to-end sales funnel and revenue analytics on a 10,000-record lead dataset, combining SQL exploratory analysis with an interactive Power BI dashboard tracking lead volume, paid conversions, net revenue (INR), channel efficiency, and course/batch performance.

- **10,000** total leads · **1,018** paid enrollments · **10.18%** overall conversion
- **₹37,92,982** net paid revenue
- Includes the dataset (`edtech_funnel_leads.csv`), SQL queries (`funnel_analysis.sql`), the Power BI report (`sales_funnel_dashboard.pbix`), and a dashboard preview

### 2. [KYS Student Churn Triage & GenAI Copilot](./02_kys_churn_triage_genai_copilot)

Retention analytics and Generative AI triage workflow built on 5,000 synthetic Indian Defence EdTech student records across NDA, CDS, AFCAT, CAPF, Agniveer, CGCAT (AC), and Territorial Army.

- Behavioral churn scoring (0–100) with Low/Medium/High risk tiers and revenue-at-risk estimation
- Calling diagnostics: connect rate vs. meaningful connect (>2 min)
- GenAI barrier classification, recommended support actions, and P0/P1/P2 prioritization via Gemini (`gemini-2.5-flash`) with a deterministic rule-based fallback
- Cost-aware design: LLM calls filtered to high/medium-risk cohorts with validated JSON/action schemas

## Data Privacy Note

All records used in these projects are synthetic and anonymized, created to model real EdTech analytics workflows without using any proprietary or confidential employer data.

## Connect

- GitHub: [@thedatajourney](https://github.com/thedatajourney)
