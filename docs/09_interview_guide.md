# 9. Interview Guide for This Project

**Always say:** "This is a self-initiated case study on a fictional bank using synthetic data. I chose card disputes because it's the domain I know best."

## 2-minute walkthrough (STAR style)
- **Situation:** A fictional bank's dispute volumes doubled and SLA compliance fell from about 56% to about 25%.
- **Task:** Find out why and define requirements to fix it.
- **Action:** I built a synthetic dataset of 3,000 cases, analysed it in SQL (CTEs, window functions) and visualised it. The analysis showed 47% of cases lacked evidence at intake, and those breached SLA 90.8% of the time vs 28.1%. I mapped the as-is process, designed a to-be process, wrote a BRD with 8 functional and 5 non-functional requirements, 10 user stories with acceptance criteria, a RACI, traceability matrix and UAT cases, and planned a 4-sprint JIRA backlog.
- **Result:** Estimated, on illustrative data, that cutting missing-evidence cases to 20% would reduce the breach rate to about 40% before prioritisation, and avoidable losses by about half.

## Questions to prepare
1. Why synthetic data, and how did you make it realistic? (I built in rising volume, evidence effects and reason-specific durations; real data would be confidential.)
2. How did you prioritise requirements? (MoSCoW, tied to the root cause found in the data.)
3. What would you do differently with real data? (Validate the evidence effect, check for confounders, interview analysts and customers.)
4. How did you decide the card network was not a driver? (Breach rates were 58.3% vs 56.7%, so not meaningful.)
5. How would you measure success after go-live? (SLA %, missing-evidence %, loss per week, against the BRD targets.)
6. What are the risks? (Customer non-response, alert fatigue, change adoption.)
7. How would this run in Agile? (Four 2-week sprints; see `07_jira_backlog.md`.)

**Be honest about limits:** results are from simulated data, so the point is the method, not the numbers.
