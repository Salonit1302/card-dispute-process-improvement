# 4. User Stories with Acceptance Criteria

Epics: **E1 Intake and evidence** | **E2 Prioritisation and deadlines** | **E3 Reporting and control**

| ID | Epic | Story | Acceptance criteria (Given / When / Then) | Priority | Req |
|---|---|---|---|---|---|
| US-01 | E1 | As a contact-centre agent, I want a reason-specific evidence checklist when logging a dispute so that I collect the right proof first time | **Given** reason "Goods not received" **When** I open the form **Then** the checklist shows order proof, delivery status and merchant contact attempt, and all mandatory items are marked | Must | FR-01 |
| US-02 | E1 | As a dispute analyst, I want cases flagged "incomplete" to be blocked from the standard queue so that I do not start work I cannot finish | **Given** mandatory evidence is missing **When** the case is saved **Then** it is tagged "Awaiting evidence" and excluded from the active queue | Must | FR-01 |
| US-03 | E1 | As a customer, I want an automatic message listing exactly what evidence is needed so that I can supply it quickly | **Given** a case with missing items **When** it is created **Then** an SMS/email with the item list is sent within 1 hour | Must | FR-02 |
| US-04 | E1 | As a customer, I want reminders if I have not replied so that I do not lose my dispute | **Given** no response **When** 3 and 7 days pass **Then** reminders are sent and logged | Must | FR-02 |
| US-05 | E2 | As a dispute analyst, I want my queue sorted by deadline risk so that I work the most urgent cases first | **Given** open cases **When** I open my queue **Then** cases are ordered by risk score, highest first, with the score visible | Must | FR-03 |
| US-06 | E2 | As a team leader, I want an alert when a case is within 7 days of its response deadline so that I can intervene | **Given** a case 7 days from the deadline **When** the daily job runs **Then** the owner and team leader are notified | Must | FR-04 |
| US-07 | E2 | As a team leader, I want cases past 80% of the window auto-escalated so that none expire unnoticed | **Given** a case at 80% of the window **When** it is still open **Then** it appears in the escalation list | Should | BR-02 |
| US-08 | E3 | As an operations manager, I want a daily dashboard of SLA compliance, ageing and at-risk cases so that I can manage capacity | **Given** data refreshed overnight **When** I open the dashboard **Then** SLA %, average days and at-risk count are shown by reason | Should | FR-06 |
| US-09 | E3 | As a risk and compliance officer, I want a full audit trail of case changes so that I can evidence control | **Given** any status change **When** it is saved **Then** user, timestamp and old/new values are recorded and cannot be edited | Must | FR-05 |
| US-10 | E3 | As an operations manager, I want a weekly loss report by reason so that I can target prevention | **Given** a week closes **When** the report runs **Then** losses are listed by reason and loss type | Should | FR-07 |
