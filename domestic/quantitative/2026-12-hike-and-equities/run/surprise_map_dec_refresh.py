"""Data-surprise map: December FOMC refresh (added 9 Dec 2026).

What this does NOT do: refit the release regressions. Those need the consensus history in the user's data pack
(data/raw/factset_consensus_ice_crwv/, gitignored), which is not attached in this session. The 1 Dec fits in
outputs/data_surprise_map.csv and outputs/surprise_fits.json are used unchanged.

What it does, from FRED only (fredgraph.csv, append-only cache refresh):
  1. refreshes the 2026 daily 2y-10y beta used for the implied 10y move;
  2. scores the 4 Dec jobs report out of sample against the three pre-stated predictions (payrolls-only,
     unemployment-only, joint) logged in outputs/surprise_log.csv and outputs/joint_check_2026-12-04.json;
  3. writes the usage table (2y and implied 10y per 1-sigma surprise) for the releases before the next FOMC;
  4. redraws the ranked bar chart with a title that states the finding.
Outputs: outputs/surprise_map_dec_refresh.json, outputs/surprise_map_dec_refresh.csv, outputs/data_surprise_map_dec.png
"""
from __future__ import annotations

import csv
import datetime as dt
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from common import OUT, fred, ols_hac

LAB = {"ISM_Manufacturing_PMI": "ISM manufacturing", "ISM_Services_PMI": "ISM services", "Nonfarm_Payrolls": "Nonfarm payrolls",
       "Unemployment_Rate": "Unemployment rate", "CPI_MoM": "CPI m/m", "Core_CPI_MoM": "Core CPI m/m", "CPI_YoY": "CPI y/y",
       "Core_CPI_YoY": "Core CPI y/y", "JOLTS_Job_Openings": "JOLTS openings"}


def bp_change(s, t):
    s = s.dropna()
    t = pd.Timestamp(t)
    if t not in s.index:
        return None
    return round(float((s[t] - s.loc[: t - pd.Timedelta(days=1)].iloc[-1]) * 100), 2)


def main():
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    dgs2, dgs10 = fred("DGS2", refresh=True), fred("DGS10", refresh=True)
    last2 = dgs2.dropna().index.max()

    # 1. 2y-10y beta, 2026 daily, through the latest FRED print
    dd = pd.concat({"y2": dgs2, "y10": dgs10}, axis=1).dropna().loc["2026-01-01":].diff().dropna() * 100
    fb = ols_hac(dd.y10.values, dd[["y2"]].values)
    beta, beta_se = float(np.asarray(fb.params)[1]), float(np.asarray(fb.bse)[1])
    fits = json.loads((OUT / "surprise_fits.json").read_text())
    beta_old = fits["beta_2y10y_2026"]

    # 2. 4 Dec jobs report, out of sample
    jc = json.loads((OUT / "joint_check_2026-12-04.json").read_text())
    log = pd.read_csv(OUT / "surprise_log.csv", parse_dates=["release_date_ET"])
    day = log[log.release_date_ET == "2026-12-04"].drop_duplicates("indicator", keep="last").set_index("indicator")
    a2, a10 = bp_change(dgs2, "2026-12-04"), bp_change(dgs10, "2026-12-04")
    preds = {"payrolls_only": float(day.at["Nonfarm_Payrolls", "predicted_d2y_bp"]),
             "unemployment_only": float(day.at["Unemployment_Rate", "predicted_d2y_bp"]),
             "joint": jc["joint_prediction_bp"]}
    oos = dict(date="2026-12-04", z_nfp=jc["z_nfp"], z_ur=jc["z_ur"], actual_d2y_bp=a2, actual_d10y_bp=a10,
               predictions_bp=preds, errors_bp={k: round(a2 - v, 2) for k, v in preds.items()},
               sign_right={k: bool(np.sign(v) == np.sign(a2)) for k, v in preds.items()},
               not_in_model="revisions to Sep+Oct (-78k as provided by the user) and wages; one event, not a test")

    # recent 2y path into and after the meeting (FRED, end of day)
    path = {str(d.date()): float(v) for d, v in dgs2.dropna().loc["2026-12-01":].items()}

    # 3. usage table
    M = pd.read_csv(OUT / "data_surprise_map.csv")
    M["d10y_per_1sigma_bp"] = M.b_current * beta
    M["label"] = M.indicator.map(LAB)
    U = M[["rank_current", "label", "indicator", "n_current", "b_current", "ci90_lo", "ci90_hi", "b_current_tfit",
           "b_current_drop_largest", "b_prior", "rank_prior", "verdict", "p_diff", "bh_p_diff", "d10y_per_1sigma_bp"]]
    U.to_csv(OUT / "surprise_map_dec_refresh.csv", index=False, float_format="%.2f")

    out = dict(run_utc=stamp, fred_last_dgs2=str(last2.date()), dgs2_path_since_1dec=path,
               beta_2y10y_2026=dict(new=round(beta, 3), se=round(beta_se, 3), n=len(dd), old=round(beta_old, 3)),
               jobs_4dec_out_of_sample=oos,
               fits_source="outputs/data_surprise_map.csv (run 2026-12-01, pack consensus); not refit: pack not attached")
    (OUT / "surprise_map_dec_refresh.json").write_text(json.dumps(out, indent=1))

    # ledger: append, never rewrite earlier rows
    with open(OUT / "ledger.csv", "a", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["S4_beta_2y10y_refresh", "S4", f"2y-10y beta, 2026 daily to {last2.date()}: {beta:.2f} (was {beta_old:.2f})", len(dd), "descriptive", "", "S4", stamp])
        w.writerow(["S4_oos_jobs_20261204", "S4", f"4 Dec jobs day out of sample: actual {a2:+.1f}bp vs joint {preds['joint']:+.1f}, payrolls-only {preds['payrolls_only']:+.1f}, unemployment-only {preds['unemployment_only']:+.1f}", 1, "descriptive", "", "S4", stamp])

    chart(M, oos)
    print(json.dumps(out, indent=1))


def chart(M, oos):
    m = M.sort_values("abs_b_current")
    fig, ax = plt.subplots(figsize=(8.5, 5.6), dpi=200)
    y = np.arange(len(m))
    ax.barh(y, m.b_current, color=["#257de0" if v >= 0 else "#f47230" for v in m.b_current], height=0.6)
    ax.errorbar(m.b_current, y, xerr=[m.b_current - m.ci90_lo, m.ci90_hi - m.b_current], fmt="none", ecolor="#666666", lw=1, capsize=2)
    ax.scatter(m.b_prior, y, color="#191919", s=18, zorder=3, label="prior 36 months (Dec 2020 - Nov 2023)")
    ax.set_yticks(y, [LAB.get(i, i) for i in m.indicator])
    ax.axvline(0, color="#666666", lw=0.8)
    ax.set_title("Unemployment still ranks first for the 2y (-6.8bp per 1-sigma), payrolls a third of 2020-23;\n"
                 f"but on 4 Dec the 2y fell {abs(oos['actual_d2y_bp']):.0f}bp with the payrolls miss, against a joint-model call of {oos['predictions_bp']['joint']:+.1f}bp",
                 loc="left", fontsize=9.5, color="#191919")
    ax.set_xlabel("2-year Treasury yield change per 1-sigma surprise, release-day close-to-close (bp)\n"
                  "bars: Dec 2023 - Nov 2026 with 90% HAC interval; consensus: Investing.com via user pack; fits as of 1 Dec 2026",
                  color="#666666", fontsize=8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="x", color="#e6e6e6", lw=0.6)
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    fig.tight_layout()
    fig.savefig(OUT / "data_surprise_map_dec.png")
    plt.close(fig)


if __name__ == "__main__":
    main()
