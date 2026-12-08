USE edtech_project;

SELECT COUNT(*) AS total_rows FROM edtech_funnel_leads;


DROP TABLE IF EXISTS edtech_funnel_leads;

CREATE TABLE edtech_funnel_leads (
    lead_id VARCHAR(20) PRIMARY KEY,
    created_date DATE,
    acquisition_channel VARCHAR(50),
    course_name VARCHAR(60),
    batch_name VARCHAR(40),
    contacted_flag INT,
    demo_attended_flag INT,
    enrolled_flag INT,
    payment_status VARCHAR(20),
    order_value INT
);

-- Check total rows loaded
SELECT COUNT(*) AS total_rows FROM edtech_funnel_leads;

USE edtech_project;
-- 1. Overall Funnel & Conversion Summary
SELECT
    COUNT(*) AS total_leads,
    SUM(contacted_flag) AS contacted_leads,
    ROUND(SUM(contacted_flag) * 100.0 / COUNT(*), 2) AS contact_rate_pct,
    SUM(demo_attended_flag) AS demo_leads,
    ROUND(SUM(demo_attended_flag) * 100.0 / NULLIF(SUM(contacted_flag), 0), 2) AS demo_of_contacted_pct,
    SUM(CASE WHEN payment_status = 'Paid' THEN 1 ELSE 0 END) AS paid_students,
    ROUND(SUM(CASE WHEN payment_status = 'Paid' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS overall_conv_pct,
    SUM(CASE WHEN payment_status = 'Paid' THEN order_value ELSE 0 END) AS net_paid_revenue
FROM edtech_funnel_leads;

-- 2. Channel Performance & Net Revenue
SELECT
    acquisition_channel,
    COUNT(*) AS total_leads,
    SUM(contacted_flag) AS contacted,
    SUM(demo_attended_flag) AS demos,
    SUM(CASE WHEN payment_status = 'Paid' THEN 1 ELSE 0 END) AS paid_users,
    ROUND(SUM(CASE WHEN payment_status = 'Paid' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS conv_rate_pct,
    SUM(CASE WHEN payment_status = 'Paid' THEN order_value ELSE 0 END) AS net_paid_revenue
FROM edtech_funnel_leads
GROUP BY acquisition_channel
ORDER BY net_paid_revenue DESC;
