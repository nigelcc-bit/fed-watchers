"""P5, P6, P7 of PREREGISTRATION.md: the legs that need only FRED and the hike-and-equities consensus pack.
P6 uses current-vintage PAYEMS as the declared substitute for the pack's 3rd estimate (interim).
Outputs: outputs/p5_p7_results.json, outputs/p5_events.csv, outputs/p6_rolling_breakeven.csv, outputs/p7_episodes.csv,
outputs/ledger.csv (interim: BH across the tests run so far), data/processed/fpp_*.parquet."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STUDY = HERE.parent
sys.path.insert(0, str(STUDY.parent / "2026-12-hike-and-equities" / "run"))
from common import PACK, PROC, Ledger, fred, ols_hac, tail_audit  # noqa: E402

OUT = STUDY / "outputs"
OUT.mkdir(exist_ok=True)
SEED = 7
L = Ledger()
FAM = "P1-P7"
R = {}


def beta_cmp(k1, n1, k2, n2, draws=200_000):
    rng = np.random.default_rng(SEED)
    a = rng.beta(1 + k1, 1 + n1 - k1, draws)
    b = rng.beta(1 + k2, 1 + n2 - k2, draws)
    q = lambda k, n: [float(x) for x in np.quantile(rng.beta(1 + k, 1 + n - k, draws), [0.05, 0.95])]
    hoeff = lambda n: float(np.sqrt(np.log(2 / 0.10) / (2 * n))) if n else None
    return dict(k_event=int(k1), n_event=int(n1), mean_event=(1 + k1) / (2 + n1), ci90_event=q(k1, n1), hoeffding90_event=hoeff(n1),
                k_other=int(k2), n_other=int(n2), mean_other=(1 + k2) / (2 + n2), ci90_other=q(k2, n2),
                p_event_gt_other=float((a > b).mean()), mean_diff=float((a - b).mean()))


def bayes_label(c, min_diff=0.10):
    if c["n_event"] < 8:
        return "INCONCLUSIVE"
    if c["p_event_gt_other"] >= 0.90 and c["mean_diff"] >= min_diff:
        return "HOLDS"
    if c["p_event_gt_other"] <= 0.50:
        return "KILLED"
    return "WEAK"


# ------------------------------------------------------------------ data
S = {k: fred(k, refresh=True) for k in ("UNRATE", "CE16OV", "CLF16OV", "CIVPART", "UNEMPLOY", "ICSA", "CES0500000003", "PAYEMS", "DGS2",
                                         "USREC", "LNS17900000", "LNS17100000", "LNS17400000")}
mon = pd.concat({k: S[k] for k in S if k not in ("ICSA", "DGS2")}, axis=1).sort_index()
mon.to_parquet(PROC / "fpp_fred_monthly.parquet")

# ------------------------------------------------------------------ P5
d = pd.read_csv(PACK / "2_consensus_vs_actual" / "ALL_consensus_vs_actual_long.csv", parse_dates=["release_date_ET"])
w = d[d.indicator.isin(["Nonfarm_Payrolls", "Unemployment_Rate"])].pivot_table(index="release_date_ET", columns="indicator",
                                                                                  values="surprise_z_rolling36").dropna()
w.columns = ["z_nfp", "z_ur"]
y2 = S["DGS2"].dropna()
rows = []
for t in w.index:
    if t not in y2.index:
        continue
    p = y2.index.get_loc(t)
    if p < 1 or p + 3 >= len(y2):
        continue
    b = y2.iloc[p - 1]
    rows.append(dict(date=t, d0=(y2.iloc[p] - b) * 100, d1=(y2.iloc[p + 1] - b) * 100, d3=(y2.iloc[p + 3] - b) * 100))
ev = w.join(pd.DataFrame(rows).set_index("date"), how="inner")
ev.to_csv(OUT / "p5_events.csv", float_format="%.4f")
X = ev[["z_nfp", "z_ur"]].values


def p5_fit(e):
    Xe = e[["z_nfp", "z_ur"]].values
    return {h: ols_hac(e[h].values, Xe) for h in ("d0", "d1", "d3")}


fits = p5_fit(ev)
coef = {h: dict(b_nfp=float(f.params[1]), p_nfp=float(f.pvalues[1]), b_ur=float(f.params[2]), p_ur=float(f.pvalues[2]), r2=float(f.rsquared))
        for h, f in fits.items()}
r_nfp, r_ur = coef["d3"]["b_nfp"] / coef["d0"]["b_nfp"], coef["d3"]["b_ur"] / coef["d0"]["b_ur"]
rng = np.random.default_rng(SEED)
bs = []
Xc = np.column_stack([np.ones(len(ev)), X])
for _ in range(2000):
    i = rng.integers(0, len(ev), len(ev))
    b0 = np.linalg.lstsq(Xc[i], ev.d0.values[i], rcond=None)[0]
    b3 = np.linalg.lstsq(Xc[i], ev.d3.values[i], rcond=None)[0]
    bs.append((b3[1] / b0[1], b3[2] / b0[2]))
bs = np.array(bs)
p_boot = float((bs[:, 0] >= bs[:, 1]).mean())
ta = {h: tail_audit(ev[h].values, X, ["z_nfp", "z_ur"], ev.index)[:2] for h in ("d0", "d3")}
if coef["d0"]["p_nfp"] >= 0.10 or coef["d0"]["p_ur"] >= 0.10:
    v5 = "INCONCLUSIVE"
elif r_nfp >= r_ur:
    v5 = "KILLED"
elif r_nfp < 0.75 and p_boot < 0.10 and ta["d3"][0]["z_nfp"]["label"] != "KILLED":
    v5 = "HOLDS"
else:
    v5 = "WEAK"
sub = {}
for nm, e in (("2023_26", ev[ev.index >= "2023-01-01"]), ("ex_2020", ev[ev.index.year != 2020])):
    f = p5_fit(e)
    sub[nm] = dict(n=len(e), r_nfp=float(f["d3"].params[1] / f["d0"].params[1]), r_ur=float(f["d3"].params[2] / f["d0"].params[2]),
                   coef={h: [float(x) for x in f[h].params] for h in f})
R["P5"] = dict(n=len(ev), first=str(ev.index.min().date()), last=str(ev.index.max().date()), coef=coef, r_nfp=r_nfp, r_ur=r_ur,
               boot_p_rnfp_ge_rur=p_boot, boot_ci90_r_nfp=[float(x) for x in np.quantile(bs[:, 0], [0.05, 0.95])],
               boot_ci90_r_ur=[float(x) for x in np.quantile(bs[:, 1], [0.05, 0.95])],
               tail={h: dict(coef=ta[h][0], diag=ta[h][1]) for h in ta}, subsamples=sub, verdict=v5)
L.add("P5_fade_ratio", "P5", f"r_nfp={r_nfp:.3f} r_ur={r_ur:.3f}", len(ev), p_boot, FAM)

# ------------------------------------------------------------------ P6 (interim: current-vintage PAYEMS)
m = pd.DataFrame({"du": S["UNRATE"].diff(), "dp": S["PAYEMS"].diff()})
m = m[m.index >= "1948-02-01"]
excl = ((m.index >= "2020-03-01") & (m.index <= "2021-12-01")) | m.du.isna() | m.dp.isna()
m6 = m[~excl]


def breakeven(df):
    f = ols_hac(df.du.values, df.dp.values)
    a, b = float(f.params[0]), float(f.params[1])
    return (-a / b if b < 0 else np.nan), a, b, float(f.pvalues[1])


roll = []
for end in pd.date_range("1950-01-01", "2026-11-01", freq="MS"):
    for win in (24, 36):
        sl = m6[(m6.index > end - pd.DateOffset(months=win)) & (m6.index <= end)]
        if len(sl) < int(0.75 * win):
            continue
        be, a, b, pb = breakeven(sl)
        roll.append(dict(end=end, window=win, n=len(sl), breakeven_k=be, intercept=a, slope=b, p_slope=pb))
roll = pd.DataFrame(roll)
roll.to_csv(OUT / "p6_rolling_breakeven.csv", index=False, float_format="%.5f")


def be_boot(sl):
    rng = np.random.default_rng(SEED)
    n = len(sl)
    starts = np.arange(n - 2)
    out = []
    for _ in range(2000):
        idx = np.concatenate([np.arange(s, s + 3) for s in rng.choice(starts, int(np.ceil(n / 3)))])[:n]
        yy, xx = sl.du.values[idx], sl.dp.values[idx]
        bb = np.polyfit(xx, yy, 1)
        out.append(-bb[1] / bb[0] if bb[0] < 0 else np.nan)
    out = np.array(out)
    und = float(np.isnan(out).mean())
    return und, [float(x) for x in np.nanquantile(out, [0.05, 0.95])]


P6 = {}
for win in (24, 36):
    sl = m6[(m6.index > pd.Timestamp("2026-11-01") - pd.DateOffset(months=win)) & (m6.index <= "2026-11-01")]
    be, a, b, pb = breakeven(sl)
    und, ci = be_boot(sl)
    tc, tdg = tail_audit(sl.du.values, sl.dp.values.reshape(-1, 1), ["dp"], sl.index)[:2]
    if pb >= 0.10 or und > 0.10:
        v = "INCONCLUSIVE"
    elif ci[0] <= -3 <= ci[1] and ci[1] < 50:
        v = "HOLDS"
    elif ci[0] > 50:
        v = "KILLED"
    else:
        v = "WEAK"
    if v == "HOLDS" and tc["dp"]["label"] != "HOLDS":
        v = "WEAK"
    P6[f"w{win}"] = dict(n=len(sl), first=str(sl.index.min().date()), breakeven_k=be, intercept=a, slope=b, p_slope=pb, boot_undefined=und,
                        boot_ci90_k=ci, tail=dict(coef=tc, diag=tdg), verdict=v, nov_surprise_vs_breakeven_k=-6 - be if be == be else None)
R["P6"] = dict(P6, input="current-vintage PAYEMS (substitute for pack 3rd estimate; interim)", dallas_fed_k=[-3, 30],
               verdict=P6["w24"]["verdict"])
L.add("P6_slope_w24", "P6", f"slope={P6['w24']['slope']:.5f} breakeven={P6['w24']['breakeven_k']:.1f}k", P6["w24"]["n"], P6["w24"]["p_slope"], FAM)

# ------------------------------------------------------------------ P7
h = pd.DataFrame({"u": S["UNRATE"], "clf": S["CLF16OV"], "ce": S["CE16OV"], "unemp": S["UNEMPLOY"], "ahe": S["CES0500000003"]})
h["du"], h["dclf"], h["dce"] = h.u.diff(), h.clf.diff(), h.ce.diff()
h["rev"] = (h.u.shift(-6) >= h.u.shift(1)).where(h.u.shift(-6).notna() & h.u.shift(1).notna())
g_fwd = (h.ahe.shift(-6) / h.ahe) ** 2 - 1
g_bwd = (h.ahe / h.ahe.shift(6)) ** 2 - 1
h["wage_slow"] = (g_fwd < g_bwd).where(g_fwd.notna() & g_bwd.notna())
h["fwd_du6"] = h.u.shift(-6) - h.u
ok = (h.index >= "1948-02-01") & (h.index <= "2026-05-01") & (h.index.month != 1) & ~((h.index >= "2020-03-01") & (h.index <= "2021-12-01")) \
    & ~h.index.isin(pd.to_datetime(["2025-10-01", "2025-11-01"])) & h.du.notna() & h.dclf.notna() & h.dce.notna()
dec = h[ok & (h.du <= -0.1 + 1e-9)].copy()


def p7(ce_max):
    e = dec[(dec.dclf < 0) & (dec.dce <= ce_max)]
    o = dec.drop(e.index)
    ea, oa = e.dropna(subset=["rev"]), o.dropna(subset=["rev"])
    eb, ob = e.dropna(subset=["wage_slow"]), o.dropna(subset=["wage_slow"])
    ca = beta_cmp(ea.rev.sum(), len(ea), oa.rev.sum(), len(oa))
    cb = beta_cmp(eb.wage_slow.sum(), len(eb), ob.wage_slow.sum(), len(ob))
    return e, ca, cb, dict(mean_fwd_du6_exit=float(ea.fwd_du6.mean()), mean_fwd_du6_other=float(oa.fwd_du6.mean()))


e50, ca, cb, mu = p7(50)
e0, ca0, cb0, mu0 = p7(0)
e50.assign(exit_ce_le_0=e50.dce <= 0)[["u", "du", "dclf", "dce", "rev", "fwd_du6", "wage_slow", "exit_ce_le_0"]].to_csv(OUT / "p7_episodes.csv", float_format="%.3f")
# exclude episodes whose 6-month window runs into the COVID jump (extra sensitivity, not pre-registered)
covid_win = (dec.index >= "2019-09-01") & (dec.index <= "2020-02-01")
nc = dec[~covid_win]
e_nc = nc[(nc.dclf < 0) & (nc.dce <= 50)].dropna(subset=["rev"])
o_nc = nc.drop(nc[(nc.dclf < 0) & (nc.dce <= 50)].index).dropna(subset=["rev"])
ca_nc = beta_cmp(e_nc.rev.sum(), len(e_nc), o_nc.rev.sum(), len(o_nc))
nov, octo = pd.Timestamp("2026-11-01"), pd.Timestamp("2026-10-01")
flows = {k: S[k] for k in ("LNS17900000", "LNS17100000", "LNS17400000")}
u2n = flows["LNS17900000"].dropna()
trail = u2n.loc[:octo].iloc[-12:]
d_unemp = float(h.unemp[nov] - h.unemp[octo])
R["P7"] = dict(november=dict(du=float(h.du[nov]), dclf_k=float(h.dclf[nov]), dce_k=float(h.dce[nov]), dunemp_k=d_unemp,
                             civpart=float(S["CIVPART"][nov]), lf_contribution_k=float(h.dclf[nov]), emp_contribution_k=float(-h.dce[nov]),
                             u_to_nilf_k=float(u2n[nov]), u_to_nilf_trailing12_mean_k=float(trail.mean()), trailing_n=len(trail),
                             u_to_e_k=float(flows["LNS17100000"][nov]), e_to_u_k=float(flows["LNS17400000"][nov]),
                             excess_u_to_nilf_share_of_fall=float((u2n[nov] - trail.mean()) / -d_unemp) if d_unemp < 0 else None),
               primary=dict(rule="dCE <= +50k", reversal=ca, wages=cb, **mu, verdict=bayes_label(ca)),
               sens_ce_le_0=dict(reversal=ca0, wages=cb0, **mu0, verdict=bayes_label(ca0)),
               sens_ex_covid_window=dict(reversal=ca_nc, verdict=bayes_label(ca_nc), note="not pre-registered"),
               n_declines=len(dec), verdict=bayes_label(ca))
L.add("P7_reversal", "P7", f"P(exit>other)={ca['p_event_gt_other']:.3f}", ca["n_event"], 1 - ca["p_event_gt_other"], FAM)
L.add("P7_wages", "P7", f"P(exit>other)={cb['p_event_gt_other']:.3f}", cb["n_event"], 1 - cb["p_event_gt_other"], FAM)
L.add("P7_reversal_ce_le_0", "P7", f"P(exit>other)={ca0['p_event_gt_other']:.3f}", ca0["n_event"], 1 - ca0["p_event_gt_other"], FAM)

R["bh_interim"] = L.bh(FAM)
L.write(OUT / "ledger.csv")
(OUT / "p5_p7_results.json").write_text(json.dumps(R, indent=1, default=float))
print(json.dumps({k: R[k]["verdict"] for k in ("P5", "P6", "P7")}, indent=1))
