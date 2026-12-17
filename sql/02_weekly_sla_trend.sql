-- Weekly SLA compliance and volume (CTE)
WITH weekly AS (
  SELECT week_no,
         COUNT(*)                                  AS cases,
         SUM(sla_met = 'Y')                        AS met,
         AVG(days_to_resolve)                      AS avg_days
  FROM disputes
  GROUP BY week_no
)
SELECT week_no, cases,
       ROUND(100.0 * met / cases, 1) AS sla_pct,
       ROUND(avg_days, 1)            AS avg_days
FROM weekly
ORDER BY week_no;
