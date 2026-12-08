# EdTech Sales Funnel & Revenue Analysis (SQL + Power BI)

An end-to-end sales funnel and revenue analytics project on the `edtech_funnel_leads` dataset (10,000 lead records) combining **SQL** exploratory funnel analysis with an interactive **Power BI** dashboard to track lead volume, paid conversions, net revenue in INR (`₹`), channel efficiency, and course/batch performance.

## Dashboard Preview
![EdTech Sales Funnel Dashboard](sales_funnel_dashboard_preview.jpeg)

## Key Metrics & KPIs
- **Total Leads:** 10K (`lead_id` count)
- **Paid Users:** 1K (`Paid Users` DAX measure — 1,018 total paid enrollments)
- **Overall Conversion %:** 10.18% (`Overall Conversion %` DAX measure)
- **Net Paid Revenue:** ₹ 4M (`₹ 37,92,982` exact total formatted in INR `₹`)

## Project Files
- **`edtech_funnel_leads.csv`** — Funnel dataset containing 10,000 lead records across acquisition channels, courses, and batches.
- **`funnel_analysis.sql`** — SQL queries for funnel stage drop-offs, conversion rates, and channel/course revenue aggregation.
- **`sales_funnel_dashboard.pbix`** — Interactive Power BI report with custom DAX measures, KPI cards, channel column chart, and cross-filtering course/batch breakdown table.
- **`sales_funnel_dashboard_preview.jpg`** — High-resolution snapshot of the Power BI dashboard.
