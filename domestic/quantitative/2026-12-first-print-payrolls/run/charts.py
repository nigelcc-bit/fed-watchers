"""Chart pack (chart-pack skill, house_charts.py). Exhibits 6-8 from P5-P7 outputs; exhibits 1-5 need the payroll revisions pack.
Usage: python charts.py <path to chart-pack/scripts>"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, sys.argv[1])
import house_charts as hc  # noqa: E402

STUDY = Path(__file__).resolve().parents[1]
OUT, CH = STUDY / "outputs", STUDY / "charts"
CH.mkdir(exist_ok=True)
R = json.loads((OUT / "p5_p7_results.json").read_text())
AS_OF = "2026-12-06"

# Exhibit 6: coefficient path, indexed to t = 100
p5 = R["P5"]
h = [0, 1, 3]
full = {k: [p5["coef"][w][f"b_{k}"] for w in ("d0", "d1", "d3")] for k in ("nfp", "ur")}
rec = {k: [p5["subsamples"]["2023_26"]["coef"][w][i] for w in ("d0", "d1", "d3")] for k, i in (("nfp", 1), ("ur", 2))}
paths = {f"Payrolls 2009-26 (n={p5['n']})": np.array(full["nfp"]) / full["nfp"][0] * 100,
         "Unemployment 2009-26": np.array(full["ur"]) / full["ur"][0] * 100,
         f"Payrolls 2023-26 (n={p5['subsamples']['2023_26']['n']})": np.array(rec["nfp"]) / rec["nfp"][0] * 100,
         "Unemployment 2023-26": np.array(rec["ur"]) / rec["ur"][0] * 100}
pd.DataFrame({"days_after_release": h, **{k: v for k, v in paths.items()}}).to_csv(CH / "06-2y-coefficient-path.csv", index=False)
hc.event_study(np.array(h), paths, "Markets do not clearly fade the payroll print",
               f"2y bp per 1 sd surprise, release day = 100. t+3/t: payrolls {p5['r_nfp']:.2f}, unemployment {p5['r_ur']:.2f} (bootstrap P = {p5['boot_p_rnfp_ge_rur']:.2f})",
               f"FRED DGS2; Investing.com consensus via hike-and-equities pack; jobs reports {p5['first']} to {p5['last']}",
               str(CH / "06-2y-coefficient-path"), event_label="release day", ylabel="Coefficient, release day = 100")

# Exhibit 7: rolling breakeven
rb = pd.read_csv(OUT / "p6_rolling_breakeven.csv", parse_dates=["end"])
r24 = rb[(rb.window == 24) & (rb.end >= "1990-01-01")].set_index("end")
r24[["n", "breakeven_k", "slope", "p_slope"]].to_csv(CH / "07-rolling-breakeven.csv")
fig, ax = hc._new()
ax.plot(r24.index, r24.breakeven_k.clip(-200, 400), color=hc.SERIES[0], lw=1.6, label="Rolling 24m breakeven (clipped to -200/400k)")
ax.axhline(-3, color=hc.SERIES[1], lw=1, ls="--", label="Dallas Fed about -3k (Aug-Dec 2025)")
ax.axhline(30, color=hc.SERIES[2], lw=1, ls=":", label="Dallas Fed ~30k at constant participation")
w24 = R["P6"]["w24"]
ax.errorbar([pd.Timestamp("2026-11-01")], [w24["breakeven_k"]], yerr=[[w24["breakeven_k"] - max(w24["boot_ci90_k"][0], -200)], [min(w24["boot_ci90_k"][1], 400) - w24["breakeven_k"]]],
            fmt="o", color=hc.DARK, capsize=3, label="Latest window, 90% bootstrap")
ax.set_ylabel("Payroll change that holds UNRATE flat (k/month)")
ax.legend(frameon=False, fontsize=7.5, loc="upper left")
hc._finish(fig, ax, "The latest breakeven cannot be pinned down: -23k, 90% range -265k to +196k",
           "Slope p = 0.29; 27% of draws undefined; gaps = no breakeven (slope >= 0). Interim: current-vintage PAYEMS",
           "FRED UNRATE, PAYEMS (latest vintage); Dallas Fed figures as quoted in the study prompt*", str(CH / "07-rolling-breakeven"),
           "rolling 24-month OLS, breakeven = -intercept/slope, moving-block bootstrap")

# Exhibit 8: exit episodes vs other declines
p7 = R["P7"]["primary"]
vals = [[p7["reversal"]["mean_event"] * 100, p7["wages"]["mean_event"] * 100], [p7["reversal"]["mean_other"] * 100, p7["wages"]["mean_other"] * 100]]
pd.DataFrame(vals, index=["exit episodes", "other UNRATE declines"], columns=["UNRATE reversed within 6m", "wage growth slowed over 6m"]).to_csv(CH / "08-exit-episodes.csv")
hc.conditional_bars([f"Exit-driven declines (n={p7['reversal']['n_event']}; wages n={p7['wages']['n_event']})",
                     f"Other declines (n={p7['reversal']['n_other']}; wages n={p7['wages']['n_other']})"],
                    ["UNRATE back at or above its prior level 6m later", "Wage growth slower over next 6m (2006+)"], vals,
                    "Exit-driven unemployment falls reverse about as often as others",
                    f"Posterior means, Beta(1,1). P(exit reversal rate > other) = {p7['reversal']['p_event_gt_other']:.2f}; wages point the other way",
                    "FRED UNRATE, CLF16OV, CE16OV, CES0500000003; 1948 to May 2026, ex January, Mar 2020-Dec 2021, Oct-Nov 2025",
                    str(CH / "08-exit-episodes"), ylabel="Posterior mean share (%)")

ex = [dict(n=6, title="Markets do not clearly fade the payroll print", file="charts/06-2y-coefficient-path", method="event study (P5)",
           source="FRED DGS2; Investing.com consensus", csv="charts/06-2y-coefficient-path.csv",
           takeaway=f"Full sample: payroll coefficient keeps {p5['r_nfp']*100:.0f}% of its day-one size by t+3 vs {p5['r_ur']*100:.0f}% for unemployment, not significant. In 2023-26 the payroll effect grows instead."),
      dict(n=7, title="The latest breakeven cannot be pinned down", file="charts/07-rolling-breakeven", method="rolling regression (P6)",
           source="FRED UNRATE, PAYEMS; Dallas Fed as quoted*", csv="charts/07-rolling-breakeven.csv",
           takeaway="Point estimate -23k sits near the Dallas Fed figure, but the 90% interval spans hundreds of thousands. Interim: current vintage, not 3rd estimate."),
      dict(n=8, title="Exit-driven unemployment falls reverse about as often as others", file="charts/08-exit-episodes", method="conditional frequency (P7)",
           source="FRED household survey and AHE", csv="charts/08-exit-episodes.csv",
           takeaway="25% vs 22% reversal; no meaningful difference. Wage growth slowed less often after exit episodes.")]
hc.write_charts_md(STUDY / "CHARTS.md", ex, "First-print payrolls: chart pack (interim, exhibits 6-8)", AS_OF,
                   "Exhibits 1-5 (revision distribution, collection rate, P2 conditional frequency, birth-death, P4 scorecard) need the user pack "
                   "payroll_revisions_q5_pack.zip, which was not available on 6 Dec. Starred (*) Dallas Fed values are as quoted in the study prompt, "
                   "not read from the pack. Pack verdict: INCONCLUSIVE (decisive exhibits 1-5 missing).")
