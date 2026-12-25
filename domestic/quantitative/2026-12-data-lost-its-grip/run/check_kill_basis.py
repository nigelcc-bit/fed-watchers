"""POST-HOC (25 Dec 2026). (1) What the H1a and H2 kills rule out. (2) H3 rerun on days from 2016-01-04, because the pre-registered window
starts in March 2008 but no non-ZLB release day exists before 2016. (3) The false-discovery table with the corrected H3.
Reads data/daily_panel.csv, outputs/primary_days_E.csv and outputs/ledger.csv. The smallest effects that matter were chosen after the results were known."""
import json
from pathlib import Path
import numpy as np, pandas as pd, statsmodels.api as sm
from scipy import stats
ST = Path(__file__).resolve().parents[1]; O = ST / "outputs"; Z = stats.norm.ppf(.95)
def fit(y, X): return sm.OLS(np.asarray(y, float), sm.add_constant(np.asarray(X, float))).fit(cov_type="HAC", cov_kwds={"maxlags": 4})
def card(b, se, sem=None):
    d = dict(est=float(b), range90=[float(b - Z * se), float(b + Z * se)])
    return d if sem is None else {**d, "smallest_effect": float(sem), "chance_of_finding": float(stats.norm.cdf(abs(sem) / se - Z))}
P = pd.read_csv(O / "primary_days_E.csv", parse_dates=["date"]); era = P.date.dt.year.isin([2022, 2023]).astype(int); out = {}
def damp(x): m = fit(x.d2y, np.column_stack([x.E, x.E * x.post])); return card(m.params[2], m.bse[2], -.5 * m.params[1])
def soft(x):
    up, dn = x.E.clip(lower=0), x.E.clip(upper=0); m = fit(x.d2y, np.column_stack([up, dn, up * x.post, dn * x.post])); V = m.cov_params()
    a, b = np.array([0, 0, 1, 0, 1.]), np.array([0, 0, 0, 1, -1.]); return dict(soft_data_response_after=card(a @ m.params, np.sqrt(a @ V @ a)), weakens_test=card(b @ m.params, np.sqrt(b @ V @ b), .5 * m.params[2]))
out["H1a"] = dict(first_release_day=str(P.date.min().date()), all_days=damp(P), dropping_2022_23_after_hike_days=damp(P[~((era == 1) & (P.post == 1))]))
m = fit(P.d2y, np.column_stack([P.E, P.E * era, P.E * P.post])); out["H1a"]["letting_2022_23_differ"] = card(m.params[3], m.bse[3], -.5 * m.params[1])
out["H2"] = dict(all_days=soft(P), without_2022_23=soft(P[era == 0]))
W = pd.read_csv(ST / "data/daily_panel.csv", parse_dates=["date"]); W = W[(W.date >= "2008-03-01") & (W.date <= "2026-12-10")]; A = W[W.zlb == 0].dropna(subset=["d2y"]).copy(); A["a"] = A.d2y.abs()
early = A[A.date < "2016-01-04"]; sp = early[(early.speech == 1) & (early.primary_day == 0)]; zl = W[(W.zlb == 1) & (W.primary_day == 1)]
out["H3_rows_before_2016"] = dict(speech_only_days=len(sp), speech_only_days_normal=int((sp.post42 == 0).sum()), speech_only_days_post=int((sp.post42 == 1).sum()), mean_abs_bp=float(sp.a.mean()), mean_abs_bp_normal=float(sp[sp.post42 == 0].a.mean()),
    release_days=int(early.primary_day.sum()), first=str(sp.date.min().date()), last=str(sp.date.max().date()), zlb_release_days_used_only_by_the_zlb_robustness_row=len(zl), zlb_release_days_before_2016=int((zl.date < "2016-01-04").sum()))
def h3(X, sem=None):
    ym = X.date.dt.to_period("M"); mo = ym.unique(); idx = {q: i for i, q in enumerate(mo)}; j = ym.map(idx).values; C = np.zeros((8, len(mo))); r = 0; cnt = []
    for po in (0, 1):
        for q in ((X.speech == 1) & (X.primary_day == 0), X.primary_day == 1):
            k = (q & (X.post42 == po)).values; np.add.at(C[r], j[k], X.a.values[k]); np.add.at(C[r + 1], j[k], 1); cnt.append(int(k.sum())); r += 2
    f = lambda T: ((T[0] / T[1]) / (T[2] / T[3]), (T[4] / T[5]) / (T[6] / T[7])); n0, p0 = f(C.sum(1)); rng = np.random.default_rng(7)
    with np.errstate(invalid="ignore", divide="ignore"): B = np.array([(lambda v: v[1] - v[0])(f(C[:, rng.integers(0, len(mo), len(mo))].sum(1))) for _ in range(5000)])
    d = dict(ratio_normal=n0, ratio_after=p0, diff=p0 - n0, range90=[float(np.nanquantile(B, .05)), float(np.nanquantile(B, .95))], one_sided_p=float(np.nanmean(B <= 0)), days=dict(zip(("normal_speech", "normal_release", "after_speech", "after_release"), cnt)))
    if sem: d |= dict(smallest_effect=sem, chance_of_finding=float(stats.norm.cdf(sem / np.nanstd(B, ddof=1) - Z)))
    return d
N = A[A.date >= "2016-01-04"]; y = N.date.dt.year.isin([2022, 2023])
out["H3"] = dict(as_published=h3(A), from_2016=h3(N, .10), only_2022_23=h3(N[y]), from_2016_without_2022_23=h3(N[~y]))
L = pd.read_csv(O / "ledger.csv"); p = L[L.family == "BH5"].set_index("test_id").p_or_posterior.astype(float).to_dict(); p["H3"] = out["H3"]["from_2016"]["one_sided_p"]
s = sorted(p.items(), key=lambda v: v[1]); run = 1.0; adj = {}
for i in range(len(s), 0, -1): run = min(run, s[i - 1][1] * len(s) / i); adj[s[i - 1][0]] = run
out["false_discovery"] = {k: dict(p=p[k], bh_p=adj[k]) for k in sorted(p)}
(O / "posthoc_kill_basis.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
