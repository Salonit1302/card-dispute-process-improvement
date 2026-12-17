"""Run the SQL files against the CSV (via SQLite), save results and dashboard charts."""
import sqlite3, glob, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

con = sqlite3.connect(":memory:")
pd.read_csv("data/disputes.csv").to_sql("disputes", con, index=False)

out = ["# Analysis results (synthetic data)\n"]
res = {}
for f in sorted(glob.glob("sql/*.sql")):
    out.append(f"\n## {f}\n")
    for i, stmt in enumerate([s for s in open(f).read().split(";") if s.strip()]):
        df = pd.read_sql_query(stmt, con)
        res[(f, i)] = df
        out.append(df.to_markdown(index=False) + "\n")
open("outputs/results.md", "w").write("\n".join(out))

NAVY, BLUE, RED = "#1F3A5F", "#2E75B6", "#C0392B"
weekly = res[("sql/02_weekly_sla_trend.sql", 0)]
reason = res[("sql/01_reason_summary.sql", 0)]
evid = res[("sql/03_evidence_impact.sql", 0)]

fig, ax = plt.subplots(2, 2, figsize=(13, 8))
ax[0,0].plot(weekly.week_no, weekly.sla_pct, color=BLUE, lw=2)
ax[0,0].axhline(95, color=RED, ls="--", lw=1, label="95% target")
ax[0,0].set(title="Weekly SLA compliance (%)", xlabel="Week", ylabel="%"); ax[0,0].legend()
ax[0,1].bar(weekly.week_no, weekly.cases, color=NAVY)
ax[0,1].set(title="Weekly dispute volume", xlabel="Week", ylabel="Cases")
r = reason.sort_values("loss_gbp")
ax[1,0].barh(r.dispute_reason, r.loss_gbp, color=RED)
ax[1,0].set(title="Loss by dispute reason (GBP)")
ax[1,1].bar(["Evidence complete", "Evidence missing"],
            [evid.loc[evid.evidence_at_intake=="Y","breach_pct"].iat[0],
             evid.loc[evid.evidence_at_intake=="N","breach_pct"].iat[0]], color=[BLUE, RED])
ax[1,1].set(title="SLA breach rate by evidence at intake (%)")
for a in ax.ravel():
    a.spines[["top","right"]].set_visible(False)
fig.suptitle("Card Dispute Performance Dashboard (synthetic data)", fontsize=15, color=NAVY, fontweight="bold")
plt.tight_layout(); plt.savefig("outputs/dashboard.png", dpi=130)
print("done")
