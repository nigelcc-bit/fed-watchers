"""Score the pre-registered 9 Dec 2026 reads (PREREGISTRATION.md section 5). Run after the 9 Dec close, and again 5 sessions later
for the HY leg. Usage: python score_dec9.py [--dot2027 4.375] [--date 2026-12-09]
Writes outputs/dec9_scoring.json (overwritten each run with the latest data; the pre-registered rules are fixed here)."""
import argparse
import json

import numpy as np
import pandas as pd

from common import OUT, SDATA, fred, yahoo

ap = argparse.ArgumentParser()
ap.add_argument("--date", default="2026-12-09")
ap.add_argument("--dot2027", type=float, help="December SEP median 2027 dot (midpoint), from the SEP")
a = ap.parse_args()
t = pd.Timestamp(a.date)
SEP_2027 = 4.125


def chg(s, scale=100.0):
    s = s.dropna()
    if t not in s.index:
        return None
    return float((s[t] - s.loc[: t - pd.Timedelta(days=1)].iloc[-1]) * scale)


def ret(sym):
    # short refresh kept apart so the long shared caches in data/raw/yahoo are never truncated
    s = yahoo(sym, start="2026-10-01", refresh=True, subdir="yahoo_dec9")
    if t not in s.index:
        return None
    return float((s[t] / s.loc[: t - pd.Timedelta(days=1)].iloc[-1] - 1) * 100)


Y = {k: fred(k, refresh=True) for k in ("DGS2", "DGS10", "DFII10", "T10YIE", "BAMLH0A0HYM2")}
d2y, d10y, dreal, dbe = (chg(Y[k]) for k in ("DGS2", "DGS10", "DFII10", "T10YIE"))
spx, rsp = ret("^GSPC"), ret("RSP")
coh = pd.read_csv(SDATA / "ai_cohort_blue_tsunami_23.csv")
prim = [ret(x) for x in coh[coh.cohort_primary_suppliers].ticker]
allai = [ret(x) for x in coh[coh.ai_chain == 1].ticker]
ai_s = float(np.nanmean([x for x in prim if x is not None])) if any(x is not None for x in prim) else None
ai_a = float(np.nanmean([x for x in allai if x is not None])) if any(x is not None for x in allai) else None
hy = Y["BAMLH0A0HYM2"].dropna()
hy_5 = None
if t in hy.index:
    pos = hy.index.get_loc(t)
    base = hy.iloc[pos - 1]
    if pos + 5 < len(hy):
        hy_5 = float((hy.iloc[pos:pos + 6].max() - base) * 100)
curve = None if d2y is None or d10y is None else d10y - d2y
h5 = json.loads((OUT / "h5_h8_results.json").read_text())["h5"]["coef"]["d2y"]

reads = {}
if d2y is not None:
    reads["a_priced_in"] = dict(hit=(abs(d2y) < 5) and (a.dot2027 is not None and abs(a.dot2027 - SEP_2027) < 1e-9),
                                needs="dot2027" if a.dot2027 is None else "", sp_beyond_minus1=spx is not None and spx < -1)
    real_share = (dreal / d10y) if (d10y and d10y > 0 and dreal is not None) else None
    b_on = d2y >= 5 and real_share is not None and real_share >= 0.6
    exp_ols, exp_t = h5["b_ols"] * d2y, h5["b_t"] * d2y
    reads["b_guidance_shock"] = dict(condition_met=b_on, real_share_of_d10y=real_share, expected_spx_ols=exp_ols, expected_spx_tfit=exp_t,
                                     hit=(b_on and spx is not None and np.sign(spx) == np.sign(exp_ols) and abs(spx - exp_ols) <= 1.0))
    reads["c_growth_scare"] = dict(dbe_negative=dbe is not None and dbe < 0, hy_widens_15bp_5d=None if hy_5 is None else hy_5 >= 15,
                                   curve_flattens=curve is not None and curve < 0,
                                   hit=None if hy_5 is None else (dbe is not None and dbe < 0 and hy_5 >= 15 and curve is not None and curve < 0))
    reads["e_misattribution"] = dict(ai_minus_rsp=None if ai_s is None or rsp is None else ai_s - rsp,
                                      hit=None if ai_s is None or rsp is None else (ai_s - rsp < -2 and abs(rsp) <= 0.5),
                                      robustness_all20_minus_rsp=None if ai_a is None or rsp is None else ai_a - rsp)
    reads["falsifier_kills_a_and_e"] = abs(d2y) < 5 and spx is not None and spx < -2 and rsp is not None and rsp < -1.5
out = dict(date=a.date, inputs=dict(d2y=d2y, d10y=d10y, dDFII10=dreal, dT10YIE=dbe, spx=spx, rsp=rsp, ai_suppliers_ew=ai_s, ai_all20_ew=ai_a,
                                    hy_max_widening_5d_bp=hy_5, curve_2s10s_change_bp=curve, dot2027=a.dot2027),
           reads=reads, pending=[k for k, v in dict(d2y=d2y, spx=spx, hy_5d=hy_5, dot2027=a.dot2027).items() if v is None])
(OUT / "dec9_scoring.json").write_text(json.dumps(out, indent=1, default=lambda o: bool(o) if isinstance(o, np.bool_) else float(o)))
print(json.dumps(out, indent=1, default=lambda o: bool(o) if isinstance(o, np.bool_) else float(o)))
