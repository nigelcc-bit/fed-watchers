"""Six exhibits via the chart-pack house_charts.py (vendored copy in catch/catchlib)."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[4]; ST = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "catch/catchlib"))
import house_charts as hc
O = ST / "outputs"; C = ST / "charts"; C.mkdir(exist_ok=True)
R = json.load(open(O / "results.json"))
SRC = "SF Fed supply/demand PCE (Shapiro method, latest vintage, Oct 2026)"
m = pd.read_csv(O / "sf_fed_core_monthly.csv"); m["date"] = pd.PeriodIndex(m["date"], freq="M").to_timestamp()
m = m.dropna(subset=["D"])
# tightening shading per prereg 1.3
def fr(s):
    d = pd.read_csv(ROOT / f"data/raw/fred/{s}.csv"); d.columns = ["date", "v"]; d["date"] = pd.to_datetime(d["date"])
    return pd.to_numeric(d.set_index("date")["v"], errors="coerce").dropna()
tg = pd.concat([fr("DFEDTAR")[:"2008-12-15"], fr("DFEDTARU")["2008-12-16":]]).resample("MS").last()
ff = fr("FEDFUNDS").resample("MS").last()
cut6 = (tg.diff() < 0).rolling(6).max().fillna(0).astype(bool)
tight = pd.concat([ (ff.diff(12) > 1)[:"1982-08"], ((tg - tg.shift(12) > 0) & ~cut6)["1982-09":] ])
tight = tight[tight.index >= "1969-12-01"]
spans, start = [], None
for d, v in tight.items():
    if v and start is None: start = d
    if not v and start is not None: spans.append((start, d)); start = None
if start is not None: spans.append((start, tight.index[-1]))

# 1 stacked
fig, ax = hc._new((9, 4.8))
x = m["date"].values; D, S, A = m["D"].values, m["S"].values, m["A"].values
for s, e in spans: ax.axvspan(s, e, color=hc.GREY, alpha=0.15, lw=0)
pos = lambda v: np.clip(v, 0, None); neg = lambda v: np.clip(v, None, 0)
ax.stackplot(x, pos(D), pos(S), pos(A), colors=[hc.ORANGE, hc.BLUE, "#BBBBBB"], labels=["Demand-driven", "Supply-driven", "Ambiguous"], alpha=0.9)
ax.stackplot(x, neg(D), neg(S), neg(A), colors=[hc.ORANGE, hc.BLUE, "#BBBBBB"], alpha=0.9)
ax.plot(x, m["T"].values, color=hc.DARK, lw=1.0, label="Core PCE y/y")
ax.axhline(0, color=hc.DARK, lw=0.6); ax.set_ylabel("pp of core PCE y/y"); ax.legend(frameon=False, loc="upper right", fontsize=8)
h1 = R["H1"]
hc._finish(fig, ax, f"Demand now supplies {h1['D_latest']:.2f}pp of {h1['T_latest']:.2f}% core; supply's share is low",
           f"Oct 2026: supply share {h1['s_latest']*100:.0f}%, {h1['s_pct_1969']:.0f}th percentile since 1969. Grey = tightening periods. Latest vintage; Oct 2025 shutdown inside the latest y/y.",
           f"{SRC}; FRED DFEDTAR/DFEDTARU/FEDFUNDS", str(C / "01-contributions"), "stacked contributions")
m[["date", "D", "S", "A", "T", "s"]].to_csv(C / "01-contributions.csv", index=False)

# 2 demand now vs band
last = m[m["date"] >= "2019-01-01"]
fig, ax = hc._new()
ax.axhspan(h1["band_p10"], h1["band_p90"], color=hc.GREEN, alpha=0.15, label="Target-consistent band (p10-p90)")
ax.axhline(h1["band_mean_D"], color=hc.GREEN, lw=1.2, ls="--", label=f"Band mean {h1['band_mean_D']:.2f}")
ax.plot(last["date"], last["D"], color=hc.ORANGE, lw=2, label="Demand-driven core y/y")
ax.axhline(1.35, color=hc.RED, lw=0.8, ls=":"); ax.axhline(1.20, color=hc.BLUE, lw=0.8, ls=":")
ax.text(last["date"].iloc[0], 1.37, "live test: >=1.35 hawks", fontsize=7, color=hc.RED)
ax.text(last["date"].iloc[0], 1.10, "<=1.20 mirage", fontsize=7, color=hc.BLUE)
ax.set_ylabel("pp"); ax.legend(frameon=False, fontsize=8, loc="upper left")
hc._finish(fig, ax, f"Demand-driven core is {h1['D_latest']:.2f}pp, about double its on-target average",
           f"Band = months with core PCE 1.75-2.25% (n = {h1['band_n']}). Rose 3 months in a row; {h1['D_pct_1994']:.0f}th pct since 1994.",
           f"{SRC}", str(C / "02-demand-vs-band"), "level vs reference band")
last[["date", "D"]].assign(band_mean=h1["band_mean_D"], band_p10=h1["band_p10"], band_p90=h1["band_p90"]).to_csv(C / "02-demand-vs-band.csv", index=False)

# 3 H2
rows, groups = [], ["Core PCE (SF Fed)", "Median CPI", "Trimmed-mean PCE"]
vals = []
for k in ["H2", "H2_rob_median_cpi", "H2_rob_trimmed"]:
    r = R[k]; v = [r["base"] * 100, r["A"]["thinned"]["raw"] * 100, r["B"]["thinned"]["raw"] * 100]; vals.append(v)
    rows.append(dict(measure=r["tag"], base=r["base"], A_c=r["A"]["thinned"]["c"], A_n=r["A"]["thinned"]["n"], A_post=r["A"]["thinned"]["post_mean"],
                     A_lo=r["A"]["thinned"]["ci90"][0], A_hi=r["A"]["thinned"]["ci90"][1], B_c=r["B"]["thinned"]["c"], B_n=r["B"]["thinned"]["n"],
                     B_post=r["B"]["thinned"]["post_mean"], B_lo=r["B"]["thinned"]["ci90"][0], B_hi=r["B"]["thinned"]["ci90"][1]))
cats = ["Unconditional", "A: supply share high,\n3m < y/y", "B: A and demand rising"]
fig, ax = hc._new(); xx = np.arange(3); w = 0.26
for i, g in enumerate(groups):
    ax.bar(xx + (i - 1) * w, vals[i], w, label=g, color=hc.SERIES[i])
r0 = R["H2"]
for j, cd in [(1, "A"), (2, "B")]:
    t = r0[cd]["thinned"]; ax.errorbar(j - w, t["post_mean"] * 100, yerr=[[100 * (t["post_mean"] - t["ci90"][0])], [100 * (t["ci90"][1] - t["post_mean"])]], color=hc.DARK, capsize=3, fmt="o", ms=3)
ax.set_xticks(xx); ax.set_xticklabels(cats, fontsize=8); ax.set_ylabel("P(core y/y falls >= 0.3pp in 6m), %"); ax.legend(frameon=False, fontsize=8)
hc._finish(fig, ax, "A supply-heavy, cooling mix lifts the odds of disinflation a little; today is not in it",
           f"Thinned, effective N: A = {r0['A']['thinned']['n']}, B = {r0['B']['thinned']['n']}. Whiskers = 90% Beta(1,1) interval, core PCE. Not significant after BH.",
           f"{SRC}; FRED MEDCPIM094SFRBCLE, PCETRIM12M159SFRBDAL, PCETRIM1M158SFRBDAL", str(C / "03-h2-momentum"), "conditional frequency")
pd.DataFrame(rows).to_csv(C / "03-h2-momentum.csv", index=False)

# 4 H3
h3 = R["H3a"]; labs = ["Supply regime", "Demand regime"]
est = [h3["per10bp_supply"]["est"], h3["per10bp_demand"]["est"]]
lo = [h3["per10bp_supply"]["ci90"][0], h3["per10bp_demand"]["ci90"][0]]; hi = [h3["per10bp_supply"]["ci90"][1], h3["per10bp_demand"]["ci90"][1]]
fig, ax = hc._new()
ax.bar([0, 1], est, color=[hc.BLUE, hc.ORANGE], width=0.5)
ax.errorbar([0, 1], est, yerr=[np.array(est) - np.array(lo), np.array(hi) - np.array(est)], fmt="none", color=hc.DARK, capsize=4)
ax.axhline(0, color=hc.DARK, lw=0.6); ax.set_xticks([0, 1]); ax.set_xticklabels([f"{l}\n(n = {n})" for l, n in zip(labs, [h3['n_supply'], h3['n_demand']])])
ax.set_ylabel("S&P % move per +10bp 2y on FOMC day")
c = h3["coefs"]["d2y_x_s"]
hc._finish(fig, ax, "Stocks do not take hawkish surprises worse when inflation is supply-driven",
           f"Interaction {c['b_ols']:+.3f} (90% CI {c['ci90_ols'][0]:+.3f} to {c['ci90_ols'][1]:+.3f}), t-fit {c['b_t']:+.3f}. 90% HAC CIs; share lagged 2m.",
           "hike-and-equities FOMC panel (Yahoo ^GSPC, FRED DGS2), SF Fed supply share", str(C / "04-h3-spx-by-regime"), "event study regression")
pd.DataFrame(dict(regime=labs, per10bp=est, ci90_lo=lo, ci90_hi=hi)).to_csv(C / "04-h3-spx-by-regime.csv", index=False)

# 5 H4 NFCI paths
p = pd.read_csv(O / "h4_nfci_paths_hikes.csv"); wk = [f"w{i}" for i in range(13)]
g = p.groupby("supply")[wk].mean()
fig, ax = hc._new()
ax.plot(range(13), g.loc[1.0].values, color=hc.BLUE, lw=2, label=f"Supply regime (n = {int((p.supply==1).sum())})")
ax.plot(range(13), g.loc[0.0].values, color=hc.ORANGE, lw=2, label=f"Demand regime (n = {int((p.supply==0).sum())})")
ax.axhline(0, color=hc.DARK, lw=0.6); ax.axvline(0, color=hc.GREY, lw=0.8, ls="--")
ax.set_xlabel("Weeks after hike"); ax.set_ylabel("Change in NFCI (+ = tighter)"); ax.legend(frameon=False)
h4 = R["H4"]["hikes"]
hc._finish(fig, ax, "After hikes, conditions tightened no more in supply regimes; if anything, less",
           f"Mean NFCI change, 1994-2026 hikes. Supply minus demand at 8 weeks: {h4['nfci8']['g_ols']:+.3f} (p = {h4['nfci8']['p_ols']:.2f}). Hikes cluster in 6 cycles.",
           "FRED NFCI, DFEDTAR, DFEDTARU; SF Fed supply share (lag 2 months)", str(C / "05-h4-nfci-after-hikes"), "event study")
g.T.rename(columns={1.0: "supply_regime", 0.0: "demand_regime"}).to_csv(C / "05-h4-nfci-after-hikes.csv")

# 6 wages
w = pd.read_csv(O / "h5_wages_vs_demand.csv"); w["date"] = pd.PeriodIndex(w["date"], freq="M").to_timestamp()
fig, ax = hc._new(); ax2 = ax.twinx()
ax.plot(w["date"], w["overall"], color=hc.BLUE, lw=1.6, label="Atlanta Fed wage growth, overall 3ma (%)")
ax.plot(w["date"], w["premium"] * 2, color=hc.GREY, lw=1.0, label="Job-switcher premium x2 (pp)")
ax2.plot(w["date"], w["D"], color=hc.ORANGE, lw=1.8, label="Demand-driven core (pp, right)")
ax2.spines["right"].set_visible(True); ax.set_ylabel("%"); ax2.set_ylabel("pp")
l1, n1 = ax.get_legend_handles_labels(); l2, n2 = ax2.get_legend_handles_labels(); ax.legend(l1 + l2, n1 + n2, frameon=False, fontsize=7, loc="upper left")
o = R["H5"]["overall"]
hc._finish(fig, ax, "Wage growth is mid-range while demand-driven inflation is high",
           f"Overall {o['latest']:.1f}% (Nov 2026, {o['pct_1997']:.0f}th pct since 1997); corr {o['levels'][0]['r']:.2f} at lag 0. Oct 2026 blank (shutdown).",
           "Atlanta Fed Wage Growth Tracker; SF Fed", str(C / "06-wages-vs-demand"), "level comparison (two axes)")
w.to_csv(C / "06-wages-vs-demand.csv", index=False)
print("ok")
