-- Breach rate by card network, and outcome mix
SELECT card_network, COUNT(*) AS cases,
       ROUND(100.0 * SUM(sla_met = 'N') / COUNT(*), 1) AS breach_pct
FROM disputes GROUP BY card_network;

SELECT outcome, COUNT(*) AS cases,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM disputes), 1) AS share_pct,
       ROUND(SUM(loss_gbp), 0) AS loss_gbp
FROM disputes GROUP BY outcome ORDER BY cases DESC;
