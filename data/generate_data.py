"""Generate SYNTHETIC card-dispute data for a fictional retail bank.
No real customer, bank or employer data is used. Seed is fixed for reproducibility."""
import numpy as np, pandas as pd

rng = np.random.default_rng(42)
N = 3000
start = pd.Timestamp("2025-01-06")
weeks = 26

# Volume grows over time (the business problem: rising volumes, stretched team)
w = np.arange(weeks)
weights = 1 + 0.03 * w
weights = weights / weights.sum()
week_idx = rng.choice(weeks, size=N, p=weights)
date_raised = start + pd.to_timedelta(week_idx * 7 + rng.integers(0, 7, N), unit="D")

reasons = ["Unauthorised transaction", "Goods/services not received", "Duplicate charge",
           "Incorrect amount", "Subscription not cancelled", "Credit not processed"]
p_reason = [0.28, 0.22, 0.15, 0.12, 0.13, 0.10]
base_days = {"Unauthorised transaction": 9, "Goods/services not received": 12, "Duplicate charge": 7,
             "Incorrect amount": 8, "Subscription not cancelled": 10, "Credit not processed": 9}
reason = rng.choice(reasons, size=N, p=p_reason)
network = rng.choice(["Visa", "Mastercard"], size=N, p=[0.58, 0.42])
amount = np.round(np.clip(rng.lognormal(4.3, 0.9, N), 5, 3000), 2)

# Evidence is complete at intake for only ~55% of cases
evidence_at_intake = rng.random(N) < 0.55
backlog = 1 + 0.025 * week_idx            # queue pressure grows over time
days = np.array([base_days[r] for r in reason], dtype=float)
days = days * backlog + np.where(evidence_at_intake, 0, rng.normal(7, 2, N)) + rng.normal(0, 2, N)
days = np.clip(np.round(days), 1, 45).astype(int)

SLA_DAYS = 14
SCHEME_WINDOW = 30  # illustrative response window
sla_met = days <= SLA_DAYS

# Outcomes
outcome = []
for d, ev, a in zip(days, evidence_at_intake, amount):
    if d > SCHEME_WINDOW - 8 and not ev and rng.random() < 0.45:
        outcome.append("Lost - deadline missed")
    elif not ev and rng.random() < 0.30:
        outcome.append("Lost - insufficient evidence")
    elif rng.random() < 0.62:
        outcome.append("Won / recovered")
    else:
        outcome.append("Accepted - refunded")
outcome = np.array(outcome)
loss = np.where(np.isin(outcome, ["Lost - deadline missed", "Lost - insufficient evidence"]), amount, 0.0)

df = pd.DataFrame({
    "case_id": [f"D{100000+i}" for i in range(N)],
    "date_raised": date_raised.strftime("%Y-%m-%d"),
    "week_no": week_idx + 1,
    "dispute_reason": reason,
    "card_network": network,
    "amount_gbp": amount,
    "evidence_at_intake": np.where(evidence_at_intake, "Y", "N"),
    "days_to_resolve": days,
    "sla_days": SLA_DAYS,
    "sla_met": np.where(sla_met, "Y", "N"),
    "outcome": outcome,
    "loss_gbp": np.round(loss, 2),
}).sort_values("date_raised").reset_index(drop=True)
df.to_csv("data/disputes.csv", index=False)
print(df.shape)
