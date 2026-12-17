# Card Dispute Resolution Improvement: A Business Analysis Case Study

> **Self-initiated portfolio project.** Fictional retail bank, **synthetic data**. No real customer, employer or scheme data is used.

**Author:** Saloni Tiwari | Business Analyst | SQL | Power BI | Python | Payments

## The problem
Dispute volume doubled in 26 weeks (72 to 151 cases per week) while SLA compliance fell from about **56% to about 25%**. Analysis shows **47% of cases arrive without complete evidence**; they breach SLA **90.8%** of the time (vs 28.1%) and account for **100% of losses (GBP 55,320)**.

![Dashboard](outputs/dashboard.png)

## What this project demonstrates
| BA skill | Deliverable |
|---|---|
| Problem framing and stakeholders | [`docs/01_problem_statement.md`](docs/01_problem_statement.md) |
| Data analysis (SQL: joins, CTEs, window functions) | [`sql/`](sql) and [`outputs/results.md`](outputs/results.md) |
| Visualisation | [`outputs/dashboard.png`](outputs/dashboard.png), [Power BI guide](docs/08_powerbi_guide.md) |
| Requirements (BRD, FR/NFR, business rules) | [`docs/02_BRD.md`](docs/02_BRD.md) |
| Process modelling (as-is and to-be) | [`docs/03_process_maps.md`](docs/03_process_maps.md) |
| User stories and acceptance criteria | [`docs/04_user_stories.md`](docs/04_user_stories.md) |
| RACI and traceability | [`docs/05_RACI_and_RTM.md`](docs/05_RACI_and_RTM.md) |
| UAT test cases | [`docs/06_UAT_test_cases.md`](docs/06_UAT_test_cases.md) |
| Agile planning (JIRA) | [`docs/07_jira_backlog.md`](docs/07_jira_backlog.md) |

## Key findings
1. Missing evidence at intake drives breaches and every loss.
2. "Goods/services not received" has the worst breach rate (84.8%); "Unauthorised transaction" has the highest loss (GBP 15,886).
3. Card network is not a meaningful driver (58.3% vs 56.7%).
4. Recommendation: a guided evidence checklist, automated evidence chasing and a deadline-risk priority queue.

## Run it yourself
```bash
pip install -r requirements.txt
python data/generate_data.py   # regenerates data/disputes.csv (seeded)
python run_analysis.py         # runs sql/*.sql, writes outputs/results.md and dashboard.png
```

## Repository structure
```
data/        synthetic dataset and generator
sql/         five analysis queries
docs/        BRD, process maps, user stories, RACI/RTM, UAT, backlog
outputs/     results and dashboard
```
