-- Funnel Analysis SQL Queries
-- Assumption: sample_funnel_data.csv has been loaded into a table called funnel_leads.

-- 1. Total leads by source
SELECT lead_source, COUNT(*) AS leads
FROM funnel_leads
GROUP BY lead_source
ORDER BY leads DESC;

-- 2. Funnel stage counts
SELECT 'lead_created' AS stage, COUNT(*) AS leads FROM funnel_leads
UNION ALL
SELECT 'contacted', COUNT(*) FROM funnel_leads WHERE contacted_at IS NOT NULL AND contacted_at <> ''
UNION ALL
SELECT 'consultation_booked', COUNT(*) FROM funnel_leads WHERE consultation_booked_at IS NOT NULL AND consultation_booked_at <> ''
UNION ALL
SELECT 'consultation_completed', COUNT(*) FROM funnel_leads WHERE consultation_completed_at IS NOT NULL AND consultation_completed_at <> ''
UNION ALL
SELECT 'follow_up_sent', COUNT(*) FROM funnel_leads WHERE follow_up_sent_at IS NOT NULL AND follow_up_sent_at <> ''
UNION ALL
SELECT 'enrolled', COUNT(*) FROM funnel_leads WHERE enrolled_at IS NOT NULL AND enrolled_at <> ''
UNION ALL
SELECT 'payment_completed', COUNT(*) FROM funnel_leads WHERE payment_completed_at IS NOT NULL AND payment_completed_at <> '';

-- 3. Payment conversion by source
SELECT
    lead_source,
    COUNT(*) AS leads,
    SUM(CASE WHEN payment_completed_at IS NOT NULL AND payment_completed_at <> '' THEN 1 ELSE 0 END) AS paid_customers,
    ROUND(100.0 * SUM(CASE WHEN payment_completed_at IS NOT NULL AND payment_completed_at <> '' THEN 1 ELSE 0 END) / COUNT(*), 2) AS payment_conversion_pct
FROM funnel_leads
GROUP BY lead_source
ORDER BY payment_conversion_pct DESC;

-- 4. Average first response time by owner
SELECT
    owner,
    COUNT(*) AS leads_owned,
    ROUND(AVG(first_response_hours), 2) AS avg_first_response_hours
FROM funnel_leads
GROUP BY owner
ORDER BY avg_first_response_hours ASC;

-- 5. Payment conversion by response time bucket
SELECT
    CASE
        WHEN first_response_hours < 6 THEN '0-6h'
        WHEN first_response_hours < 12 THEN '6-12h'
        WHEN first_response_hours < 24 THEN '12-24h'
        WHEN first_response_hours < 48 THEN '24-48h'
        ELSE '48h+'
    END AS response_bucket,
    COUNT(*) AS leads,
    ROUND(100.0 * SUM(CASE WHEN payment_completed_at IS NOT NULL AND payment_completed_at <> '' THEN 1 ELSE 0 END) / COUNT(*), 2) AS payment_conversion_pct
FROM funnel_leads
GROUP BY response_bucket;

-- 6. Top objections among non-converted leads
SELECT primary_objection, COUNT(*) AS leads
FROM funnel_leads
WHERE payment_completed_at IS NULL OR payment_completed_at = ''
GROUP BY primary_objection
ORDER BY leads DESC;

-- 7. Consultation completion rate by source
SELECT
    lead_source,
    COUNT(*) AS leads,
    SUM(CASE WHEN consultation_booked_at IS NOT NULL AND consultation_booked_at <> '' THEN 1 ELSE 0 END) AS booked,
    SUM(CASE WHEN consultation_completed_at IS NOT NULL AND consultation_completed_at <> '' THEN 1 ELSE 0 END) AS completed,
    ROUND(
        100.0 * SUM(CASE WHEN consultation_completed_at IS NOT NULL AND consultation_completed_at <> '' THEN 1 ELSE 0 END)
        / NULLIF(SUM(CASE WHEN consultation_booked_at IS NOT NULL AND consultation_booked_at <> '' THEN 1 ELSE 0 END), 0),
        2
    ) AS consultation_completion_pct
FROM funnel_leads
GROUP BY lead_source
ORDER BY consultation_completion_pct DESC;

-- 8. High-score leads with slow first response
SELECT lead_id, created_at, country, lead_source, owner, lead_score, first_response_hours, final_stage
FROM funnel_leads
WHERE lead_score >= 75
  AND first_response_hours > 24
ORDER BY first_response_hours DESC;
