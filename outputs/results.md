# Analysis results (synthetic data)


## sql/01_reason_summary.sql

| dispute_reason              |   cases |   avg_days |   breach_pct |   loss_gbp |
|:----------------------------|--------:|-----------:|-------------:|-----------:|
| Unauthorised transaction    |     866 |       15.3 |         51.3 |      15886 |
| Goods/services not received |     666 |       19.7 |         84.8 |      13369 |
| Subscription not cancelled  |     372 |       16.6 |         62.6 |       8309 |
| Duplicate charge            |     457 |       13.1 |         37.9 |       7167 |
| Incorrect amount            |     374 |       14.1 |         45.2 |       6472 |
| Credit not processed        |     265 |       15.5 |         54.7 |       4117 |


## sql/02_weekly_sla_trend.sql

|   week_no |   cases |   sla_pct |   avg_days |
|----------:|--------:|----------:|-----------:|
|         1 |      72 |      55.6 |       13.6 |
|         2 |      98 |      66.3 |       12.8 |
|         3 |      71 |      60.6 |       13.4 |
|         4 |     103 |      60.2 |       13.4 |
|         5 |     106 |      56.6 |       13.9 |
|         6 |     107 |      55.1 |       14   |
|         7 |      99 |      55.6 |       14.4 |
|         8 |     109 |      57.8 |       14.5 |
|         9 |      95 |      56.8 |       13.8 |
|        10 |      99 |      52.5 |       15.1 |
|        11 |     106 |      48.1 |       14.7 |
|        12 |      94 |      34   |       16   |
|        13 |     126 |      46.8 |       15.2 |
|        14 |     129 |      50.4 |       14.8 |
|        15 |     128 |      47.7 |       15.9 |
|        16 |     110 |      46.4 |       15.8 |
|        17 |     129 |      33.3 |       16.3 |
|        18 |     125 |      37.6 |       16.5 |
|        19 |     127 |      40.2 |       16.8 |
|        20 |     107 |      24.3 |       18   |
|        21 |     135 |      31.9 |       17   |
|        22 |     141 |      26.2 |       17.7 |
|        23 |     148 |      29.7 |       17.8 |
|        24 |     139 |      23.7 |       18.5 |
|        25 |     146 |      24   |       19.1 |
|        26 |     151 |      26.5 |       19   |


## sql/03_evidence_impact.sql

| evidence_at_intake   |   cases |   avg_days |   breach_pct |   loss_gbp |   loss_case_pct |
|:---------------------|--------:|-----------:|-------------:|-----------:|----------------:|
| N                    |    1414 |       19.7 |         90.8 |      55320 |            37.1 |
| Y                    |    1586 |       12.6 |         28.1 |          0 |             0   |


## sql/04_window_rank_loss.sql

| dispute_reason              |   loss_gbp |   loss_rank |   cumulative_loss_pct |
|:----------------------------|-----------:|------------:|----------------------:|
| Unauthorised transaction    |      15886 |           1 |                  28.7 |
| Goods/services not received |      13369 |           2 |                  52.9 |
| Subscription not cancelled  |       8309 |           3 |                  67.9 |
| Duplicate charge            |       7167 |           4 |                  80.9 |
| Incorrect amount            |       6472 |           5 |                  92.6 |
| Credit not processed        |       4117 |           6 |                 100   |


## sql/05_network_and_outcomes.sql

| card_network   |   cases |   breach_pct |
|:---------------|--------:|-------------:|
| Mastercard     |    1280 |         56.7 |
| Visa           |    1720 |         58.3 |

| outcome                      |   cases |   share_pct |   loss_gbp |
|:-----------------------------|--------:|------------:|-----------:|
| Won / recovered              |    1528 |        50.9 |          0 |
| Accepted - refunded          |     947 |        31.6 |          0 |
| Lost - insufficient evidence |     371 |        12.4 |      38942 |
| Lost - deadline missed       |     154 |         5.1 |      16378 |
