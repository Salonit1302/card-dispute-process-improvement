-- Does missing evidence at intake drive breaches and losses?
SELECT evidence_at_intake,
       COUNT(*)                                             AS cases,
       ROUND(AVG(days_to_resolve), 1)                       AS avg_days,
       ROUND(100.0 * SUM(sla_met = 'N') / COUNT(*), 1)      AS breach_pct,
       ROUND(SUM(loss_gbp), 0)                              AS loss_gbp,
       ROUND(100.0 * SUM(loss_gbp > 0) / COUNT(*), 1)       AS loss_case_pct
FROM disputes
GROUP BY evidence_at_intake;
