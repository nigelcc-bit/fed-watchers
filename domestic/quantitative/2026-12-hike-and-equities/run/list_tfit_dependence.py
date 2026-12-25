"""POST-HOC (25 Dec 2026). Every fat-tail label in hike-and-equities and hiking-into-supply, with the t-fit p as published and with the
missing (nu + 3) / (nu + 1) information factor put back (see check_tfit_covariance.py). Changes no verdict: it is a list for review.
Usage: python list_tfit_dependence.py <repo> <out_csv>. The correction fixes the formula only; it does not fix heavy leverage or
changing variance, which still push the t-fit's false-positive rate above 5% on FOMC-day data."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
Q = Path(sys.argv[1]) / "domestic/quantitative"; sys.path.insert(0, str(Path(__file__).parent)); from common import tail_label  # noqa: E402
A = json.loads((Q / "2026-12-hike-and-equities/outputs/h5_h8_results.json").read_text()); X = json.loads((Q / "2026-12-hike-and-equities/outputs/h6_ex_crisis.json").read_text())
B = json.loads((Q / "2026-12-hiking-into-supply/outputs/results.json").read_text()); rows = []
def add(study, test, bo, po, bt, pt, nu, n, k):
    dof = max(n - k, 1); t = stats.t.isf(pt / 2, dof) / np.sqrt((nu + 3) / (nu + 1)); pc = float(2 * stats.t.sf(t, dof))
    one = (po < .05) != (pt < .05)
    rows.append(dict(study=study, test=test, b_ols=bo, p_ols=po, b_tfit=bt, p_tfit=pt, nu=nu, p_tfit_corrected=pc, label=tail_label(bo, po, bt, pt), label_corrected=tail_label(bo, po, bt, pc),
                     significant_in_one_fit_only=one, still_one_fit_only_corrected=(po < .05) != (pc < .05)))
def coefs(study, name, coef, diag, n):
    for c, o in coef.items():
        if c != "const": add(study, f"{name}: {c}", o["b_ols"], o["p_ols"], o["b_t"], o["p_t"], diag["nu"], n, len(coef))
h = "hike-and-equities"; coefs(h, "H5", A["h5"]["coef"], A["h5"]["diag"], A["h5"]["diag"]["n"]); coefs(h, "H6", A["h6"]["coef"], A["h6"]["diag"], A["h6"]["diag"]["n"])
o = A["h6"]; add(h, "H6: real minus breakeven gap", o["diff"], o["p"], o["diff_t"], o["p_t"], o["diag"]["nu"], o["n"], 3)
o = X["ex_2008_09"]; add(h, "H6: gap without 2008-09", o["diff"], o["p"], o["diff_t"], o["p_t"], o["nu"], o["n"], 3)
for k, v in A["h8"].items():
    if isinstance(v, dict) and "coef" in v: coefs(h, f"H8 {k}", v["coef"], v["diag"], v["diag"]["n"])
s = "hiking-into-supply"
for k in ("H3a", "H3b"): coefs(s, k, B[k]["coefs"], B[k]["diag"], B[k]["diag"]["n"])
for t in ("hikes", "hawk"):
    for k, v in B["H4"][t].items():
        if isinstance(v, dict) and "g_ols" in v: add(s, f"H4 {t} {k}", v["g_ols"], v["p_ols"], v["g_t"], v["p_t"], v["diag"]["nu"], v["diag"]["n"], 2)
d = pd.DataFrame(rows); d.to_csv(sys.argv[2], index=False, float_format="%.4g"); print(d.to_string())
