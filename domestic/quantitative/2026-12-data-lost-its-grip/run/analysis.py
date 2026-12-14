"""Data lost its grip? H1-H4 and live-test predictions per PREREGISTRATION.md."""
import json, sys, datetime as dt
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
ROOT = Path(__file__).resolve().parents[4]; ST = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "domestic/quantitative/2026-12-hike-and-equities/run"))
from common import tail_audit, bh_adjust, t_fit  # noqa: E402
import statsmodels.api as sm
O = ST / "outputs"; TS = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
PRIMARY = ["Core_CPI_MoM", "Nonfarm_Payrolls", "Unemployment_Rate", "Core_Retail_Sales_MoM", "Core_PPI_MoM", "ISM_Manufacturing_PMI"]
HEADSWAP = {"Core_CPI_MoM": "CPI_MoM", "Core_Retail_Sales_MoM": "Retail_Sales_MoM", "Core_PPI_MoM": "PPI_MoM"}
P = pd.read_csv(ST / "data/daily_panel.csv", parse_dates=["date"]).set_index("date")
P = P[(P.index >= "2008-03-01") & (P.index <= "2026-12-10")]
LED = []; R = {}
def log(tid, hyp, stat, n, p, fam): LED.append(dict(test_id=tid, hypothesis=hyp, statistic=stat, n=n, p_or_posterior=p, bh_p=np.nan, family=fam, timestamp=TS))
def ols(y, X):
    return sm.OLS(y, sm.add_constant(X, has_constant="add")).fit(cov_type="HAC", cov_kwds={"maxlags": 4})
def one_sided(b, p2, want):  # want = -1 (claim < 0) or +1
    return p2 / 2 if np.sign(b) == want else 1 - p2 / 2

def stepA(df, inds, ycol="d2y"):
    S = df[(df.post == 0)]
    f = ols(S[ycol].values, S[[f"z_{i}" for i in inds]].values)
    return dict(zip(inds, np.asarray(f.params)[1:])), f

def sample(post_col="post42", inds=PRIMARY, zlb=False):
    df = P.copy(); df["post"] = df[post_col]; df["cycle"] = df[post_col.replace("post", "cycle")].fillna("")
    df["pday"] = (df[[f"r_{i}" for i in inds]].sum(axis=1) > 0)
    df = df[df.pday & (True if zlb else df.zlb == 0)].dropna(subset=["d2y"])
    return df

def h1(df, x, ycol="d2y", audit=True):
    d = df.dropna(subset=[ycol]); X = np.column_stack([d[x].values, d[x].values * d["post"].values])
    if audit:
        out, diag, _, t = tail_audit(d[ycol].values, X, ["g", "d"], pd.DatetimeIndex(d.index))
        f = ols(d[ycol].values, X)  # pre-registered NW lag 4 (tail_audit's helper uses its own lag rule)
        for k, nm in enumerate(["g", "d"]):
            out[nm].update(b_ols=float(f.params[k + 1]), se_ols=float(f.bse[k + 1]), p_ols=float(f.pvalues[k + 1]))
        diag["nw_lag"] = 4
    else:
        f = ols(d[ycol].values, X); out = {"g": dict(b_ols=f.params[1], p_ols=f.pvalues[1]), "d": dict(b_ols=f.params[2], p_ols=f.pvalues[2], se_ols=f.bse[2])}; diag = {}
    o = out["d"]; o["p1_ols"] = one_sided(o["b_ols"], o["p_ols"], -1)
    if "b_t" in o: o["p1_t"] = one_sided(o["b_t"], o["p_t"], -1)
    return dict(n=len(d), n_post=int(d.post.sum()), g=out["g"], d=o, diag=diag, a=float(f.params[0]), f=f)

def h2(df, ycol="d2y", audit=True):
    d = df.dropna(subset=[ycol]); Ep, Em = d.E.clip(lower=0).values, d.E.clip(upper=0).values; Pp = d.post.values
    X = np.column_stack([Ep, Em, Ep * Pp, Em * Pp]); y = d[ycol].values
    f = ols(y, X); c = np.array([0, 0, 0, 1, -1.0]); est = float(c @ f.params); se = float(np.sqrt(c @ f.cov_params() @ c))
    p2 = 2 * (1 - stats.norm.cdf(abs(est / se)))
    res = dict(n=len(d), n_post=int(Pp.sum()), gp=float(f.params[1]), gm=float(f.params[2]), dp=float(f.params[3]), dm=float(f.params[4]),
               diff=est, se=se, p1_ols=one_sided(est, p2, +1), p2=p2)
    if audit:
        out, diag, _, t = tail_audit(y, X, ["gp", "gm", "dp", "dm"], pd.DatetimeIndex(d.index))
        for k, nm in enumerate(["gp", "gm", "dp", "dm"]):
            out[nm].update(b_ols=float(f.params[k + 1]), se_ols=float(f.bse[k + 1]), p_ols=float(f.pvalues[k + 1]))
        diag["nw_lag"] = 4
        et = float(c @ t["b"]); st_ = float(np.sqrt(c @ t["cov"] @ c)); p2t = float(2 * (1 - stats.t.cdf(abs(et / st_), len(y) - 5)))
        res.update(diff_t=et, se_t=st_, p1_t=one_sided(et, p2t, +1), diag=diag, coefs=out,
                   in_post=dict(gamma_plus=res["gp"] + res["dp"], gamma_minus=res["gm"] + res["dm"]))
    return res

# ---------- Step A + primary ----------
S = sample(); bA, fA = stepA(S, PRIMARY)
S["E"] = S[[f"z_{i}" for i in PRIMARY]].values @ np.array([bA[i] for i in PRIMARY])
R["stepA"] = dict(b={k: float(v) for k, v in bA.items()}, se={i: float(fA.bse[k + 1]) for k, i in enumerate(PRIMARY)},
                  n=int((S.post == 0).sum()), r2=float(fA.rsquared))
R["counts"] = dict(primary_days=len(S), post_days=int(S.post.sum()), post_by_cycle=S[S.post == 1].cycle.value_counts().to_dict())
H1a = h1(S, "E"); R["H1a"] = {k: v for k, v in H1a.items() if k != "f"}
H1b = h1(S[S.r_Core_CPI_MoM == 1], "z_Core_CPI_MoM"); R["H1b"] = {k: v for k, v in H1b.items() if k != "f"}
H1c = h1(S[S.r_Nonfarm_Payrolls == 1], "z_Nonfarm_Payrolls"); R["H1c"] = {k: v for k, v in H1c.items() if k != "f"}
H2 = h2(S); R["H2"] = H2
for tid, r in [("H1a", H1a), ("H1b", H1b), ("H1c", H1c)]:
    log(tid, "H1", f"d (E x POST), one-sided d<0, OLS-HAC lag 4", r["n"], r["d"]["p1_ols"], "BH5")
    log(tid + "_tfit", "H1", "d, t-fit, one-sided", r["n"], r["d"]["p1_t"], "tail")
log("H2", "H2", "dp - dm (POST change in gamma+ minus gamma-), one-sided >0, OLS-HAC", H2["n"], H2["p1_ols"], "BH5")
log("H2_tfit", "H2", "dp - dm, t-fit, one-sided", H2["n"], H2["p1_t"], "tail")

# ---------- leave-one-cycle-out ----------
loco = {}
for c in sorted(S[S.post == 1].cycle.unique()):
    Sx = S[~((S.post == 1) & (S.cycle == c))]
    r1 = h1(Sx, "E", audit=False); r2 = h2(Sx, audit=False)
    loco[c] = dict(n_dropped=int(((S.post == 1) & (S.cycle == c)).sum()), H1a_d=float(r1["d"]["b_ols"]), H1a_p1=float(r1["d"]["p1_ols"]), H2_diff=r2["diff"], H2_p1=r2["p1_ols"])
    for cc, rr in [("H1b", (S.r_Core_CPI_MoM == 1)), ("H1c", (S.r_Nonfarm_Payrolls == 1))]:
        x = "z_Core_CPI_MoM" if cc == "H1b" else "z_Nonfarm_Payrolls"
        loco[c][f"{cc}_d"] = float(h1(Sx[rr.reindex(Sx.index)], x, audit=False)["d"]["b_ols"])
R["loco"] = loco
for c, v in loco.items():
    log(f"LOCO_H1a_drop_{c}", "H1", "d with cycle dropped", int(len(S) - v["n_dropped"]), v["H1a_p1"], "loco")
    log(f"LOCO_H2_drop_{c}", "H2", "dp-dm with cycle dropped", int(len(S) - v["n_dropped"]), v["H2_p1"], "loco")

# ---------- small-sample count (H2) ----------
g = H1a["g"]["b_ols"]; sdE = float(S.E.std())
dov = S[S.E < -0.5 * sdE].copy(); dov["discount"] = dov.d2y > 0.5 * g * dov.E
ss = {}
for lab, m in [("post", dov.post == 1), ("normal", dov.post == 0)]:
    c, n = int(dov.loc[m, "discount"].sum()), int(m.sum()); post_ = stats.beta(1 + c, 1 + n - c)
    ss[lab] = dict(c=c, n=n, raw=c / n if n else np.nan, mean=float(post_.mean()), ci90=[float(post_.ppf(.05)), float(post_.ppf(.95))])
rng = np.random.default_rng(7)
a_ = rng.beta(1 + ss["post"]["c"], 1 + ss["post"]["n"] - ss["post"]["c"], 200000); b_ = rng.beta(1 + ss["normal"]["c"], 1 + ss["normal"]["n"] - ss["normal"]["c"], 200000)
ss["p_post_gt_normal"] = float((a_ > b_).mean()); ss["diff_ci90"] = [float(np.quantile(a_ - b_, .05)), float(np.quantile(a_ - b_, .95))]; ss["sdE"] = sdE
R["H2_small_sample"] = ss
log("H2_count", "H2", "P(POST discount rate > normal), Beta(1,1)", ss["post"]["n"] + ss["normal"]["n"], ss["p_post_gt_normal"], "desc")

# ---------- H3 ----------
A = P[(P.zlb == 0)].dropna(subset=["d2y"]).copy(); A["post"] = A["post42"]; A["absd"] = A.d2y.abs()
def ratio(df):
    out = {}
    for k in (0, 1):
        x = df[df.post == k]; sp = x[(x.speech == 1) & (x.primary_day == 0)].absd.mean(); pr = x[x.primary_day == 1].absd.mean()
        out[k] = sp / pr
    return out[1] - out[0], out
d0, rr = ratio(A)
A["ym"] = A.index.to_period("M"); months = A.ym.unique(); groups = {m: g_ for m, g_ in A.groupby("ym")}
rng = np.random.default_rng(7); bs = []
for _ in range(5000):
    pick = rng.choice(months, len(months), replace=True)
    bs.append(ratio(pd.concat([groups[m] for m in pick]))[0])
bs = np.array(bs); p3 = float((bs <= 0).mean())
cnt = {k: dict(speech_only=int(((A.post == k) & (A.speech == 1) & (A.primary_day == 0)).sum()), primary=int(((A.post == k) & (A.primary_day == 1)).sum())) for k in (0, 1)}
R["H3"] = dict(ratio_post=rr[1], ratio_normal=rr[0], diff=d0, ci90=[float(np.quantile(bs, .05)), float(np.quantile(bs, .95))], p1=p3, counts=cnt,
               mean_abs=dict(post_speech=float(A[(A.post == 1) & (A.speech == 1) & (A.primary_day == 0)].absd.mean()), post_primary=float(A[(A.post == 1) & (A.primary_day == 1)].absd.mean()),
                             normal_speech=float(A[(A.post == 0) & (A.speech == 1) & (A.primary_day == 0)].absd.mean()), normal_primary=float(A[(A.post == 0) & (A.primary_day == 1)].absd.mean())))
log("H3", "H3", "ratio(speech-only |d2y| / primary |d2y|) POST minus normal, month block bootstrap, one-sided >0", len(A), p3, "BH5")

# ---------- robustness ----------
rob = {}
for nm, ycol in [("DGS10", "d10y"), ("volscaled", "d2y_vs")]:
    Sx = S.dropna(subset=[ycol]); r = h1(Sx, "E", ycol=ycol, audit=False); r2 = h2(Sx, ycol=ycol, audit=False)
    rob[nm] = dict(H1a_d=float(r["d"]["b_ols"]), H1a_p1=float(r["d"]["p1_ols"]), H2_diff=r2["diff"], H2_p1=r2["p1_ols"], n=r["n"])
for w in (21, 63):
    Sx = sample(f"post{w}"); bx, _ = stepA(Sx, PRIMARY); Sx["E"] = Sx[[f"z_{i}" for i in PRIMARY]].values @ np.array([bx[i] for i in PRIMARY])
    r = h1(Sx, "E", audit=False); r2 = h2(Sx, audit=False)
    rob[f"post{w}"] = dict(H1a_d=float(r["d"]["b_ols"]), H1a_p1=float(r["d"]["p1_ols"]), H2_diff=r2["diff"], H2_p1=r2["p1_ols"], n=r["n"], n_post=r["n_post"])
Z = sample(zlb=True); Z["E"] = Z[[f"z_{i}" for i in PRIMARY]].values @ np.array([bA[i] for i in PRIMARY])
fz = ols(Z.d2y.values, np.column_stack([Z.E, Z.E * Z.post, Z.E * Z.zlb]))
rob["zlb_included"] = dict(H1a_d=float(fz.params[2]), H1a_p1=float(one_sided(fz.params[2], fz.pvalues[2], -1)), e_x_zlb=float(fz.params[3]), n=len(Z))
HI = [HEADSWAP.get(i, i) for i in PRIMARY]
Sh = sample(inds=HI); bh, _ = stepA(Sh, HI); Sh["E"] = Sh[[f"z_{i}" for i in HI]].values @ np.array([bh[i] for i in HI])
rh = h1(Sh, "E", audit=False); rh2 = h2(Sh, audit=False)
rob["headline"] = dict(H1a_d=float(rh["d"]["b_ols"]), H1a_p1=float(rh["d"]["p1_ols"]), H2_diff=rh2["diff"], H2_p1=rh2["p1_ols"], n=rh["n"], b={k: float(v) for k, v in bh.items()},
                       g=float(rh["g"]["b_ols"]))
R["robust"] = rob
for k, v in rob.items():
    log(f"ROB_{k}_H1a", "H1", f"robustness {k}: d", v["n"], v["H1a_p1"], "robust")
    if "H2_p1" in v: log(f"ROB_{k}_H2", "H2", f"robustness {k}: dp-dm", v["n"], v["H2_p1"], "robust")

# ---------- H4 ----------
a0 = H1a["a"]; S["resid"] = S.d2y - (a0 + g * S.E)
roll = []
idx = S.index
for i in range(23, len(S)):
    w = S.iloc[i - 23:i + 1]
    if w.E.std() > 0:
        roll.append(dict(date=idx[i], g24=float(np.polyfit(w.E, w.d2y, 1)[0])))
RL = pd.DataFrame(roll).set_index("date"); RL.to_csv(O / "h4_rolling_g24.csv")
cur = float(RL.g24.iloc[-1]); R["H4"] = dict(rolling_g_latest=cur, latest_date=str(RL.index[-1].date()), pct=float((RL.g24 <= cur).mean() * 100), g_full=g)
absr = S.resid.abs()
for d_ in ["2026-12-04", "2026-12-10"]:
    ts = pd.Timestamp(d_)
    if ts in S.index:
        R["H4"][d_] = dict(d2y=float(S.loc[ts, "d2y"]), E=float(S.loc[ts, "E"]), pred=float(a0 + g * S.loc[ts, "E"]), resid=float(S.loc[ts, "resid"]),
                           abs_resid_pct=float((absr <= abs(S.loc[ts, "resid"])).mean() * 100), post=int(S.loc[ts, "post"]))

# ---------- BH ----------
L = pd.DataFrame(LED); fam = L.family == "BH5"; assert fam.sum() == 5
L.loc[fam, "bh_p"] = bh_adjust(L.loc[fam, "p_or_posterior"].values); L.to_csv(O / "ledger.csv", index=False)
bh = dict(zip(L[fam].test_id, L[fam].bh_p)); R["bh"] = {t: dict(p=float(L.loc[L.test_id == t, "p_or_posterior"].iloc[0]), bh_p=float(b)) for t, b in bh.items()}

# ---------- verdicts ----------
def verdict(tid, b_ols, p1, b_t, want, loco_signs, n_post):
    if n_post < 30: return "INCONCLUSIVE"
    if np.sign(b_ols) != want or (b_t is not None and np.sign(b_t) != want): return "KILLED"
    ok = p1 < 0.05 and bh[tid] < 0.10 and all(np.sign(s) == want for s in loco_signs)
    return "HOLDS" if ok else "WEAK"
V = {}
V["H1a"] = verdict("H1a", H1a["d"]["b_ols"], H1a["d"]["p1_ols"], H1a["d"]["b_t"], -1, [v["H1a_d"] for v in loco.values()], H1a["n_post"])
V["H1b"] = verdict("H1b", H1b["d"]["b_ols"], H1b["d"]["p1_ols"], H1b["d"]["b_t"], -1, [v["H1b_d"] for v in loco.values()], H1b["n_post"])
V["H1c"] = verdict("H1c", H1c["d"]["b_ols"], H1c["d"]["p1_ols"], H1c["d"]["b_t"], -1, [v["H1c_d"] for v in loco.values()], H1c["n_post"])
V["H2"] = verdict("H2", H2["diff"], H2["p1_ols"], H2["diff_t"], +1, [v["H2_diff"] for v in loco.values()], H2["n_post"])
V["H3"] = "KILLED" if R["H3"]["diff"] <= 0 else ("HOLDS" if p3 < 0.05 and bh["H3"] < 0.10 else "WEAK")
R["verdicts"] = V

# ---------- live test ----------
dd = H1a["d"]["b_ols"]; rows = []
for day, ind, cons, sd, model in [("2026-12-15", "Core_PPI_MoM", 0.2, None, "primary"), ("2026-12-15", "PPI_MoM", -0.2, None, "headline"),
                                  ("2026-12-16", "Core_Retail_Sales_MoM", -0.1, None, "primary"), ("2026-12-16", "Retail_Sales_MoM", 0.0, None, "headline")]:
    sdv = pd.read_csv(ST / "data/live_test_sd.csv").set_index("indicator").loc[ind, "sd_trail36_for_next_release"]
    if model == "primary": bi, gg, ddv = bA[ind], g, dd
    else: bi, gg, ddv = bh[ind] if False else rob["headline"]["b"][ind], rob["headline"]["g"], rob["headline"]["H1a_d"]
    for z in (-1, 0, 1):
        E_ = bi * z
        rows.append(dict(date=day, indicator=ind, model=model, pending_median_expectation=cons, sd=sdv, z=z, print_at_z=round(cons + z * sdv, 1), b_i=bi, E=E_,
                         pred_normal_bp=gg * E_, pred_post_bp=(gg + ddv) * E_))
LT = pd.DataFrame(rows); LT.to_csv(O / "live_test_predictions.csv", index=False); R["live_test"] = rows
json.dump(R, open(O / "results.json", "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
S[["E", "d2y", "post", "cycle", "resid"]].to_csv(O / "primary_days_E.csv")
print(json.dumps({k: R[k] for k in ["stepA", "counts", "verdicts", "bh", "H3", "H4", "H2_small_sample"]}, indent=1, default=str))
for k in ["H1a", "H1b", "H1c"]:
    r = R[k]; print(k, r["n"], r["n_post"], "g", round(r["g"]["b_ols"], 3), "d", round(r["d"]["b_ols"], 3), "se", round(r["d"]["se_ols"], 3), "p1", round(r["d"]["p1_ols"], 4), "dt", round(r["d"]["b_t"], 3), "p1t", round(r["d"]["p1_t"], 4), "nu", round(r["diag"]["nu"], 2), r["d"]["label"])
print("H2", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in H2.items() if k not in ("diag", "coefs")})
print("loco", json.dumps(loco, indent=0)); print("rob", json.dumps(rob, indent=0, default=str)); print(LT.round(3).to_string())
