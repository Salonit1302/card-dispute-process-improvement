-- Window functions: rank reasons by loss and show cumulative share of total loss
WITH by_reason AS (
  SELECT dispute_reason, SUM(loss_gbp) AS loss_gbp
  FROM disputes GROUP BY dispute_reason
)
SELECT dispute_reason,
       ROUND(loss_gbp, 0) AS loss_gbp,
       RANK() OVER (ORDER BY loss_gbp DESC) AS loss_rank,
       ROUND(100.0 * SUM(loss_gbp) OVER (ORDER BY loss_gbp DESC)
             / SUM(loss_gbp) OVER (), 1)    AS cumulative_loss_pct
FROM by_reason
ORDER BY loss_rank;
