# 6. UAT Test Cases

| ID | Story | Scenario | Steps | Expected result | Pass/Fail |
|---|---|---|---|---|---|
| UAT-01 | US-01 | Checklist appears for reason | 1. Create dispute, reason "Goods not received" 2. Open the form | Reason-specific checklist shown; mandatory items marked | |
| UAT-02 | US-02 | Incomplete case blocked from queue | 1. Save a case with a mandatory item missing | Status "Awaiting evidence"; not in active queue | |
| UAT-03 | US-03 | Automatic evidence request | 1. Create an incomplete case 2. Wait 1 hour (or run the job) | Message listing missing items is sent and logged | |
| UAT-04 | US-04 | Reminders | 1. Leave case without response 2. Advance to day 3, then day 7 | Reminder sent at each point; both logged | |
| UAT-05 | US-05 | Priority queue | 1. Create 3 cases with different deadlines and amounts 2. Open the queue | Highest risk score first; score visible | |
| UAT-06 | US-06 | 7-day deadline alert | 1. Set a case 7 days from deadline 2. Run the daily job | Owner and team leader notified once | |
| UAT-07 | US-07 | Auto-escalation | 1. Set a case to 80% of the window | Case appears in the escalation list | |
| UAT-08 | US-08 | Dashboard accuracy | 1. Load known test data 2. Open the dashboard | SLA %, average days and at-risk count match manual calculation | |
| UAT-09 | US-09 | Audit trail | 1. Change a case status twice 2. View history | Two entries with user, timestamp, old and new values; not editable | |
| UAT-10 | US-10 | Weekly loss report | 1. Close test cases with losses 2. Run the report | Losses grouped by reason and loss type; totals match | |
| UAT-11 | NFR-02 | Access control (negative test) | 1. Log in as a user without dispute access 2. Open a case | Access denied; attempt logged | |
| UAT-12 | FR-01 | Edge case: submit "complete" with a mandatory item missing | 1. Mark complete 2. Submit | Submission blocked with clear error | |
