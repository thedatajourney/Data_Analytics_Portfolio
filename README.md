# Data Analytics Portfolio

End-to-end Data Analytics projects using **SQL, Python, Power BI and Generative AI** — from raw data and exploratory analysis to dashboards, churn scoring, experimentation, and AI-assisted decision workflows.

## Skills & Tools

- **SQL** — funnel analysis, RFM scoring with `NTILE`, cohort retention, segment aggregation (CTEs, window functions)
- **Python** — data generation, behavioral/risk scoring, statistical testing, analytics pipelines (pandas, NumPy, SciPy)
- **Power BI** — interactive dashboards, DAX measures, KPI reporting
- **Generative AI** — LLM-based triage with structured outputs and deterministic fallbacks (Gemini)
- **Analytics** — KPI design, funnel & revenue analysis, churn/risk scoring, A/B testing, cohort retention, customer segmentation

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

### 3. [Retail Customer Segmentation — RFM Analysis (Python + SQL)](./03_retail_rfm_segmentation)

RFM (Recency, Frequency, Monetary) segmentation of 3,000 synthetic retail customers over 24 months: quintile scoring, 11 named segments (Champions to Lost), revenue share per segment, and a recommended marketing action for each. Includes `rfm_segmentation.py` and equivalent SQL with CTEs + `NTILE`.

### 4. [Marketing Campaign A/B Test Analysis (Python + SQL)](./04_marketing_ab_test)

Statistical evaluation of a landing-page experiment on 40,000 synthetic users: sample-ratio mismatch check, two-proportion z-test, 95% confidence interval for lift, channel/device segment breakdowns, revenue-per-visitor impact, and a ship/don't-ship decision summary.

### 5. [HR Employee Attrition Analysis (Python + SQL)](./05_hr_attrition_analysis)

People analytics on 5,000 synthetic employee records: attrition rates by department, role, tenure, overtime, salary band, and satisfaction; a transparent rule-based risk score for current employees; and estimated replacement cost by department.

### 6. [E-commerce Cohort & Retention Analysis (Python + SQL)](./06_ecommerce_cohort_retention)

Monthly cohort retention for 8,000 synthetic e-commerce customers acquired over 12 months: cohort retention matrix, Month-1/3/6 retention, acquisition-channel quality (repeat rate, revenue per customer), and cumulative revenue per customer by cohort age.

## Data Privacy Note

All records used in these projects are synthetic and anonymized, created to model real analytics workflows without using any proprietary or confidential employer data.

## Connect

- GitHub: [@thedatajourney](https://github.com/thedatajourney)
