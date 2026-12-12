"""Hiking into supply: H1-H5 per PREREGISTRATION.md. Run from repo root or anywhere."""
import json, sys, datetime as dt
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[4]
STUDY = Path(__file__).resolve().parents[1]
OUT = STUDY / "outputs"; OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(ROOT / "domestic/quantitative/2026-12-hike-and-equities/run"))
from common import tail_audit, bh_adjust, nw_lag, ols_hac  # noqa: E402

TS = dt.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
LEDGER = []
def log(tid, hyp, statn, n, p, fam):
    LEDGER.append(dict(test_id=tid, hypothesis=hyp, statistic=statn, n=n, p_or_posterior=p, bh_p=np.nan, family=fam, timestamp=TS))

def fredcsv(sid):
    d = pd.read_csv(ROOT / f"data/raw/fred/{sid}.csv"); d.columns = ["date", sid]
    d["date"] = pd.to_datetime(d["date"]); return pd.to_numeric(d.set_index("date")[sid], errors="coerce").dropna()

# ---------- SF Fed ----------
sf = pd.read_csv(ROOT / "data/raw/pce_supply_demand_wages/1_sf_fed_supply_demand_pce/sf_fed_supply_demand_pce_tidy_1969_present.csv")
sf["date"] = pd.PeriodIndex(sf["date"].astype(str).str.strip(), freq="M")
sf = sf.set_index("date").sort_index()
m = pd.DataFrame({
    "D": sf["Demand-driven Inflation (core, y/y)"], "S": sf["Supply-driven Inflation (core, y/y)"],
    "A": sf["Ambiguous (core, y/y)"], "T": sf["Total (core, y/y)"], "T3": sf["Total (core, 3m avg of annualized m/m)"]}).dropna(subset=["T"])
m["s"] = m["S"] / m["T"]
SMED = float(m["s"].median())
last = m.index[-1]
R = {"supply_share_median": SMED, "sample": [str(m.index[0]), str(last)], "n_months": len(m)}

# ---------- H1 ----------
band = m[(m["T"] >= 1.75) & (m["T"] <= 2.25)]
Dn = m["D"]
def pct(x, s): return float((s <= x).mean() * 100)
h1 = dict(
    D_latest=float(Dn.iloc[-1]), S_latest=float(m["S"].iloc[-1]), A_latest=float(m["A"].iloc[-1]), T_latest=float(m["T"].iloc[-1]),
    s_latest=float(m["s"].iloc[-1]), D_chg_3m=float(Dn.iloc[-1] - Dn.loc[last - 3]), D_chg_6m=float(Dn.iloc[-1] - Dn.loc[last - 6]),
    D_pct_1969=pct(Dn.iloc[-1], Dn), D_pct_1994=pct(Dn.iloc[-1], Dn[Dn.index >= pd.Period("1994-01", "M")]),
    S_pct_1969=pct(m["S"].iloc[-1], m["S"]), A_pct_1969=pct(m["A"].iloc[-1], m["A"]), s_pct_1969=pct(m["s"].iloc[-1], m["s"]),
    band_n=len(band), band_mean_D=float(band["D"].mean()), band_p10=float(band["D"].quantile(.1)), band_p90=float(band["D"].quantile(.9)),
    D_last4=[float(x) for x in Dn.iloc[-4:]], rising_3=bool((Dn.diff().iloc[-3:] > 0).all()))
if h1["D_latest"] >= h1["band_mean_D"] or h1["rising_3"]: h1["reading"] = "(b) persistent demand"
elif h1["D_chg_3m"] < 0: h1["reading"] = "(a) supply-driven and fading"
else: h1["reading"] = "mixed"
R["H1"] = h1

# ---------- H2 ----------
def fall6(T):
    v = T.values; out = np.full(len(v), np.nan)
    for i in range(len(v) - 6):
        out[i] = float(np.min(v[i + 1:i + 7]) <= v[i] - 0.3)
    return pd.Series(out, index=T.index)

def thin(idx_mask, gap=6):
    kept, nxt = [], -1
    for i, f in enumerate(idx_mask):
        if f and i >= nxt: kept.append(i); nxt = i + gap
    return kept

def beta_card(c, n, p0, a=1.0, b=1.0):
    post = stats.beta(a + c, b + n - c)
    hw = np.sqrt(np.log(2 / 0.10) / (2 * n)) if n else np.nan
    gap = abs(c / n - p0) if n else np.nan
    nstar = np.log(2 / 0.10) / (2 * gap ** 2) if n and gap > 0 else np.inf
    lo, hi = post.ppf(.05), post.ppf(.95)
    pgt = 1 - post.cdf(p0)
    if n < 5: lab = "INCONCLUSIVE"
    elif lo > p0: lab = "HOLDS"
    elif 0.75 <= pgt <= 0.95: lab = "WEAK"
    else: lab = "KILLED"
    return dict(c=int(c), n=int(n), raw=c / n if n else np.nan, post_mean=float(post.mean()), ci90=[float(lo), float(hi)],
                p_gt_base=float(pgt), hoeffding_hw=float(hw), events_to_settle=float(max(nstar - n, 0)) if np.isfinite(nstar) else None, label=lab)

def h2_run(T, T3, s, D, tag):
    df = pd.DataFrame({"T": T, "T3": T3, "s": s, "D": D}).dropna(subset=["T", "T3", "s"])
    df["y"] = fall6(df["T"]); df["Dchg3"] = df["D"] - df["D"].shift(3)
    df["A"] = (df["s"] > SMED) & (df["T3"] < df["T"]); df["B"] = df["A"] & (df["Dchg3"] > 0)
    today = {"A": bool(df["A"].iloc[-1]), "B": bool(df["B"].iloc[-1]), "month": str(df.index[-1])}
    ev = df.dropna(subset=["y"])
    p0 = float(ev["y"].mean())
    kept_all = thin(np.ones(len(ev), bool)); p0_thin = float(ev["y"].iloc[kept_all].mean())
    res = dict(tag=tag, n_months=len(ev), span=[str(ev.index[0]), str(ev.index[-1])], base=p0, base_thinned=p0_thin, today=today)
    for cond in ["A", "B"]:
        sub = ev[ev[cond]]; k = thin(ev[cond].values)
        yk = ev["y"].iloc[k]; c, n = int(yk.sum()), len(yk)
        card = beta_card(c, n, p0)
        sk = beta_card(c, n, p0, a=10 * p0, b=10 * (1 - p0))
        pval = float(stats.binomtest(c, n, p0).pvalue) if n else np.nan
        craw, nraw = int(sub["y"].sum()), len(sub)
        scaled = beta_card(craw * n / nraw, n, p0) if nraw else None
        res[cond] = dict(raw_all=[craw, nraw], thinned=card, skeptical=sk, p_binom=pval, scaled=scaled, kept_dates=[str(ev.index[i]) for i in k])
    return res

R["H2"] = h2_run(m["T"], m["T3"], m["s"], m["D"], "core PCE (SF Fed total)")
for cond in ["A", "B"]:
    r = R["H2"][cond]
    log(f"H2_{cond}", "H2", f"P(core y/y falls >=0.3pp in 6m | cond {cond}) vs base {R['H2']['base']:.3f}, thinned, exact binomial",
        r["thinned"]["n"], r["p_binom"], "BH9")
    log(f"H2_{cond}_posterior", "H2", "posterior mean, Beta(1,1), thinned", r["thinned"]["n"], r["thinned"]["post_mean"], "desc")
# robustness
med = fredcsv("MEDCPIM094SFRBCLE"); med.index = med.index.to_period("M")
med_yy = (med / med.shift(12) - 1) * 100; med_3 = ((med / med.shift(3)) ** 4 - 1) * 100
R["H2_rob_median_cpi"] = h2_run(med_yy, med_3, m["s"], m["D"], "median CPI")
tm12 = fredcsv("PCETRIM12M159SFRBDAL"); tm12.index = tm12.index.to_period("M")
tm1 = fredcsv("PCETRIM1M158SFRBDAL"); tm1.index = tm1.index.to_period("M")
R["H2_rob_trimmed"] = h2_run(tm12, tm1.rolling(3).mean(), m["s"], m["D"], "trimmed-mean PCE")
for k in ["H2_rob_median_cpi", "H2_rob_trimmed"]:
    for cond in ["A", "B"]:
        r = R[k][cond]; log(f"{k}_{cond}", "H2", f"robustness {R[k]['tag']}, exact binomial vs base {R[k]['base']:.3f}", r["thinned"]["n"], r["p_binom"], "robust")

# ---------- H3 ----------
pan = pd.read_parquet(ROOT / "data/processed/hikeeq_fomc_event_panel.parquet")
pan["date"] = pd.to_datetime(pan["date"]); pan = pan.sort_values("date").reset_index(drop=True)
def s_lag(d): return m["s"].get(pd.Period(d, "M") - 2, np.nan)
pan["s"] = pan["date"].map(s_lag)
def audit_block(y, X, names, dates):
    out, diag, f, t = tail_audit(y, X, names, dates)
    return out, diag, f
def h3(df, xs, inter, tag):
    df = df.dropna(subset=["r_spx", "s"] + xs).copy()
    df["s_c"] = df["s"] - df["s"].mean()
    cols = xs + ["s_c"]
    for x in inter: df[f"{x}_x_s"] = df[x] * df["s_c"]; cols.append(f"{x}_x_s")
    y = df["r_spx"].values; X = df[cols].values
    out, diag, f = audit_block(y, X, cols, pd.DatetimeIndex(df["date"]))
    ci = f.conf_int(alpha=0.10)
    ci = np.asarray(ci)
    names = ["const"] + cols
    for i, nm in enumerate(names): out[nm]["ci90_ols"] = [float(ci[i, 0]), float(ci[i, 1])]
    hi = df["s"] > SMED
    sc_hi = float(df.loc[hi, "s_c"].mean()); sc_lo = float(df.loc[~hi, "s_c"].mean())
    res = dict(tag=tag, n=len(df), span=[str(df["date"].min().date()), str(df["date"].max().date())], coefs=out, diag=diag,
               s_mean=float(df["s"].mean()), n_supply=int(hi.sum()), n_demand=int((~hi).sum()), sc_supply=sc_hi, sc_demand=sc_lo)
    if "d2y" in xs:
        b, d = out["d2y"]["b_ols"], out["d2y_x_s"]["b_ols"]
        V = np.asarray(f.cov_params()); ib, idd = names.index("d2y"), names.index("d2y_x_s")
        for lab, sc in [("supply", sc_hi), ("demand", sc_lo)]:
            g = np.zeros(len(names)); g[ib] = 10; g[idd] = 10 * sc
            est = float(g @ np.asarray(f.params)); se = float(np.sqrt(g @ V @ g))
            res[f"per10bp_{lab}"] = dict(est=est, ci90=[est - 1.645 * se, est + 1.645 * se])
        # split regressions for chart
        for lab, mask in [("supply", hi), ("demand", ~hi)]:
            ff = ols_hac(df.loc[mask, "r_spx"].values, df.loc[mask, ["d2y"]].values)
            res[f"split_{lab}"] = dict(n=int(mask.sum()), per10bp=float(10 * ff.params[1]), se10=float(10 * ff.bse[1]))
    return res, df
R["H3a"], h3a_df = h3(pan, ["d2y"], ["d2y"], "S&P on d2y x supply share, 1994+")
c = R["H3a"]["coefs"]["d2y_x_s"]
log("H3_a", "H3", "d2y x s_c interaction, OLS-HAC", R["H3a"]["n"], c["p_ols"], "BH9")
log("H3_a_tfit", "H3", "d2y x s_c interaction, t-fit", R["H3a"]["n"], c["p_t"], "tail")
R["H3b"], _ = h3(pan, ["dreal", "dbe"], ["dreal", "dbe"], "S&P on dreal, dbe x supply share, 2003+")
for nm, tid, fam in [("dreal_x_s", "H3_b", "BH9"), ("dbe_x_s", "H3_b_dbe", "desc")]:
    cc = R["H3b"]["coefs"][nm]
    log(tid, "H3", f"{nm} interaction, OLS-HAC", R["H3b"]["n"], cc["p_ols"], fam)
    log(tid + "_tfit", "H3", f"{nm} interaction, t-fit", R["H3b"]["n"], cc["p_t"], "tail")

# ---------- H4 ----------
tgt = pd.concat([fredcsv("DFEDTAR")[:"2008-12-15"], fredcsv("DFEDTARU")["2008-12-16":]])
dtg = tgt.diff()
hikes_all = dtg[dtg > 0].index
nfci = fredcsv("NFCI")
ice = pd.read_csv(ROOT / "data/raw/factset_consensus_ice_crwv/3_ice_bofa_spreads/ice_bofa_oas_daily_1996_now.csv", parse_dates=["date"])
hy = ice.set_index("date")["HY_OAS"].dropna().sort_index()
HY_UNITS = "pct" if hy.median() < 50 else "bp"
hy_bp = hy * 100 if HY_UNITS == "pct" else hy
R["hy_units_raw"] = HY_UNITS; R["ice_hy_span"] = [str(hy.index[0].date()), str(hy.index[-1].date())]

def nfci_chg(d, w):
    pre = nfci[:d]
    if not len(pre): return np.nan
    t0 = pre.index[-1]; t1 = t0 + pd.Timedelta(weeks=w)
    if t1 > nfci.index[-1]: return np.nan
    return float(nfci.get(t1, np.nan) - pre.iloc[-1])
def hy_chg(d, k=20):
    pre = hy_bp[:d - pd.Timedelta(days=1)]
    post = hy_bp[d:]
    if not len(pre) or len(post) < k + 1 or d < hy_bp.index[0] + pd.Timedelta(days=3): return np.nan
    # 20th session after the event day: event day is session 0 if trading
    i0 = 0 if post.index[0] == d else -1
    j = i0 + k
    if j >= len(post): return np.nan
    return float(post.iloc[j] - pre.iloc[-1])
def nfci_path(d, wmax=12):
    pre = nfci[:d]; t0 = pre.index[-1]
    return [float(nfci.get(t0 + pd.Timedelta(weeks=w), np.nan) - pre.iloc[-1]) for w in range(wmax + 1)]

def build(events, tag):
    rows = []
    for d in events:
        rows.append(dict(date=d, s=s_lag(d), nfci4=nfci_chg(d, 4), nfci8=nfci_chg(d, 8), hy20=hy_chg(d)))
    df = pd.DataFrame(rows); df["supply"] = (df["s"] > SMED).astype(float)
    df.to_csv(OUT / f"h4_events_{tag}.csv", index=False)
    return df

hk = [d for d in hikes_all if pd.Timestamp("1994-02-04") <= d <= pd.Timestamp("2026-09-30")]
hawk = list(pan.loc[pan["d2y"] >= 5, "date"])
H4 = {}
for tag, ev in [("hikes", hk), ("hawk", hawk)]:
    df = build(ev, tag)
    H4[tag] = {"n_events": len(df), "n_supply": int(df.supply.sum()), "n_demand": int((1 - df.supply).sum())}
    for out_ in ["nfci4", "nfci8", "hy20"]:
        d2 = df.dropna(subset=[out_, "s"]).sort_values("date")
        y = d2[out_].values; X = d2[["supply"]].values
        res, diag, f, t = tail_audit(y, X, ["supply"], pd.DatetimeIndex(d2["date"]))
        ci = np.asarray(f.conf_int(alpha=0.10))[1]
        g = res["supply"]
        means = d2.groupby("supply")[out_].mean().to_dict()
        # small-sample: P(stress rises) by regime on thinned events
        gap = 56 if out_.startswith("nfci") else 28
        ss = {}
        for reg, lab in [(1.0, "supply"), (0.0, "demand")]:
            sub = d2[d2.supply == reg].reset_index(drop=True)
            kept, last_d = [], None
            for i, r in sub.iterrows():
                if last_d is None or (r["date"] - last_d).days >= gap: kept.append(i); last_d = r["date"]
            yk = sub.loc[kept, out_]
            ss[lab] = dict(n_raw=len(sub), n_eff=len(kept), up=int((yk > 0).sum()), mean_thinned=float(yk.mean()) if len(yk) else np.nan)
        base_up = float((d2[out_] > 0).mean())
        for lab in ss:
            ss[lab]["card"] = beta_card(ss[lab]["up"], ss[lab]["n_eff"], base_up)
        # difference posterior P(supply rate > demand rate)
        rng = np.random.default_rng(7)
        a = rng.beta(1 + ss["supply"]["up"], 1 + ss["supply"]["n_eff"] - ss["supply"]["up"], 200000)
        b = rng.beta(1 + ss["demand"]["up"], 1 + ss["demand"]["n_eff"] - ss["demand"]["up"], 200000)
        H4[tag][out_] = dict(n=len(d2), g_ols=g["b_ols"], se_ols=g["se_ols"], p_ols=g["p_ols"], ci90=[float(ci[0]), float(ci[1])],
                             g_t=g["b_t"], p_t=g["p_t"], label=g["label"], diag=diag,
                             mean_supply=means.get(1.0), mean_demand=means.get(0.0), small_sample=ss, base_up=base_up,
                             p_supply_gt_demand=float((a > b).mean()), diff_ci90=[float(np.quantile(a - b, .05)), float(np.quantile(a - b, .95))])
        fam = "BH9" if (tag, out_) in [("hikes", "nfci4"), ("hikes", "nfci8"), ("hikes", "hy20"), ("hawk", "nfci8"), ("hawk", "hy20")] else "desc"
        log(f"H4_{tag}_{out_}", "H4", f"supply-regime dummy, {out_} after {tag}, OLS-HAC", len(d2), g["p_ols"], fam)
        log(f"H4_{tag}_{out_}_tfit", "H4", f"supply-regime dummy, {out_} after {tag}, t-fit", len(d2), g["p_t"], "tail")
# NFCI paths for chart 5
paths = []
for d in hk:
    p = nfci_path(d); paths.append(dict(date=str(d.date()), supply=float(s_lag(d) > SMED), **{f"w{w}": v for w, v in enumerate(p)}))
pd.DataFrame(paths).to_csv(OUT / "h4_nfci_paths_hikes.csv", index=False)
# secondary 1983+ hikes NFCI
hk83 = [d for d in hikes_all if pd.Timestamp("1983-01-01") <= d <= pd.Timestamp("2026-09-30")]
df83 = build(hk83, "hikes1983")
for out_ in ["nfci4", "nfci8"]:
    d2 = df83.dropna(subset=[out_, "s"]); f = ols_hac(d2[out_].values, d2[["supply"]].values)
    H4.setdefault("hikes1983", {})[out_] = dict(n=len(d2), g=float(f.params[1]), p=float(f.pvalues[1]))
    log(f"H4_hikes1983_{out_}", "H4", f"secondary 1983+ hikes, supply dummy, {out_}", len(d2), float(f.pvalues[1]), "robust")
R["H4"] = H4

# ---------- H5 ----------
w = pd.read_csv(ROOT / "data/raw/pce_supply_demand_wages/2_atlanta_fed_wage_growth_tracker/atlanta_fed_wage_growth_tracker_overall_and_subgroups.csv")
w["date"] = pd.to_datetime(w["date"].astype(str).str.strip()).dt.to_period("M"); w = w.set_index("date").sort_index()
W = pd.DataFrame({"overall": pd.to_numeric(w["Overall (3ma)"], errors="coerce"),
                  "premium": pd.to_numeric(w["Job Switcher (12ma)"], errors="coerce") - pd.to_numeric(w["Job Stayer (12ma)"], errors="coerce")})
W = W[W.index >= pd.Period("1997-01", "M")]
H5 = {}
for col in ["overall", "premium"]:
    lv, ch = [], []
    for k in range(13):
        x = W[col].shift(k).reindex(m.index); dfp = pd.concat([x, m["D"]], axis=1).dropna()
        lv.append(dict(lag=k, r=float(dfp.corr().iloc[0, 1]), n=len(dfp)))
        x12 = (W[col] - W[col].shift(12)).shift(k).reindex(m.index); D12 = m["D"] - m["D"].shift(12)
        dfc = pd.concat([x12, D12], axis=1).dropna()
        ch.append(dict(lag=k, r=float(dfc.corr().iloc[0, 1]), n=len(dfc)))
    lastv = W[col].dropna()
    H5[col] = dict(levels=lv, changes12=ch, latest=float(lastv.iloc[-1]), latest_month=str(lastv.index[-1]), pct_1997=pct(lastv.iloc[-1], lastv))
R["H5"] = H5
W.join(m[["D"]], how="left").to_csv(OUT / "h5_wages_vs_demand.csv")

# ---------- BH + ledger ----------
L = pd.DataFrame(LEDGER)
fam = L["family"] == "BH9"
assert fam.sum() == 9, fam.sum()
L.loc[fam, "bh_p"] = bh_adjust(L.loc[fam, "p_or_posterior"].values)
L.to_csv(OUT / "ledger.csv", index=False)
R["bh"] = {r.test_id: dict(p=r.p_or_posterior, bh_p=r.bh_p) for r in L[fam].itertuples()}
m.assign(supply_regime=(m["s"] > SMED)).to_csv(OUT / "sf_fed_core_monthly.csv")
h3a_df.to_csv(OUT / "h3_panel_with_share.csv", index=False)
json.dump(R, open(OUT / "results.json", "w"), indent=1, default=lambda o: o if not isinstance(o, (np.floating, np.integer)) else o.item())
print(json.dumps({k: R[k] for k in ["supply_share_median", "H1"]}, indent=1, default=float))
