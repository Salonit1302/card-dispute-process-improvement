# 5. RACI Chart and Requirements Traceability Matrix

## RACI
R = Responsible, A = Accountable, C = Consulted, I = Informed

| Activity | Ops Manager | Business Analyst | Team Leaders | IT Delivery | Risk & Compliance | Contact Centre |
|---|---|---|---|---|---|---|
| Approve BRD | A | R | C | C | C | I |
| Configure intake form and checklist | I | C | C | A/R | C | C |
| Build notification rules | I | C | I | A/R | I | I |
| Define risk-score logic | A | R | C | C | C | I |
| Build dashboard | I | R | C | A | I | I |
| UAT | A | R | R | C | C | R |
| Train agents and analysts | C | C | A | I | I | R |
| Go-live decision | A | R | C | C | C | I |
| Post-go-live monitoring (4 weeks) | A | R | R | C | I | I |

## Requirements Traceability Matrix
| Business objective | Requirement | User story | UAT case | Status |
|---|---|---|---|---|
| BO2 Reduce missing evidence | FR-01 | US-01, US-02 | UAT-01, UAT-02 | Designed |
| BO2 | FR-02 | US-03, US-04 | UAT-03, UAT-04 | Designed |
| BO1 Raise SLA compliance | FR-03 | US-05 | UAT-05 | Designed |
| BO1, BO3 | FR-04, BR-02 | US-06, US-07 | UAT-06, UAT-07 | Designed |
| BO1 | FR-06 | US-08 | UAT-08 | Designed |
| Control / compliance | FR-05, NFR-02, NFR-03 | US-09 | UAT-09 | Designed |
| BO3 Cut losses | FR-07 | US-10 | UAT-10 | Designed |
