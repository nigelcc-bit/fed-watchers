"""POST-HOC (25 Dec 2026). What the H3 and H4 kills rule out. Reads the study's own outputs only.
The smallest effects that matter were chosen after the results were known: H3, stocks hurt twice as much in the supply regime as at the
average share; H4, +0.05 on the NFCI and +15bp on HY spreads. Chance of finding = one-sided 5% test, given the standard error."""
import json
from pathlib import Path
import numpy as np, pandas as pd, statsmodels.api as sm
from scipy import stats
O = Path(__file__).resolve().parents[1] / "outputs"; Z = stats.norm.ppf(.95); res = json.loads((O / "results.json").read_text())
def fit(y, X, lag): return sm.OLS(np.asarray(y, float), sm.add_constant(np.asarray(X, float))).fit(cov_type="HAC", cov_kwds={"maxlags": lag})
def card(b, se, sem): return dict(est=b, range90=[b - Z * se, b + Z * se], smallest_effect=sem, chance_of_finding=float(stats.norm.cdf(abs(sem) / se - Z)),
                                  ruled_out=bool(b - Z * se > sem) if sem < 0 else bool(b + Z * se < sem))
p = pd.read_csv(O / "h3_panel_with_share.csv").dropna(subset=["r_spx", "d2y", "s"]); S = (p.s > res["supply_share_median"]).astype(float)
gap = p.s[S == 1].mean() - p.s[S == 0].mean(); base = res["H3a"]["coefs"]["d2y"]["b_ols"]
mi = fit(p.r_spx, np.column_stack([p.d2y, p.s_c, p.d2y * p.s_c]), 4); mr = fit(p.r_spx, np.column_stack([p.d2y, S, p.d2y * S]), 4)
t = res["H3a"]["coefs"]["d2y_x_s"]; k = np.sqrt((res["H3a"]["diag"]["nu"] + 3) / (res["H3a"]["diag"]["nu"] + 1))
out = dict(H3_interaction=card(float(mi.params[3]), float(mi.bse[3]), base / gap), H3_interaction_half_again=card(float(mi.params[3]), float(mi.bse[3]), .5 * base / gap),
           H3_two_groups_per_10bp=card(float(mr.params[3] * 10), float(mr.bse[3] * 10), base * 10),
           H3_tfit_range90=[t["b_t"] - Z * t["se_t"], t["b_t"] + Z * t["se_t"]], H3_tfit_range90_factor_put_back=[t["b_t"] - Z * k * t["se_t"], t["b_t"] + Z * k * t["se_t"]])
q = pd.read_csv(O / "h4_events_hikes.csv", parse_dates=["date"]); q["cycle"] = (q.date.diff().dt.days > 365).cumsum()
for o, sem in (("nfci8", .05), ("hy20", 15)):
    v = q.dropna(subset=[o]); g = v.cycle.nunique(); a = fit(v[o], v[["supply"]], 3); c = sm.OLS(v[o], sm.add_constant(v.supply)).fit(cov_type="cluster", cov_kwds={"groups": v.cycle}); w = stats.t.ppf(.95, g - 1) * c.bse["supply"]
    out[f"H4_{o}"] = {**card(float(a.params[1]), float(a.bse[1]), sem), "hikes": len(v), "cycles": int(g), "range90_grouped_by_cycle": [float(c.params["supply"] - w), float(c.params["supply"] + w)],
                      "chance_of_finding_grouped_by_cycle": float(stats.t.cdf(sem / c.bse["supply"] - stats.t.ppf(.95, g - 1), g - 1))}
(O / "posthoc_h3_h4_kill_basis.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
