# POST-HOC desk check (25 Dec 2026). Not pre-registered; decides no pre-registered test. Written by the research desk after the results were known,
# copied here unchanged below this header. Results: outputs/posthoc_dec9_read_c_base_rate.json
"""Desk recheck of fed-watchers hike-and-equities 'dec9-reads' (read (c) growth scare scored HIT on one event).
Read-only. Usage: python check_dec9_read_c_base_rate.py <repo_path> <out_json>
Question: how often does the pre-registered read (c) rule fire on days when nothing special is claimed?
Rule (PREREGISTRATION.md section 5, coded as in run/score_dec9.py): dT10YIE < 0 on day t, AND max(HY OAS over sessions t..t+5)
minus HY OAS(t-1) >= 15bp, AND the 2s10s change on day t < 0."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats

REPO = Path(sys.argv[1]); OUTF = Path(sys.argv[2])
ST = REPO / "domestic/quantitative/2026-12-hike-and-equities"


def fred(sid):
    s = pd.read_csv(REPO / "data/raw/fred" / f"{sid}.csv"); s.columns = ["date", sid]; s["date"] = pd.to_datetime(s["date"])
    return pd.to_numeric(s.set_index("date")[sid], errors="coerce").dropna()


be, y2, y10, hy = fred("T10YIE"), fred("DGS2"), fred("DGS10"), fred("BAMLH0A0HYM2")
out = dict(hy_cache=dict(first=str(hy.index[0].date()), last=str(hy.index[-1].date()), n=len(hy)))
ev = pd.read_csv(ST / "data/fomc_meetings_1994_2026.csv", parse_dates=["decision_date"])
sched = set(ev[ev.scheduled.astype(str) == "True"].decision_date)

# day-of legs, 2003+
day = pd.DataFrame({"dbe": be.diff() * 100, "d2y": y2.diff() * 100, "d10y": y10.diff() * 100}).dropna()
day["curve"] = day.d10y - day.d2y
day["be_down"] = day.dbe < -1e-9; day["flat"] = day.curve < -1e-9
# HY leg on the HY sessions
h = hy.copy(); fwdmax = pd.concat([h.shift(-k) for k in range(0, 6)], axis=1); complete = fwdmax.notna().all(axis=1)
hyleg = ((fwdmax.max(axis=1) - h.shift(1)) * 100).where(complete & h.shift(1).notna())
day["hy_w"] = hyleg.reindex(day.index)
day["hy_prior3"] = ((h.shift(1) - h.shift(4)) * 100).reindex(day.index)


def card(k, n):
    post = stats.beta(1 + k, 1 + n - k)
    return dict(k=int(k), n=int(n), rate=float(k / n) if n else None, post_mean=float(post.mean()), ci90=[float(post.ppf(.05)), float(post.ppf(.95))])


# check the event itself reproduces
t = pd.Timestamp("2026-12-09")
out["event_2026_12_09"] = dict(dbe=float(day.dbe[t]), curve=float(day.curve[t]), hy_w_window_complete=bool(pd.notna(day.hy_w.get(t, np.nan))),
                               hy_w_bp_to_last_cached=float((hy.loc[t:].iloc[:6].max() - hy.loc[:t].iloc[-2]) * 100),
                               hy_prior3_bp=float(day.hy_prior3[t]))

L = day.loc["2003-01-02":"2026-12-08"]
out["day_of_legs_2003_on"] = dict(all_days=dict(be_down=card(L.be_down.sum(), len(L)), flat=card(L.flat.sum(), len(L)), both=card((L.be_down & L.flat).sum(), len(L))),
                                  sched_fomc=dict(both=card((L.be_down & L.flat)[L.index.isin(sched)].sum(), int(L.index.isin(sched).sum()))),
                                  share_abs_dbe_le_2bp=float((L.dbe.abs() <= 2 + 1e-9).mean()), sd_dbe_bp=float(L.dbe.std()),
                                  share_abs_curve_le_4bp=float((L.curve.abs() <= 4 + 1e-9).mean()), sd_curve_bp=float(L.curve.std()))
# full rule on the 3-year HY window, excluding the event day and anything after it
W = day.dropna(subset=["hy_w"]).loc[:"2026-12-08"]
W = W[W.index < t]
full = W.be_down & W.flat & (W.hy_w >= 15 - 1e-9)
isf = W.index.isin(sched)
out["full_rule_recent_window"] = dict(window=[str(W.index[0].date()), str(W.index[-1].date())],
                                      all_days=dict(hy_leg=card((W.hy_w >= 15 - 1e-9).sum(), len(W)), be_down=card(W.be_down.sum(), len(W)), flat=card(W.flat.sum(), len(W)),
                                                    full_rule=card(full.sum(), len(W))),
                                      sched_fomc_days=dict(hy_leg=card((W.hy_w >= 15 - 1e-9)[isf].sum(), int(isf.sum())), full_rule=card(full[isf].sum(), int(isf.sum())),
                                                           dates_hit=[str(d.date()) for d in W.index[isf & full.values]]),
                                      full_rule_hit_dates=[str(d.date()) for d in W.index[full.values]])
# independence of hits: count distinct episodes (hits more than 5 sessions apart)
hits = W.index[full.values]; ep = 0; last = None
for d in hits:
    pos = W.index.get_loc(d)
    if last is None or pos - last > 5: ep += 1
    last = pos
out["full_rule_recent_window"]["distinct_episodes"] = ep
# excluding April 2025 style stress months: show which calendar months hold the hits
out["full_rule_recent_window"]["hits_by_month"] = {str(k): int(v) for k, v in pd.Series(1, index=hits).groupby(hits.to_period("M")).sum().items()}
# conditional on HY already widening before the day (9 Dec had +12bp over the prior 3 sessions)
c = W[W.hy_prior3 >= 10 - 1e-9]
out["conditional_on_prior_widening_10bp_3d"] = dict(hy_leg=card((c.hy_w >= 15 - 1e-9).sum(), len(c)),
                                                    full_rule=card((c.be_down & c.flat & (c.hy_w >= 15 - 1e-9)).sum(), len(c)))
# how much of the HY leg can come from before the Fed day: base is t-1, so no. But how much from after day t?
out["event_2026_12_09"]["hy_change_on_day_bp"] = float((hy[t] - hy.loc[:t].iloc[-2]) * 100)
OUTF.write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
