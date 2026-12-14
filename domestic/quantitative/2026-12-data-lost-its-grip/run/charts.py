"""Four exhibits (chart-pack house style) for 2026-12-data-lost-its-grip."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[4]; ST = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "catch/catchlib")); import house_charts as hc
O = ST / "outputs"; C = ST / "charts"; C.mkdir(exist_ok=True)
R = json.load(open(O / "results.json")); SRC = "Investing.com consensus (trailing-36 z), FRED DGS2; non-ZLB release days 2008-2026"

# 1 rolling g
RL = pd.read_csv(O / "h4_rolling_g24.csv", parse_dates=["date"])
gap = RL.date.diff() > pd.Timedelta(days=90)  # break the line across the ZLB gap
RL = pd.concat([RL, pd.DataFrame(dict(date=RL.date[gap] - pd.Timedelta(days=1), g24=np.nan))]).sort_values("date")
fig, ax = hc._new()
ax.plot(RL.date, RL.g24, color=hc.ORANGE, lw=1.6, label="Rolling g, trailing 24 release days")
ax.axhline(1, color=hc.DARK, lw=0.8, ls="--", label="Normal-times g = 1")
ev = pd.read_csv(ST / "data/commitment_events.csv", parse_dates=["date"]); ev = ev[ev.date >= "2008-03-01"]
for d in ev[ev.type == "hike"].date: ax.axvline(d, color=hc.GREY, lw=0.5, alpha=0.5)
ax.set_ylabel("2y bp per bp of expected move"); ax.legend(frameon=False, fontsize=8, loc="upper left")
h4 = R["H4"]
hc._finish(fig, ax, f"Data's grip on the 2y is normal now: rolling sensitivity {h4['rolling_g_latest']:.2f}, {h4['pct']:.0f}th percentile",
           "Grey lines = hikes. Gaps = ZLB years (excluded). 24-day windows are noisy; read the level, not the wiggles.",
           SRC, str(C / "01-rolling-sensitivity"), "rolling regression")
RL.to_csv(C / "01-rolling-sensitivity.csv", index=False)

# 2 scatter
S = pd.read_csv(O / "primary_days_E.csv", parse_dates=["date"])
fig, ax = hc._new()
for k, col, lab in [(0, hc.BLUE, "Normal"), (1, hc.ORANGE, "POST (1-42 days after a hike or hawkish FOMC day)")]:
    x = S[S.post == k]; ax.scatter(x.E, x.d2y, s=10, alpha=0.5, color=col, label=f"{lab} (n = {len(x)})")
    b = np.polyfit(x.E, x.d2y, 1); xx = np.linspace(S.E.min(), S.E.max(), 50); ax.plot(xx, np.polyval(b, xx), color=col, lw=2)
ax.axhline(0, color=hc.DARK, lw=0.5); ax.axvline(0, color=hc.DARK, lw=0.5)
ax.set_xlabel("Expected 2y move from surprises, E (bp)"); ax.set_ylabel("Actual 2y change (bp)"); ax.legend(frameon=False, fontsize=8, loc="upper left")
d = R["H1a"]["d"]
hc._finish(fig, ax, "After the Fed commits, the 2y reacts at least as much to data, not less",
           f"Slope change in POST d = {d['b_ols']:+.2f} (HAC se {d['se_ols']:.2f}); claim needed d < 0. t-fit {d['b_t']:+.2f}. Lines are OLS fits.",
           SRC, str(C / "02-post-vs-normal"), "event regression")
S.to_csv(C / "02-post-vs-normal.csv", index=False)

# 3 asymmetry bars
H2 = R["H2"]; vals = [[H2["gp"], H2["gm"]], [H2["in_post"]["gamma_plus"], H2["in_post"]["gamma_minus"]]]
fig, ax = hc._new(); x = np.arange(2); w = 0.35
for i, (lab, col) in enumerate([("Normal", hc.BLUE), ("POST", hc.ORANGE)]):
    ax.bar(x + (i - 0.5) * w, vals[i], w, color=col, label=lab)
ax.set_xticks(x); ax.set_xticklabels(["Hawkish surprises (gamma+)", "Dovish surprises (gamma-)"]); ax.set_ylabel("2y bp per bp of E"); ax.legend(frameon=False)
hc._finish(fig, ax, "Dovish data still buys relief after commitment",
           f"POST change in (gamma+ minus gamma-) = {H2['diff']:+.2f} (HAC se {H2['se']:.2f}); t-fit {H2['diff_t']:+.2f}, sign flips. Claim needed > 0.",
           SRC, str(C / "03-asymmetry"), "conditional regression")
pd.DataFrame(dict(regime=["normal", "post"], gamma_plus=[v[0] for v in vals], gamma_minus=[v[1] for v in vals])).to_csv(C / "03-asymmetry.csv", index=False)

# 4 LOCO
lo = R["loco"]; cyc = list(lo.keys())
fig, ax = hc._new()
ax.scatter(range(len(cyc)), [lo[c]["H1a_d"] for c in cyc], color=hc.ORANGE, s=40, label="H1a d (claim < 0)", zorder=3)
ax.scatter(range(len(cyc)), [lo[c]["H2_diff"] for c in cyc], color=hc.BLUE, s=40, marker="s", label="H2 dp - dm (claim > 0)", zorder=3)
ax.axhline(R["H1a"]["d"]["b_ols"], color=hc.ORANGE, lw=0.8, ls="--"); ax.axhline(R["H2"]["diff"], color=hc.BLUE, lw=0.8, ls="--"); ax.axhline(0, color=hc.DARK, lw=0.6)
ax.set_xticks(range(len(cyc))); ax.set_xticklabels([f"drop {c}\n({lo[c]['n_dropped']} days)" for c in cyc], fontsize=8); ax.legend(frameon=False, fontsize=8)
hc._finish(fig, ax, "Dropping any one cycle never produces real dampening; the best case is d = -0.03",
           "One cycle's POST days removed per dot; dashed = full sample. hawk-2019, hawk-2024: under 10 days.",
           SRC, str(C / "04-leave-one-cycle-out"), "leave-one-cycle-out")
pd.DataFrame([dict(cycle=c, **v) for c, v in lo.items()]).to_csv(C / "04-leave-one-cycle-out.csv", index=False)
print("ok")
