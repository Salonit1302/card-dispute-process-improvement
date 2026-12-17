# 8. Power BI Dashboard Guide

A Python version of the dashboard is in `outputs/dashboard.png`. To build the Power BI version (about 1-2 hours):

1. **Get Data > Text/CSV** and load `data/disputes.csv`.
2. In Power Query: set `date_raised` to Date; add a column `breach_flag = if [sla_met] = "N" then 1 else 0`.
3. **DAX measures:**
   ```
   Cases = COUNTROWS(disputes)
   SLA % = DIVIDE(CALCULATE([Cases], disputes[sla_met]="Y"), [Cases])
   Avg Days = AVERAGE(disputes[days_to_resolve])
   Total Loss = SUM(disputes[loss_gbp])
   Missing Evidence % = DIVIDE(CALCULATE([Cases], disputes[evidence_at_intake]="N"), [Cases])
   ```
4. **Page 1 visuals:** KPI cards (Cases, SLA %, Avg Days, Total Loss, Missing Evidence %); line chart SLA % by week; column chart Cases by week; bar chart Total Loss by dispute_reason; clustered bar SLA % by evidence_at_intake.
5. **Slicers:** dispute_reason, card_network.
6. Export a screenshot to `outputs/powerbi_dashboard.png` and add it to the README.
