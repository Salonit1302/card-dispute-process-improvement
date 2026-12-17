# 2. Business Requirements Document (BRD)

**Project:** Card Dispute Resolution Improvement | **Version:** 1.0 | **Status:** Draft (portfolio project, fictional bank)

## 1. Purpose
Define the business and functional requirements to improve dispute SLA compliance and reduce avoidable losses (see `01_problem_statement.md`).

## 2. Business objectives
BO1 Raise SLA compliance to 80%+ | BO2 Cut missing-evidence cases from 47% to under 20% | BO3 Halve avoidable losses

## 3. Scope
In: dispute intake, evidence checklist, prioritisation, deadline alerts, reporting. Out: scheme rule changes, fraud models, merchant processes.

## 4. Key findings driving the requirements
1. Missing evidence at intake is the biggest driver of breaches (90.8% vs 28.1%) and of all losses.
2. "Goods/services not received" has the worst breach rate (**84.8%**, avg 19.7 days). "Unauthorised transaction" has the highest loss (**GBP 15,886**).
3. Volume doubled while capacity stayed flat, so cases are worked in arrival order rather than by deadline risk.
4. Card network (Visa 58.3% vs Mastercard 56.7% breach) is **not** a meaningful driver.

## 5. Functional requirements
| ID | Requirement | Priority |
|---|---|---|
| FR-01 | The intake form shall display a reason-specific evidence checklist and prevent submission of a case marked "complete" while mandatory items are missing | Must |
| FR-02 | The system shall send an automated evidence request to the customer within 1 hour of case creation when evidence is incomplete, with reminders at 3 and 7 days | Must |
| FR-03 | The system shall calculate a risk score per case (days to deadline, evidence status, amount) and sort the work queue by it | Must |
| FR-04 | The system shall flag cases within 7 days of the response deadline and notify the owner and team leader | Must |
| FR-05 | The system shall record every status change with user and timestamp (audit trail) | Must |
| FR-06 | Team leaders shall see a dashboard of SLA compliance, ageing and at-risk cases, refreshed daily | Should |
| FR-07 | The system shall export a weekly loss report by dispute reason | Should |
| FR-08 | Customers shall be able to upload evidence through the app or web | Could |

## 6. Non-functional requirements
| ID | Requirement |
|---|---|
| NFR-01 | Queue pages load in under 3 seconds with 10,000 open cases |
| NFR-02 | Role-based access; customer data visible only to authorised dispute staff |
| NFR-03 | Audit records retained according to the Bank's retention policy |
| NFR-04 | Notifications delivered within 5 minutes of the trigger event |
| NFR-05 | Data handling complies with UK GDPR |

## 7. Business rules
BR-01 A case cannot be closed without an outcome code. BR-02 Cases past 80% of the response window are auto-escalated. BR-03 Scheme response windows take precedence over the internal SLA.

## 8. Assumptions, dependencies, risks
- **Assumption:** the case-management tool supports configurable forms and workflows.
- **Dependency:** a contact-centre script update for evidence requests.
- **Risk:** customers ignore reminders (mitigation: SMS plus app notification). **Risk:** over-alerting causes alert fatigue (mitigation: tune thresholds after 4 weeks).

## 9. Expected benefit (estimates, assumptions stated)
If missing-evidence cases fall from 47% to 20%, the breach rate would fall from about 57% to about 40% (weighted: 0.20 x 90.8% + 0.80 x 28.1% = 40.6%) before the effect of queue prioritisation. Potential avoidable loss reduction is about 50% (about GBP 27,600 over 26 weeks on this dataset). *Illustrative, based on synthetic data.*

## 10. Sign-off
Operations Manager (Sponsor) | Head of Risk and Compliance | IT Delivery Lead
