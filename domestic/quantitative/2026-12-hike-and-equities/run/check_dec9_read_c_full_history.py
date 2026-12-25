"""POST-HOC (25 Dec 2026, not pre-registered). Base rate of the read (c) rule on the longest history available locally.
Usage: python check_dec9_read_c_full_history.py <repo> <out_json>
The HY spread before 2023-11-27 comes from the licensed local ICE file (gitignored). Only counts are written out, never spread values.
The breakeven series starts 2003-01-02, so the full three-leg rule cannot go back to 1997; the HY leg alone can."""
import json, sys
from pathlib import Path
import pandas as pd
from scipy import stats
REPO = Path(sys.argv[1]); ST = REPO / "domestic/quantitative/2026-12-hike-and-equities"
def fred(s):
    d = pd.read_csv(REPO / f"data/raw/fred/{s}.csv"); d.columns = ["date", s]; d["date"] = pd.to_datetime(d["date"])
    return pd.to_numeric(d.set_index("date")[s], errors="coerce").dropna()
ice = pd.read_csv(REPO / "data/raw/factset_consensus_ice_crwv/3_ice_bofa_spreads/ice_bofa_oas_daily_1996_now.csv", parse_dates=["date"]).set_index("date").HY_OAS.dropna()
fr = fred("BAMLH0A0HYM2"); both = ice.index.intersection(fr.index)
h = pd.concat([ice, fr[fr.index > ice.index[-1]]]).sort_index()
fwd = pd.concat([h.shift(-k) for k in range(6)], axis=1); ok = fwd.notna().all(axis=1) & h.shift(4).notna()
d = pd.DataFrame({"hy_w": (fwd.max(axis=1) - h.shift(1)) * 100, "prior3": (h.shift(1) - h.shift(4)) * 100})[ok]; d = d[d.index < "2026-12-09"]
day = pd.DataFrame({"be": fred("T10YIE").diff(), "c": (fred("DGS10") - fred("DGS2")).diff()}).dropna()
ev = pd.read_csv(ST / "data/fomc_meetings_1994_2026.csv", parse_dates=["decision_date"]); F = set(ev[ev.scheduled.astype(str) == "True"].decision_date)
def card(m):
    k, n = int(m.sum()), len(m); b = stats.beta(1 + k, 1 + n - k); return dict(k=k, n=n, rate=k / n, ci90=[float(b.ppf(.05)), float(b.ppf(.95))])
leg = d.hy_w >= 15 - 1e-9; w = d.join(day, how="inner"); full = (w.hy_w >= 15 - 1e-9) & (w.be < -1e-9) & (w.c < -1e-9); wide = w.prior3 >= 10 - 1e-9
out = dict(source_check=dict(overlap_days=len(both), max_abs_diff_pp=float((ice[both] - fr[both]).abs().max())),
           hy_leg_alone=dict(first=str(d.index[0].date()), last=str(d.index[-1].date()), all_days=card(leg), after_10bp_widening_in_prior_3=card(leg[d.prior3 >= 10 - 1e-9])),
           full_rule=dict(first=str(w.index[0].date()), last=str(w.index[-1].date()), all_days=card(full), after_10bp_widening_in_prior_3=card(full[wide]),
                          scheduled_fomc_days=card(full[w.index.isin(F)]), excluding_2008_09_and_2020=card(full[~w.index.year.isin([2008, 2009, 2020])])))
Path(sys.argv[2]).write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
