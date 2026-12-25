# POST-HOC desk check (25 Dec 2026). Not pre-registered; decides no pre-registered test. Written by the research desk after the results were known,
# copied here unchanged below this header. Results: outputs/posthoc_h6_real_vs_breakeven.json
"""Desk recheck of fed-watchers hike-and-equities H6 (real yield vs breakeven on FOMC days).
Read-only on the repo. Usage: python check_h6_real_vs_breakeven.py <repo_path> <out_json>
Uses the study's frozen panel (outputs/fomc_event_panel.csv) and its own helpers (run/common.py) for the t-fit.
Checks: (A) reproduce, (B) false-positive rate of the study's test when bR = bB, (C) the same test on ordinary non-FOMC days,
(D) drop-one and drop-influential, (E) power, (F) split samples."""
import json, sys, time
from pathlib import Path
import numpy as np, pandas as pd
import statsmodels.api as sm
from scipy import stats

REPO = Path(sys.argv[1]); OUTF = Path(sys.argv[2])
ST = REPO / "domestic/quantitative/2026-12-hike-and-equities"
sys.path.insert(0, str(ST / "run"))
import importlib.util
spec = importlib.util.spec_from_file_location("fw_common", ST / "run" / "common.py"); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
RNG = np.random.default_rng(20261225)
R = np.array([0.0, 1.0, -1.0])
out = {}

P = pd.read_csv(ST / "outputs/fomc_event_panel.csv", parse_dates=["date"]).set_index("date")
D = P.loc["2003-01-02":].dropna(subset=["r_spx", "dreal", "dbe"])
y = D.r_spx.values; X = D[["dreal", "dbe"]].values; n = len(y)
Xc = np.column_stack([np.ones(n), X]); LAG = C.nw_lag(n)


def hac_wald(y_, Xc_, lag=LAG, cov="HAC"):
    """Study's test: OLS, Newey-West (statsmodels default: Bartlett, no small-sample correction), z test of bR - bB."""
    if cov == "HAC":
        f = sm.OLS(y_, Xc_).fit(cov_type="HAC", cov_kwds={"maxlags": lag})
    else:
        f = sm.OLS(y_, Xc_).fit(cov_type=cov)
    d = float(R @ f.params); se = float(np.sqrt(R @ f.cov_params() @ R))
    return d, se, d / se, float(2 * stats.norm.sf(abs(d / se)))


def fast_hac_z(Y, Xc_, lag=LAG):
    """Vectorised version of the same statistic for many y at once. Y: m x n. Returns z (m,)."""
    XtXi = np.linalg.inv(Xc_.T @ Xc_); A = XtXi @ Xc_.T            # k x n
    B = Y @ A.T                                                    # m x k
    E = Y - B @ Xc_.T                                              # m x n
    c = (R @ XtXi) @ Xc_.T                                         # n ; contribution of obs i to R'beta score
    S = E * c[None, :]                                             # m x n  (scores for the contrast)
    v = np.sum(S * S, axis=1)
    for l in range(1, lag + 1):
        w = 1 - l / (lag + 1)
        v += 2 * w * np.sum(S[:, l:] * S[:, :-l], axis=1)
    return (B @ R) / np.sqrt(v)


# ---------------- A reproduce
d, se, z, p = hac_wald(y, Xc)
zf = float(fast_hac_z(y[None], Xc)[0])
out["A_reproduce"] = dict(n=n, diff=d, se=se, z=z, p_hac=p, z_fast_check=zf, nw_lag=LAG,
                          study_reported=dict(diff=-0.0829, p=0.0125, bh_p=0.0749, p_t=0.00025))
for cov in ("nonrobust", "HC0", "HC1", "HC3"):
    dd, s_, z_, p_ = hac_wald(y, Xc, cov=cov); out["A_reproduce"]["p_" + cov] = p_; out["A_reproduce"]["se_" + cov] = s_
# leverage
H = Xc @ np.linalg.inv(Xc.T @ Xc) @ Xc.T; lev = np.diag(H)
top = pd.Series(lev, index=D.index).nlargest(8)
out["A_reproduce"]["leverage"] = dict(mean=float(lev.mean()), max=float(lev.max()), top8={str(k.date()): float(v) for k, v in top.items()},
                                      share_of_total_in_top8=float(top.sum() / lev.sum()))
print("A", json.dumps(out["A_reproduce"], indent=0)[:900], flush=True)

# ---------------- B false-positive rate with no difference (bR = bB)
BH_RAW = 0.10 / 6            # smallest raw p that passes BH at q = 0.10 when it is the only small p in a family of 6
zc05 = stats.norm.isf(0.025); zcbh = stats.norm.isf(BH_RAW / 2)
Xr = np.column_stack([np.ones(n), X.sum(1)]); br = np.linalg.lstsq(Xr, y, rcond=None)[0]; fr = Xr @ br; er = y - fr
M = 20000
sims = {}
# B1 wild (Rademacher) with the null imposed: keeps each day's own residual size, so crisis days stay wild
W = RNG.choice([-1.0, 1.0], (M, n)); sims["wild_null_imposed"] = fr[None] + W * er[None]
# B2 random swap: shuffle the stock return across the 190 FOMC days (no link to anything)
sims["shuffle_returns"] = np.array([RNG.permutation(y) for _ in range(M)])
# B3 fat-tailed noise t(3) around the restricted fit
sims["t3_noise"] = fr[None] + er.std() * RNG.standard_t(3, (M, n)) / np.sqrt(3.0)
# B4 normal noise (the test's best case)
sims["normal_noise"] = fr[None] + er.std() * RNG.standard_normal((M, n))
out["B_false_positive"] = {}
for k, Y in sims.items():
    Z = fast_hac_z(Y, Xc)
    out["B_false_positive"][k] = dict(M=M, reject_two_sided_5pct=float(np.mean(np.abs(Z) > zc05)), reject_at_bh_bar=float(np.mean(np.abs(Z) > zcbh)),
                                      reject_one_sided_neg_at_bh_bar=float(np.mean(Z < -zcbh)),
                                      p_of_observed_z_two_sided=float(np.mean(np.abs(Z) >= abs(z))), crit_abs_z_5pct=float(np.quantile(np.abs(Z), 0.95)),
                                      crit_abs_z_bh=float(np.quantile(np.abs(Z), 1 - BH_RAW)))
out["B_false_positive"]["note"] = dict(nominal_5pct=0.05, bh_bar_raw_p=BH_RAW, observed_abs_z=abs(z))
print("B", json.dumps(out["B_false_positive"], indent=0), flush=True)

# B5: the t-fit leg (the rule also needs p_t < 0.05); slower, so fewer runs
def tfit_p(y_):
    t = C.t_fit(y_, X, iters=300, cov="em"); dt_ = float(R @ t["b"]); st_ = float(np.sqrt(R @ t["cov"] @ R))
    return dt_, float(2 * stats.t.sf(abs(dt_ / st_), n - 3))
t0 = time.time(); d_t, p_t = tfit_p(y); one = time.time() - t0
MT = 400 if one < 0.25 else 150
res = {}
for k in ("wild_null_imposed", "shuffle_returns"):
    pt = np.array([tfit_p(sims[k][i])[1] for i in range(MT)])
    zz = fast_hac_z(sims[k][:MT], Xc)
    res[k] = dict(M=MT, tfit_reject_5pct=float(np.mean(pt < 0.05)), tfit_p_below_observed=float(np.mean(pt <= p_t)),
                  both_legs_pass_rule=float(np.mean((pt < 0.05) & (np.abs(zz) > zcbh))))
out["B5_tfit_leg"] = dict(observed=dict(diff_t=d_t, p_t=p_t), sec_per_fit=one, **res)
print("B5", json.dumps(out["B5_tfit_leg"], indent=0), flush=True)

# ---------------- C the same regression on ordinary days (is this a Fed-day fact?)
def fred(sid):
    s = pd.read_csv(REPO / "data/raw/fred" / f"{sid}.csv"); s.columns = ["date", sid]; s["date"] = pd.to_datetime(s["date"])
    return pd.to_numeric(s.set_index("date")[sid], errors="coerce").dropna()
j = json.loads((REPO / "data/raw/yahoo/IDX_GSPC.json").read_text())["chart"]["result"][0]
spx = pd.Series(j["indicators"]["quote"][0]["close"], index=pd.to_datetime(j["timestamp"], unit="s").normalize()).dropna()
spx = spx[~spx.index.duplicated(keep="last")]
real, be = fred("DFII10"), fred("T10YIE")
daily = pd.DataFrame({"r_spx": np.log(spx).diff() * 100, "dreal": real.diff() * 100, "dbe": be.diff() * 100}).dropna()
daily = daily.loc["2003-01-02":"2026-10-28"]
# check the daily build against the study's panel on FOMC days
chk = daily.reindex(D.index); out["C_placebo_days"] = dict(panel_match_max_abs_err={c: float((chk[c] - D[c]).abs().max()) for c in ("r_spx", "dreal", "dbe")},
                                                           panel_days_missing_in_daily=int(chk.r_spx.isna().sum()))
ev = pd.read_csv(ST / "data/fomc_meetings_1994_2026.csv", parse_dates=["decision_date"])
allfomc = set(ev.decision_date)
ND = daily[~daily.index.isin(allfomc)]
def fit_df(Z, lag=None):
    Xz = np.column_stack([np.ones(len(Z)), Z[["dreal", "dbe"]].values]); return hac_wald(Z.r_spx.values, Xz, lag=lag or C.nw_lag(len(Z)))
dN, sN, zN, pN = fit_df(ND)
fN = sm.OLS(ND.r_spx.values, sm.add_constant(ND[["dreal", "dbe"]].values)).fit()
out["C_placebo_days"].update(n_non_fomc_days=len(ND), all_non_fomc=dict(b_real=float(fN.params[1]), b_be=float(fN.params[2]), diff=dN, se=sN, z=zN, p=pN))
# random sets of 190 ordinary days, matched to the FOMC days' calendar years
yrs = D.index.year.value_counts().to_dict(); byyr = {yv: ND[ND.index.year == yv] for yv in yrs}
MP = 5000; dz = np.empty((MP, 2))
for i in range(MP):
    S = pd.concat([byyr[yv].iloc[RNG.choice(len(byyr[yv]), k, replace=False)] for yv, k in yrs.items()]).sort_index()
    Xs = np.column_stack([np.ones(len(S)), S[["dreal", "dbe"]].values])
    b = np.linalg.lstsq(Xs, S.r_spx.values, rcond=None)[0]
    dz[i] = [R @ b, fast_hac_z(S.r_spx.values[None], Xs)[0]]
out["C_placebo_days"]["random_190_day_sets"] = dict(M=MP, diff_mean=float(dz[:, 0].mean()), diff_q05=float(np.quantile(dz[:, 0], .05)), diff_median=float(np.median(dz[:, 0])),
                                                    diff_q95=float(np.quantile(dz[:, 0], .95)), share_neg=float(np.mean(dz[:, 0] < 0)),
                                                    share_pass_5pct_neg=float(np.mean(dz[:, 1] < -zc05)), share_pass_bh_bar_neg=float(np.mean(dz[:, 1] < -zcbh)),
                                                    share_as_negative_as_fomc=float(np.mean(dz[:, 0] <= d)), fomc_diff=d)
# pooled test: is the gap different on FOMC days?
A_ = pd.concat([D[["r_spx", "dreal", "dbe"]].assign(f=1.0), ND.assign(f=0.0)]).sort_index()
Xp = np.column_stack([np.ones(len(A_)), A_.dreal, A_.dbe, A_.f, A_.f * A_.dreal, A_.f * A_.dbe])
fp = sm.OLS(A_.r_spx.values, Xp).fit(cov_type="HC3"); Rp = np.array([0, 0, 0, 0, 1.0, -1.0])
dp = float(Rp @ fp.params); sp_ = float(np.sqrt(Rp @ fp.cov_params() @ Rp))
out["C_placebo_days"]["fomc_minus_ordinary_gap"] = dict(extra_gap_on_fomc_days=dp, se_hc3=sp_, p=float(2 * stats.norm.sf(abs(dp / sp_))),
                                                        ci90=[dp - 1.645 * sp_, dp + 1.645 * sp_])
print("C", json.dumps(out["C_placebo_days"], indent=0), flush=True)

# ---------------- D drop-one and drop-influential
loo = []
for i in range(n):
    m = np.ones(n, bool); m[i] = False; dd, s_, z_, p_ = hac_wald(y[m], Xc[m]); loo.append((dd, p_))
loo = np.array(loo); infl = pd.Series(loo[:, 0] - d, index=D.index)
order = infl.abs().sort_values(ascending=False).index
drops = {}
for k in (1, 3, 5, 10):
    m = ~D.index.isin(order[:k]); dd, s_, z_, p_ = hac_wald(y[m], Xc[m]); drops[f"drop_top{k}"] = dict(diff=dd, p=p_, dates=[str(x.date()) for x in order[:k]])
out["D_drop"] = dict(loo_diff_min=float(loo[:, 0].min()), loo_diff_max=float(loo[:, 0].max()), loo_p_max=float(loo[:, 1].max()),
                     loo_share_p_above_bh_bar=float(np.mean(loo[:, 1] > BH_RAW)), loo_share_p_above_5pct=float(np.mean(loo[:, 1] > 0.05)), **drops)
print("D", json.dumps(out["D_drop"], indent=0), flush=True)

# ---------------- E power: plant a gap of a given size on top of no-difference data (wild, null imposed)
gapvar = (X[:, 0] - X[:, 1]) / 2.0     # adding g*gapvar to y moves (bR - bB) by g
pw = {}
for g in (-0.04, -0.06, -0.083, -0.10, -0.12, -0.15):
    Y = sims["wild_null_imposed"][:5000] + g * gapvar[None]; Z = fast_hac_z(Y, Xc)
    est = (Y @ (np.linalg.inv(Xc.T @ Xc) @ Xc.T).T) @ R; sig = Z < -zcbh
    pw[str(g)] = dict(power_at_bh_bar=float(sig.mean()), power_at_5pct=float(np.mean(Z < -zc05)),
                      mean_estimate_when_significant=float(est[sig].mean()) if sig.any() else None)
out["E_power"] = pw
print("E", json.dumps(pw, indent=0), flush=True)

# ---------------- F split samples (exploratory, 6 extra looks)
sp = {}
for nm, m in [("2003-2014", D.index < "2015-01-01"), ("2015-2026", D.index >= "2015-01-01"), ("ex_2008_09", (D.index < "2008-01-01") | (D.index > "2009-12-31")),
              ("ex_2008_2011", (D.index < "2008-01-01") | (D.index > "2011-12-31")), ("ex_2020", D.index.year != 2020), ("2012-2026", D.index >= "2012-01-01")]:
    dd, s_, z_, p_ = hac_wald(y[m], Xc[m], lag=C.nw_lag(int(m.sum()))); f_ = sm.OLS(y[m], Xc[m]).fit()
    sp[nm] = dict(n=int(m.sum()), b_real=float(f_.params[1]), b_be=float(f_.params[2]), diff=dd, p=p_)
out["F_splits"] = sp
print("F", json.dumps(sp, indent=0), flush=True)
OUTF.write_text(json.dumps(out, indent=1))
print("written", OUTF)
