"""Charts (chart-pack house style) and the merged per-SEP events table. Reads outputs/ only."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[4]; ST = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "catch/catchlib")); import house_charts as hc
O = ST / "outputs"; C = ST / "charts"; R = json.load(open(O / "results.json"))
SRC = "Federal Reserve SEP compilations 2012-2020 and accessible SEP tables 2021-2026"
ev = pd.read_csv(O / "events.csv", dtype={"meeting": str})
ev = ev[[c for c in ev.columns if not c.startswith("t2_")]]  # idempotent: drop T2 columns from any earlier merge
for fn, tag in [("t2_meetings_allsep_rule.csv", "allsep_rule"), ("t2_meetings_dec_rule.csv", "dec_rule")]:
    t2 = pd.read_csv(O / fn, dtype={"meeting": str})
    ev = ev.merge(t2.rename(columns={"n": f"t2_n_{tag}", "sd_dot": f"t2_sd_dot_{tag}", "sd_fit": f"t2_sd_fit_{tag}", "ratio": f"t2_ratio_{tag}"}), on="meeting", how="left")
ev.to_csv(O / "events.csv", index=False)
dec = ev[ev.december == True].copy(); dec["year"] = dec.meeting.str[:4]; is26 = dec.meeting == "20261209"

# 1 scatter T1h
fig, ax = hc._new()
h = dec[~is26]; ax.scatter(h.sd_core, h.sd_rate, color=hc.BLUE, s=40, label="Dec SEPs 2012-2025")
for _, r in h.iterrows(): ax.annotate(r.year, (r.sd_core, r.sd_rate), fontsize=7, xytext=(3, 3), textcoords="offset points")
r26 = dec[is26].iloc[0]; ax.scatter([r26.sd_core], [r26.sd_rate], color=hc.ORANGE, s=110, marker="D", label="Dec 2026", zorder=3)
t = R["T1h"]; ax.errorbar([r26.sd_core], [t["pred"]], yerr=[[t["pred"] - t["pi90"][0]], [t["pi90"][1] - t["pred"]]], color=hc.DARK, capsize=4, fmt="_", label="2026 predicted, 90% interval")
ax.set_xlabel("SD of year-ahead core PCE projections (pp, bucket midpoints)"); ax.set_ylabel("SD of year-ahead rate dots (pp)"); ax.legend(frameon=False, fontsize=8)
hc._finish(fig, ax, "Dec 2026: H0 not rejected (low power, N=14)",
           f"Actual SD {t['actual']:.2f} vs predicted {t['pred']:.2f} from core and unemployment SD (n = 14 Decembers). Rate SD rank 8 of 15.",
           SRC, str(C / "01-dispersion-vs-macro"), "cross-section regression")
dec[["meeting", "sd_rate", "sd_core", "sd_u"]].to_csv(C / "01-dispersion-vs-macro.csv", index=False)

# 2 ratio bars
fig, ax = hc._new()
ax.bar(dec.year, dec.ratio_core, color=[hc.ORANGE if x else hc.BLUE for x in is26])
ax.axhline(dec[~is26].ratio_core.median(), color=hc.DARK, lw=0.8, ls="--", label="2012-2025 median")
ax.set_ylabel("Rate SD / core PCE SD"); ax.legend(frameon=False, fontsize=8)
hc._finish(fig, ax, "Relative to inflation views, the 2026 dots sit mid-pack, 6th tightest of 15",
           "Year-ahead dot SD over year-ahead core PCE SD, December SEPs. 2012, 2013 and 2020 were at the zero bound.",
           SRC, str(C / "02-ratio-by-december"), "base rate")
dec[["meeting", "ratio_core", "ratio_u"]].to_csv(C / "02-ratio-by-december.csv", index=False)

# 3 excess tightness
hr = R["T2c"]["hist_ratios"]; yrs = [m[:4] for m in hr] + ["2026*"]; vals = list(hr.values()) + [R["T2c"]["ratio"]]
fig, ax = hc._new()
ax.bar(yrs, vals, color=[hc.BLUE] * len(hr) + [hc.ORANGE]); ax.axhline(1, color=hc.RED, lw=1, ls="--", label="1 = dots exactly as tight as own forecasts imply")
ax.set_ylabel("Observed dot SD / rule-predicted SD"); ax.legend(frameon=False, fontsize=8)
hc._finish(fig, ax, "Dots are usually more dispersed than own forecasts imply, not less",
           f"Pooled December ratio {R['T2a']['pooled_ratio']:.2f} (90% CI {R['T2a']['boot_ci90'][0]:.2f}-{R['T2a']['boot_ci90'][1]:.2f}). 2020: all dots at the floor. *2026 projected (histograms, past correlations).",
           SRC + "; Fed participant keys", str(C / "03-excess-tightness"), "leave-one-meeting-out rule")
pd.DataFrame(dict(sep=yrs, ratio=vals)).to_csv(C / "03-excess-tightness.csv", index=False)

# 4 T3 g vs placebo (withdrawn in v4: the slope does not depend on the target)
gp = pd.read_csv(O / "t3_placebo.csv").g_placebo
fig, ax = hc._new()
ax.hist(gp, bins=30, color=hc.BLUE, alpha=0.8, label="Same regression with one random peer's dot as target (500 draws)")
ax.axvline(R["T3a"]["g"], color=hc.ORANGE, lw=2.5, label=f"g = {R['T3a']['g']:.2f}: target = previous median, 0, 100 or a random number")
ax.set_xlim(0.05, 0.30); ax.set_xlabel("g: slope on (target minus own previous dot)"); ax.set_ylabel("Draws"); ax.set_ylim(0, 62); ax.legend(frameon=False, fontsize=8, loc="upper left")
hc._finish(fig, ax, "Withdrawn: g is the same whatever the target, median or not",
           f"557 transitions 2012-2020. The gap to the placebo (mean {R['T3b']['placebo_mean']:.2f}) is noise in one peer's dot, which shrinks the slope.",
           SRC + "; Fed participant keys", str(C / "04-revision-pull"), "panel regression with placebo")
gp.to_csv(C / "04-revision-pull.csv", index=False)

# 5 FOMC vs SPF
sp = pd.read_csv(O / "t4_spf.csv")
fig, ax = hc._new()
ax.plot(sp.YEAR, sp.ratio_fomc, color=hc.ORANGE, marker="o", lw=2, label="FOMC: dot SD / core PCE SD")
ax.plot(sp.YEAR, sp.ratio_spf, color=hc.BLUE, marker="s", lw=2, label="SPF: T-bill SD / core PCE SD")
ax.set_ylabel("Rate dispersion per unit of inflation dispersion"); ax.legend(frameon=False, fontsize=8)
hc._finish(fig, ax, "No significant 2026 compression among private forecasters",
           "December SEP vs the November (Q4) SPF; next-year horizon. SPF uses the 3-month T-bill, not fed funds.",
           SRC + "; Philadelphia Fed SPF individual responses", str(C / "05-fomc-vs-spf"), "comparison series")
sp.to_csv(C / "05-fomc-vs-spf.csv", index=False)
print("ok")
