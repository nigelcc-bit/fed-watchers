"""Section 4 data-surprise map (PREREGISTRATION.md). d2y on release days regressed on surprise_z_rolling36, per release,
current 36m vs prior 36m vs full sample; t-fit and drop-largest robustness; same-day joint fits; BH within this family.
Outputs: outputs/data_surprise_map.csv, outputs/data_surprise_upcoming.csv, outputs/data_surprise_map.png, outputs/surprise_fits.json."""
from __future__ import annotations

import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

from common import OUT, PACK, PROC, bh_adjust, fred, ols_hac, t_fit

CUR = (pd.Timestamp("2023-12-01"), pd.Timestamp("2026-11-30"))
PRI = (pd.Timestamp("2020-12-01"), pd.Timestamp("2023-11-30"))
WATCH = ["JOLTS_Job_Openings", "ISM_Manufacturing_PMI", "ISM_Services_PMI", "Nonfarm_Payrolls"]


def releases():
    d = pd.read_csv(PACK / "2_consensus_vs_actual" / "ALL_consensus_vs_actual_long.csv", parse_dates=["release_date_ET"])
    return d


def with_d2y(d, dgs2):
    s = dgs2.dropna()
    out = []
    for r in d.itertuples():
        t = r.release_date_ET
        if t not in s.index:
            out.append(np.nan)
            continue
        p = s.loc[: t - pd.Timedelta(days=1)]
        out.append((s[t] - p.iloc[-1]) * 100 if len(p) else np.nan)
    d = d.copy()
    d["d2y"] = out
    return d


def fit(sub):
    sub = sub.dropna(subset=["d2y", "surprise_z_rolling36"])
    if len(sub) < 6:
        return dict(n=len(sub))
    f = ols_hac(sub.d2y.values, sub[["surprise_z_rolling36"]].values)
    b, se = float(np.asarray(f.params)[1]), float(np.asarray(f.bse)[1])
    t = t_fit(sub.d2y.values, sub[["surprise_z_rolling36"]].values)
    k = sub.surprise_z_rolling36.abs().idxmax()
    s2 = sub.drop(index=k)
    f2 = ols_hac(s2.d2y.values, s2[["surprise_z_rolling36"]].values)
    return dict(n=len(sub), b=b, se=se, p=float(np.asarray(f.pvalues)[1]), ci90=[b - 1.645 * se, b + 1.645 * se], a=float(np.asarray(f.params)[0]),
                b_t=float(t["b"][1]), se_t=float(t["se"][1]), nu=t["nu"], b_drop_largest=float(np.asarray(f2.params)[1]))


def run(L):
    dgs2, dgs10 = fred("DGS2"), fred("DGS10")
    d = with_d2y(releases(), dgs2)
    hist = d.dropna(subset=["actual", "consensus", "surprise_z_rolling36"])
    rows, fits = [], {}
    for ind, g in hist.groupby("indicator"):
        full = fit(g)
        cur = fit(g[(g.release_date_ET >= CUR[0]) & (g.release_date_ET <= CUR[1])])
        pri = fit(g[(g.release_date_ET >= PRI[0]) & (g.release_date_ET <= PRI[1])])
        fits[ind] = dict(full=full, current=cur, prior=pri)
        sgn = np.sign(full.get("b", 1.0)) or 1.0  # sign-adjust so "matters more" means a larger hawkish response
        if cur.get("n", 0) < 12 or "b" not in pri:
            verdict, z, p = "INCONCLUSIVE", np.nan, np.nan
        else:
            z = sgn * (cur["b"] - pri["b"]) / np.sqrt(cur["se"] ** 2 + pri["se"] ** 2)
            p = float(2 * (1 - stats.norm.cdf(abs(z))))
            verdict = "HOLDS" if z > 1.96 else ("WEAK" if z > 0 else "KILLED")
        rows.append(dict(indicator=ind, n_current=cur.get("n"), b_current=cur.get("b"), ci90_lo=cur.get("ci90", [np.nan])[0], ci90_hi=cur.get("ci90", [np.nan, np.nan])[1],
                         p_current=cur.get("p"), b_current_tfit=cur.get("b_t"), b_current_drop_largest=cur.get("b_drop_largest"),
                         n_prior=pri.get("n"), b_prior=pri.get("b"), b_full=full.get("b"), n_full=full.get("n"), z_diff=z, p_diff=p, verdict=verdict))
    M = pd.DataFrame(rows)
    ok = M.p_diff.notna()
    M.loc[ok, "bh_p_diff"] = bh_adjust(M.loc[ok, "p_diff"].values)
    M["abs_b_current"] = M.b_current.abs()
    M = M.sort_values("abs_b_current", ascending=False)
    M["rank_current"] = np.arange(1, len(M) + 1)
    M["rank_prior"] = M.b_prior.abs().rank(ascending=False).astype("Int64")
    for r in M.itertuples():
        L.add(f"S4_{r.indicator}", "S4", f"d2y per 1-sigma surprise, current 36m: {r.b_current:+.2f}bp (prior {r.b_prior:+.2f}); {r.verdict}",
              r.n_current, float(r.p_diff) if pd.notna(r.p_diff) else "n/a", family="S4")
    # same-day joint fits (current window)
    joint = {}
    cw = hist[(hist.release_date_ET >= CUR[0]) & (hist.release_date_ET <= CUR[1])]
    for name, pair in (("NFP+Unemployment", ("Nonfarm_Payrolls", "Unemployment_Rate")), ("CPI MoM+Core CPI MoM", ("CPI_MoM", "Core_CPI_MoM"))):
        w = cw[cw.indicator.isin(pair)].pivot_table(index="release_date_ET", columns="indicator", values="surprise_z_rolling36")
        w = w.join(cw.groupby("release_date_ET").d2y.first()).dropna()
        if len(w) >= 12:
            f = ols_hac(w.d2y.values, w[list(pair)].values)
            joint[name] = dict(n=len(w), **{k: dict(b=float(np.asarray(f.params)[i + 1]), p=float(np.asarray(f.pvalues)[i + 1])) for i, k in enumerate(pair)})
            L.add(f"S4_joint_{name}", "S4", f"joint same-day fit: " + "; ".join(f"{k} {joint[name][k]['b']:+.2f}bp" for k in pair), len(w), "descriptive")
    # 2y-10y beta, 2026 daily
    dd = pd.concat({"y2": dgs2, "y10": dgs10}, axis=1).dropna().loc["2026-01-01":].diff().dropna() * 100
    fb = ols_hac(dd.y10.values, dd[["y2"]].values)
    beta = float(np.asarray(fb.params)[1])
    L.add("S4_beta_2y10y", "S4", f"2y-10y beta, 2026 daily: {beta:.2f}", len(dd), "descriptive")
    # upcoming releases this week
    up = d[d.actual.isna() & d.consensus.notna() & (d.release_date_ET >= "2026-11-30") & (d.release_date_ET <= "2026-12-12")]
    U = []
    for r in up.itertuples():
        c = fits.get(r.indicator, {}).get("current", {})
        prev = hist[hist.indicator == r.indicator].sort_values("release_date_ET").surprise.tail(36)
        U.append(dict(indicator=r.indicator, release_date_ET=str(r.release_date_ET.date()), release_time_ET=r.release_datetime_ET[-5:], consensus=r.consensus,
                      consensus_raw=r.forecast_raw, sd_last36_surprise=float(prev.std()), d2y_per_1sigma_bp=c.get("b"), ci90=c.get("ci90"),
                      d10y_per_1sigma_bp=c.get("b") * beta if c.get("b") is not None else None, n_current=c.get("n")))
    Up = pd.DataFrame(U)
    M.to_csv(OUT / "data_surprise_map.csv", index=False, float_format="%.4f")
    Up.to_csv(OUT / "data_surprise_upcoming.csv", index=False, float_format="%.4f")
    M.to_parquet(PROC / "hikeeq_data_surprise_map.parquet", index=False)
    (OUT / "surprise_fits.json").write_text(json.dumps(dict(fits=fits, joint=joint, beta_2y10y_2026=beta, windows=dict(current=[str(x.date()) for x in CUR], prior=[str(x.date()) for x in PRI])), indent=1, default=float))
    chart(M)
    return dict(map=M, upcoming=Up, joint=joint, beta=beta)


def chart(M):
    lab = {"ISM_Manufacturing_PMI": "ISM manufacturing", "ISM_Services_PMI": "ISM services", "Nonfarm_Payrolls": "Nonfarm payrolls", "Unemployment_Rate": "Unemployment rate",
           "CPI_MoM": "CPI m/m", "Core_CPI_MoM": "Core CPI m/m", "CPI_YoY": "CPI y/y", "Core_CPI_YoY": "Core CPI y/y", "JOLTS_Job_Openings": "JOLTS openings"}
    m = M.sort_values("abs_b_current")
    fig, ax = plt.subplots(figsize=(8.5, 5.2), dpi=200)
    y = np.arange(len(m))
    ax.barh(y, m.b_current, color=["#257de0" if v >= 0 else "#f47230" for v in m.b_current], height=0.6)
    ax.errorbar(m.b_current, y, xerr=[m.b_current - m.ci90_lo, m.ci90_hi - m.b_current], fmt="none", ecolor="#666666", lw=1, capsize=2)
    ax.scatter(m.b_prior, y, color="#191919", s=18, zorder=3, label="prior 36 months")
    ax.set_yticks(y, [lab.get(i, i) for i in m.indicator])
    ax.axvline(0, color="#666666", lw=0.8)
    top = M.iloc[0]
    ax.set_title(f"{lab.get(top.indicator, top.indicator)} moves the 2y most now: {top.b_current:+.1f}bp per 1-sigma surprise\n"
                 "(bars: last 36 months with 90% interval; dots: prior 36 months; release-day close-to-close)", loc="left", fontsize=9.5, color="#191919")
    ax.set_xlabel("2-year Treasury yield change per 1-sigma surprise (bp)", color="#666666")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="x", color="#e6e6e6", lw=0.6)
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    fig.tight_layout()
    fig.savefig(OUT / "data_surprise_map.png")
    plt.close(fig)
