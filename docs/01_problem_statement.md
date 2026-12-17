# 1. Problem Statement

> **Disclaimer:** Self-initiated portfolio project for a **fictional retail bank ("the Bank")**. All data is **synthetic**. No real customer, employer or scheme data is used. Figures are illustrative.

## Business context
The Bank's card-dispute team handles disputes raised by customers under Visa and Mastercard dispute frameworks. Over 26 weeks, weekly dispute volume rose from **72 to 151 cases (about 2x)** while team capacity stayed flat.

## Problem
| Symptom | Evidence (synthetic data, 3,000 cases) |
|---|---|
| SLA compliance is falling | Weekly SLA compliance fell from about **56% (week 1)** to about **25% (weeks 24-26)** against a 14-day internal SLA |
| Cases take longer | Average resolution time rose from **13.6 to 19.0 days** |
| Money is being lost | **GBP 55,320** lost on 525 cases (17.5%) because of insufficient evidence or missed deadlines |
| Root cause appears to be evidence | **47% of cases arrive without complete evidence**; these breach SLA **90.8%** of the time vs **28.1%** when evidence is complete. **100% of losses** came from missing-evidence cases |

## Objectives (SMART)
1. Raise weekly SLA compliance to **80%+ within 6 months** of go-live.
2. Cut the share of cases arriving without complete evidence from **47% to under 20%**.
3. Reduce losses from missed deadlines and insufficient evidence by **50%**.

## Stakeholders
Customers | Dispute analysts | Team leaders | Operations manager (sponsor) | Risk and compliance | Merchants (via acquirers) | IT / digital channels | Customer contact centre

## Scope
**In scope:** intake of dispute claims, evidence collection, case prioritisation, deadline tracking, management reporting.
**Out of scope:** changes to scheme rules, merchant-side processes, fraud detection models.

## Assumptions and constraints
- The 14-day SLA and 30-day response window are illustrative internal figures.
- Delivery within the existing case-management platform with configuration changes, not a new system.
