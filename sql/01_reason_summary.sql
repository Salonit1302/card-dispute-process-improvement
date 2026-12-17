-- Dispute volume, speed, SLA breach and loss by reason
SELECT dispute_reason,
       COUNT(*)                                             AS cases,
       ROUND(AVG(days_to_resolve), 1)                       AS avg_days,
       ROUND(100.0 * SUM(sla_met = 'N') / COUNT(*), 1)      AS breach_pct,
       ROUND(SUM(loss_gbp), 0)                              AS loss_gbp
FROM disputes
GROUP BY dispute_reason
ORDER BY loss_gbp DESC;
