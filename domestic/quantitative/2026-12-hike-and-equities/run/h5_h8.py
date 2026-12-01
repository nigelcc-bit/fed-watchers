"""H5-H8 per PREREGISTRATION.md (commit 7470295). Writes outputs/h5_h8_results.json, outputs/fomc_event_panel.csv,
outputs/unscheduled_meetings.csv, outputs/h7_events.csv and appends to the ledger passed in."""
from __future__ import annotations

import json

import numpy as np
import pandas as pd
from scipy import stats

from common import OUT, PACK, PROC, SDATA, SEED, fomc_events, fred, ols_hac, tail_audit, t_fit, yahoo

START, END = pd.Timestamp("1994-02-04"), pd.Timestamp("2026-10-28")


def load(refresh=True):
    y = {s: fred(s, refresh=refresh) for s in ("DGS2", "DGS10", "DFII10", "T10YIE", "DTB3")}
    tgt = pd.concat([fred("DFEDTAR"), fred("DFEDTARU", refresh=refresh)]).sort_index()
    tgt = tgt[~tgt.index.duplicated(keep="last")].dropna()
    spx = yahoo("^GSPC", start="1950-01-01", refresh=refresh)  # keep the shared cache a superset (peak-hawk H3 needs 1950+)
    oas = pd.read_csv(PACK / "3_ice_bofa_spreads" / "ice_bofa_oas_daily_1996_now.csv", parse_dates=["date"]).set_index("date").sort_index()
    fs = pd.read_csv(PACK / "1_factset_earnings_insight" / "factset_earnings_insight_metrics_weekly.csv", parse_dates=["issue_date"]).sort_values("issue_date")
    return y, tgt, spx, oas, fs


def chg(s: pd.Series, d, scale=100.0):
    s = s.dropna()
    if d not in s.index:
        return np.nan
    p = s.loc[: d - pd.Timedelta(days=1)]
    return (s[d] - p.iloc[-1]) * scale if len(p) else np.nan


def event_panel(y, tgt, spx):
    ev = fomc_events()
    sch = ev[ev.scheduled & (ev.decision_date >= START) & (ev.decision_date <= END)].copy()
    ev[~ev.scheduled].to_csv(OUT / "unscheduled_meetings.csv", index=False)
    rows = []
    lspx = np.log(spx)
    for d in sch.decision_date:
        if d not in spx.index:
            continue
        r = float((lspx[d] - lspx.loc[: d - pd.Timedelta(days=1)].iloc[-1]) * 100)
        before = tgt.loc[: d - pd.Timedelta(days=1)].iloc[-1]
        after = tgt.loc[: d + pd.Timedelta(days=3)].iloc[-1]  # next business day (target effective same/next day)
        rows.append(dict(date=d, r_spx=r, d2y=chg(y["DGS2"], d), d10y=chg(y["DGS10"], d), dreal=chg(y["DFII10"], d),
                         dbe=chg(y["T10YIE"], d), hike=int(after > before + 1e-9), cut=int(after < before - 1e-9)))
    return pd.DataFrame(rows).set_index("date")


def h5(P, L):
    D = P.dropna(subset=["r_spx", "d2y"]).copy()
    D["hike_x_d2y"] = D.hike * D.d2y
    names = ["d2y", "hike", "hike_x_d2y"]
    ta, diag, f, t = tail_audit(D.r_spx.values, D[names].values, names, D.index)
    b = ta["d2y"]
    ci = np.asarray(f.conf_int(alpha=0.10))[1]
    L.add("H5_b", "H5", "slope of r_SPX (%) on d2y (bp), OLS-HAC", len(D), b["p_ols"], family="H5-H8")
    L.add("H5_c", "H5", "Hike dummy coefficient", len(D), ta["hike"]["p_ols"], family="H5-H8")
    L.add("H5_d", "H5", "Hike x d2y interaction", len(D), ta["hike_x_d2y"]["p_ols"], family="H5-H8")
    L.add("H5_tail", "H5", f"tail-audit b: OLS {b['b_ols']:.4f} vs t {b['b_t']:.4f}; nu {diag['nu']:.1f}", len(D), b["label"])
    # simple model (no hike terms) for the sizing robustness
    f2 = ols_hac(D.r_spx.values, D[["d2y"]].values)
    return dict(n=len(D), n_hikes=int(D.hike.sum()), coef=ta, diag=diag, sizing_per_10bp=10 * b["b_ols"], sizing_90ci=[10 * ci[0], 10 * ci[1]],
                sizing_t_fit=10 * b["b_t"], slope_simple=float(f2.params[1]), p_simple=float(f2.pvalues[1]), sample=[str(D.index[0].date()), str(D.index[-1].date())])


def h6(P, L):
    D = P.loc["2003-01-02":].dropna(subset=["r_spx", "dreal", "dbe"])
    names = ["dreal", "dbe"]
    ta, diag, f, t = tail_audit(D.r_spx.values, D[names].values, names, D.index)
    R = np.array([0, 1, -1])
    diff = float(R @ np.asarray(f.params))
    se = float(np.sqrt(R @ np.asarray(f.cov_params()) @ R))
    p = float(2 * (1 - stats.norm.cdf(abs(diff / se))))
    diff_t = float(R @ t["b"])
    se_t = float(np.sqrt(R @ t["cov"] @ R))
    p_t = float(2 * (1 - stats.t.cdf(abs(diff_t / se_t), len(D) - 3)))
    L.add("H6_diff", "H6", "bR - bB (real minus breakeven slope), Wald HAC", len(D), p, family="H5-H8")
    L.add("H6_tail", "H6", f"tail-audit diff: OLS {diff:.4f} vs t {diff_t:.4f}", len(D),
          "KILLED" if np.sign(diff) != np.sign(diff_t) else ("WEAK" if (p < 0.05) != (p_t < 0.05) or abs(diff_t - diff) / abs(diff) > 0.25 else "HOLDS"))
    return dict(n=len(D), coef=ta, diag=diag, diff=diff, se=se, p=p, diff_t=diff_t, se_t=se_t, p_t=p_t,
                sample=[str(D.index[0].date()), str(D.index[-1].date())])


def rebuild_eps(fs, spx):
    """Deviation 1 (RESULT.md): the pack's fwd_12m_eps is 0% filled 2018-2023. Rebuild it the way FactSet defines it:
    previous-session S&P 500 close / parsed forward P/E (previous-session close matches spx_close_used exactly in 90% of
    222 issues; rebuilt vs pack values median |error| 0.15%, max 2.6%)."""
    out = fs[["issue_date", "fwd_pe", "fwd_12m_eps", "guidance_breadth"]].copy()
    closes = [spx.loc[: d - pd.Timedelta(days=1)].iloc[-1] for d in out.issue_date]
    out["eps_rebuilt"] = np.array(closes) / out.fwd_pe
    out[["issue_date", "fwd_pe", "fwd_12m_eps", "eps_rebuilt", "guidance_breadth"]].to_parquet(PROC / "hikeeq_factset_fwd_eps_rebuilt.parquet", index=False)
    return out


def h7(P, spx, fs, L):
    rng = np.random.default_rng(SEED)
    fsv = rebuild_eps(fs, spx).rename(columns={"fwd_12m_eps": "fwd_12m_eps_pack"}).rename(columns={"eps_rebuilt": "fwd_12m_eps"})
    L.add("H7_first_run_superseded", "H7", "first H7 run used the pack's sparse fwd_12m_eps (0% filled 2018-2023): momentum 0 for 12 of 17 events, one false +99% jump; invalid, superseded by rebuilt series", 17,
          "superseded (was INCONCLUSIVE, groups 2/15)")

    def mom_at(d):
        a = fsv[fsv.issue_date <= d].dropna(subset=["fwd_12m_eps"])
        b = fsv[fsv.issue_date <= d - pd.Timedelta(days=91)].dropna(subset=["fwd_12m_eps"])
        if not len(a) or not len(b):
            return np.nan
        return a.fwd_12m_eps.iloc[-1] / b.fwd_12m_eps.iloc[-1] - 1

    # momentum series at each issue date (for the expanding median)
    fsv["mom"] = [mom_at(d) for d in fsv.issue_date]
    sessions = spx.index
    E = P.loc["2011-04-21":"2026-08-31"]
    E = E[E.d2y >= 5]
    kept, last = [], None
    for d in E.index:
        pos = sessions.get_loc(d)
        if last is None or pos - last > 21:
            kept.append(d)
            last = pos
        else:
            last = pos
    rows = []
    for d in kept:
        pos = sessions.get_loc(d)
        if pos + 63 >= len(sessions):
            continue
        r63 = spx.iloc[pos + 63] / spx.iloc[pos] - 1
        m = mom_at(d)
        hist = fsv[fsv.issue_date <= d]
        med_m = hist.mom.dropna().median()
        g = hist.guidance_breadth.dropna()
        gb = g.iloc[-1] if len(g) else np.nan
        rows.append(dict(event_date=d.date(), d2y=P.at[d, "d2y"], r_spx_day=P.at[d, "r_spx"], ret63=r63, up63=int(r63 > 0), momentum=m,
                         momentum_exp_median=med_m, above_mom=int(m > med_m), guidance_breadth=gb, gb_exp_median=g.median(), above_gb=int(gb > g.median())))
    X = pd.DataFrame(rows)
    full_med = fsv.mom.dropna().median()
    X["above_mom_fullsample_median"] = (X.momentum > full_med).astype(int)
    X.to_csv(OUT / "h7_events.csv", index=False, float_format="%.5f")

    def compare(col, label):
        a, b = X[X[col] == 1], X[X[col] == 0]
        ca, na, cb, nb = int(a.up63.sum()), len(a), int(b.up63.sum()), len(b)
        da, db = rng.beta(1 + ca, 1 + na - ca, 200000), rng.beta(1 + cb, 1 + nb - cb, 200000)
        diff = da - db
        r = dict(label=label, above_c=ca, above_n=na, below_c=cb, below_n=nb, above_post_mean=(1 + ca) / (2 + na), below_post_mean=(1 + cb) / (2 + nb),
                 above_90=[float(np.quantile(da, .05)), float(np.quantile(da, .95))], below_90=[float(np.quantile(db, .05)), float(np.quantile(db, .95))],
                 p_above_gt_below=float((diff > 0).mean()), diff_90=[float(np.quantile(diff, .05)), float(np.quantile(diff, .95))])
        if min(na, nb) < 8:
            r["verdict"] = "INCONCLUSIVE (effective N < 8 in a group)"
        elif r["diff_90"][0] > 0:
            r["verdict"] = "HOLDS"
        elif 0.75 <= r["p_above_gt_below"] <= 0.95:
            r["verdict"] = "WEAK"
        else:
            r["verdict"] = "KILLED"
        L.add(f"H7_{col}", "H7", f"P(63d up) above vs below median ({label}): {ca}/{na} vs {cb}/{nb}", na + nb,
              f"P(above>below) {r['p_above_gt_below']:.3f} -> {r['verdict']}")
        return r

    out = dict(raw_events=int(len(E)), effective_n=int(len(X)), events_dropped_no_63d=int(len(kept) - len(X)),
               primary=compare("above_mom", "FactSet earnings momentum, expanding median"),
               rob_guidance=compare("above_gb", "guidance_breadth, expanding median"),
               rob_fullsample=compare("above_mom_fullsample_median", "momentum, full-sample median (look-ahead)"),
               up63_overall=[int(X.up63.sum()), int(len(X))])
    return out


def h8(P, oas, spx, L):
    hy = oas["HY_OAS"].dropna()
    cb = oas["CCC_minus_BB"].dropna()
    rows = []
    for d in P.loc["1997-01-01":].index:
        for name, s in (("hy", hy), ("cccbb", cb)):
            pass
        idx = hy.index
        pos = idx.searchsorted(d, side="right") - 1
        if pos < 1 or pos + 20 >= len(idx):
            continue
        t0, t20, tm1 = idx[pos], idx[pos + 20], idx[pos - 1]
        row = dict(date=d, d2y=P.at[d, "d2y"], r_spx=P.at[d, "r_spx"], dhy_20=(hy[t20] - hy[t0]) * 100, dhy_day=(hy[t0] - hy[tm1]) * 100 if t0 == d else np.nan)
        if t0 in cb.index and t20 in cb.index:
            row["dcccbb_20"] = (cb[t20] - cb[t0]) * 100
        rows.append(row)
    D = pd.DataFrame(rows).set_index("date").dropna(subset=["d2y"])
    res = {}
    for col, tid in (("dhy_20", "H8_HY"), ("dcccbb_20", "H8_CCCBB")):
        Z = D.dropna(subset=[col])
        ta, diag, f, t = tail_audit(Z[col].values, Z[["d2y"]].values, ["d2y"], Z.index)
        L.add(tid, "H8", f"slope of {col} (bp over (t,t+20]) on d2y (bp), OLS-HAC", len(Z), ta["d2y"]["p_ols"], family="H5-H8")
        L.add(tid + "_tail", "H8", f"tail-audit: OLS {ta['d2y']['b_ols']:.4f} vs t {ta['d2y']['b_t']:.4f}", len(Z), ta["d2y"]["label"])
        res[col] = dict(n=len(Z), coef=ta, diag=diag, sample=[str(Z.index[0].date()), str(Z.index[-1].date())])
    Z = D.dropna(subset=["dhy_day", "r_spx"])
    ta, diag, f, t = tail_audit(Z.dhy_day.values, Z[["r_spx"]].values, ["r_spx"], Z.index)
    L.add("H8_beta", "H8", f"credit-to-equity beta, FOMC-day dHY (bp) per 1% S&P: OLS {ta['r_spx']['b_ols']:.2f} vs t {ta['r_spx']['b_t']:.2f}", len(Z), ta["r_spx"]["label"])
    res["credit_equity_beta"] = dict(n=len(Z), coef=ta, diag=diag)
    D.to_csv(OUT / "h8_event_windows.csv", float_format="%.4f")
    return res


def verdicts(R, bh):
    c = R["h5"]["coef"]
    b, cc, dd = c["d2y"], c["hike"], c["hike_x_d2y"]
    b_sig = b["b_ols"] < 0 and bh["H5_b"] < 0.10
    if cc["b_ols"] < 0 and bh["H5_c"] < 0.10:
        v5 = "KILLED"
    elif not (b["b_ols"] < 0 and (b["p_ols"] < 0.05 or b["p_t"] < 0.05)):
        v5 = "KILLED"
    elif b_sig and b["label"] == "HOLDS" and bh["H5_c"] >= 0.10 and bh["H5_d"] >= 0.10:
        v5 = "HOLDS"
    else:
        v5 = "WEAK"
    h6 = R["h6"]
    if h6["diff"] >= 0 or (h6["p"] >= 0.05 and h6["p_t"] >= 0.05):
        v6 = "KILLED"
    elif bh["H6_diff"] < 0.10 and h6["p_t"] < 0.05 and abs(h6["diff_t"] - h6["diff"]) / abs(h6["diff"]) <= 0.25:
        v6 = "HOLDS"
    else:
        v6 = "WEAK"
    v7 = R["h7"]["primary"]["verdict"]
    hy = R["h8"]["dhy_20"]["coef"]["d2y"]
    cb = R["h8"]["dcccbb_20"]["coef"]["d2y"]
    if hy["b_ols"] <= 0 or (hy["p_ols"] >= 0.05 and hy["p_t"] >= 0.05):
        v8 = "WEAK" if (cb["b_ols"] > 0 and bh["H8_CCCBB"] < 0.10) else "KILLED"
    elif bh["H8_HY"] < 0.10 and hy["label"] == "HOLDS":
        v8 = "HOLDS"
    else:
        v8 = "WEAK"
    return dict(H5=v5, H6=v6, H7=v7, H8=v8)


def run(L, refresh=True):
    y, tgt, spx, oas, fs = load(refresh)
    P = event_panel(y, tgt, spx)
    P.to_csv(OUT / "fomc_event_panel.csv", float_format="%.5f")
    P.reset_index().to_parquet(PROC / "hikeeq_fomc_event_panel.parquet", index=False)
    R = dict(n_scheduled_events=int(len(P)), n_hikes=int(P.hike.sum()))
    R["h5"] = h5(P, L)
    R["h6"] = h6(P, L)
    R["h7"] = h7(P, spx, fs, L)
    R["h8"] = h8(P, oas, spx, L)
    bh = L.bh("H5-H8")
    R["bh"] = bh
    R["verdicts"] = verdicts(R, bh)
    (OUT / "h5_h8_results.json").write_text(json.dumps(R, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o)))
    return R, P
