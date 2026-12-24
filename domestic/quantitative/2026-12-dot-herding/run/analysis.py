"""Dot herding: T1-T4 exactly as PREREGISTRATION.md. Writes outputs/tests.csv, outputs/events.csv,
outputs/t2_meetings_allsep_rule.csv, outputs/t2_meetings_dec_rule.csv, outputs/t3_placebo.csv, outputs/results.json."""
import json, datetime as dt
from pathlib import Path
import numpy as np, pandas as pd
import statsmodels.api as sm
from scipy import stats
ST = Path(__file__).resolve().parents[1]; D = ST / "data"; O = ST / "outputs"; O.mkdir(exist_ok=True)
TS = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"); SEED = 7
ind = pd.read_csv(D / "sep_individual.csv", dtype={"year": str, "meeting": str})
keys = pd.read_csv(D / "sep_keys.csv", dtype={"meeting": str})
ind = ind.merge(keys[["meeting", "participant", "person"]], on=["meeting", "participant"], how="left")
assert ind.person.notna().all()
adots = pd.read_csv(D / "agg_dots.csv", dtype={"year": str, "meeting": str})
ahist = pd.read_csv(D / "agg_hist.csv", dtype={"year": str, "meeting": str})
TESTS = []
def test(tid, desc, stat, n, p, direction, family="BH16", note=""):
    TESTS.append(dict(test_id=tid, description=desc, statistic=stat, n=n, p=p, direction=direction, family=family, note=note, timestamp=TS))

def bucket_mid(v, var):
    t = int(round(v * 10)); lo = t - (t % 2) if var in ("u", "lru") else t - ((t - 1) % 2)
    return round(lo / 10 + 0.05, 2)

def dist(m):
    """year-ahead dots (exact), core/u midpoints, LR u midpoints, LR ff dots for SEP m."""
    ya = str(int(m[:4]) + 1)
    if int(m) <= 20201231:
        x = ind[ind.meeting == m]; y = x[x.year == ya]; lr = x[x.year == "LR"]
        return dict(dots=y.ff.dropna().values, core=np.array([bucket_mid(v, "core") for v in y.core.dropna()]),
                    u=np.array([bucket_mid(v, "u") for v in y.u.dropna()]), lru=np.array([bucket_mid(v, "lru") for v in lr.u.dropna()]),
                    lrff=lr.ff.dropna().values)
    rep = lambda df, col: np.repeat(df[col].values, df["count"].values)
    dd = adots[adots.meeting == m]; hh = ahist[ahist.meeting == m]
    h = lambda var, yr: rep(hh[(hh.variable == var) & (hh.year == yr)].assign(mid=lambda z: (z.lo + 0.05).round(2)), "mid")
    return dict(dots=rep(dd[dd.year == ya], "rate"), core=h("core", ya), u=h("u", ya), lru=h("u", "LR"), lrff=rep(dd[dd.year == "LR"], "rate"))

def cluster_share(x):
    x = np.sort(x); return max(np.sum((x >= a - 1e-9) & (x <= a + 0.25 + 1e-9)) for a in x) / len(x)
def iqr(x): return float(np.percentile(x, 75) - np.percentile(x, 25))
def zlb(x): return bool(np.mean(x <= 0.13 + 1e-9) >= 0.5)
def rank_p(hist, v, low=True):
    hist = np.asarray(hist); k = int(np.sum(hist <= v + 1e-12)) if low else int(np.sum(hist >= v - 1e-12))
    return k, (k + 1) / (len(hist) + 1)

# ---------------- T1 ----------------
seps = sorted(set(ind.meeting) | set(adots.meeting))
rows = []
for m in seps:
    d = dist(m)
    if len(d["dots"]) == 0 or len(d["core"]) < 2: continue
    rows.append(dict(meeting=m, december=m[4:6] == "12", n_dots=len(d["dots"]), sd_rate=np.std(d["dots"], ddof=1), iqr_rate=iqr(d["dots"]),
                     cluster25=cluster_share(d["dots"]), sd_core=np.std(d["core"], ddof=1), sd_u=np.std(d["u"], ddof=1),
                     median_rate=float(np.median(d["dots"])), zlb=zlb(d["dots"]),
                     source="individual" if int(m) <= 20201231 else "accessible"))
EV = pd.DataFrame(rows); EV["ratio_core"] = EV.sd_rate / EV.sd_core; EV["ratio_u"] = EV.sd_rate / EV.sd_u
DEC = EV[EV.december].reset_index(drop=True); H = DEC[DEC.meeting != "20261209"]; N6 = DEC[DEC.meeting == "20261209"].iloc[0]
R = {"dec2026": N6.to_dict(), "n_hist_dec": len(H)}
def beta_card(k, n):
    post = stats.beta(1 + k, 1 + n - k); return dict(k=k, n=n, post_mean=float(post.mean()), ci90=[float(post.ppf(.05)), float(post.ppf(.95))],
                                                    hoeffding_hw=float(np.sqrt(np.log(2 / 0.1) / (2 * n))))
for tid, col, desc, low in [("T1a", "sd_rate", "Dec 2026 rate SD rank among 2012-2025 Decembers (low = compressed)", True),
                            ("T1b", "ratio_core", "Dec 2026 rate SD / core PCE SD rank (low = compressed)", True),
                            ("T1c", "ratio_u", "Dec 2026 rate SD / unemployment SD rank", True),
                            ("T1d", "iqr_rate", "Dec 2026 rate IQR rank", True),
                            ("T1e", "cluster25", "Dec 2026 25bp cluster share rank (high = clustered)", False)]:
    k, p = rank_p(H[col], N6[col], low)
    pct = float(np.mean(H[col] <= N6[col] + 1e-12) * 100)
    R[tid] = dict(value=float(N6[col]), k=k, n=len(H), p=p, percentile=pct, rank_from_low=int(np.sum(H[col] < N6[col] - 1e-12)) + 1, beta=beta_card(k, len(H)))
    test(tid, desc, float(N6[col]), len(H), p, "low" if low else "high")
# T1f all SEPs before Dec 2026
prior = EV[EV.meeting < "20261209"]; k, p = rank_p(prior.ratio_core, N6.ratio_core)
R["T1f"] = dict(value=float(N6.ratio_core), k=k, n=len(prior), p=p, percentile=float(np.mean(prior.ratio_core <= N6.ratio_core) * 100))
test("T1f", "Dec 2026 rate/core ratio rank among all SEPs 2012-Sep 2026", float(N6.ratio_core), len(prior), p, "low")
# T1g ZLB excluded
Hz = H[~H.zlb]; k, p = rank_p(Hz.ratio_core, N6.ratio_core)
R["T1g"] = dict(n=len(Hz), excluded=H[H.zlb].meeting.tolist(), k=k, p=p, prior_only=len(Hz) < 8)
test("T1g", "rate/core ratio rank, ZLB-constrained Decembers excluded", float(N6.ratio_core), len(Hz), p, "low",
     family="prior_only" if len(Hz) < 8 else "BH16")
# T1h regression prediction
X = sm.add_constant(H[["sd_core", "sd_u"]].values); f = sm.OLS(H.sd_rate.values, X).fit()
x0 = np.array([1, N6.sd_core, N6.sd_u]); pred = float(x0 @ f.params)
se_pred = float(np.sqrt(f.scale * (1 + x0 @ np.linalg.inv(X.T @ X) @ x0))); tstat = (N6.sd_rate - pred) / se_pred
p_h = float(2 * stats.t.sf(abs(tstat), len(H) - 3))
R["T1h"] = dict(coef=f.params.tolist(), r2=float(f.rsquared), pred=pred, se_pred=se_pred, actual=float(N6.sd_rate), t=float(tstat), p=p_h,
                pi90=[pred - stats.t.ppf(.95, len(H) - 3) * se_pred, pred + stats.t.ppf(.95, len(H) - 3) * se_pred])
test("T1h", "Dec 2026 rate SD vs prediction from core and unemployment SD (n=14 Decembers), two-sided", float(tstat), len(H), p_h, "two-sided")

# ---------------- T2 ----------------
def t2_frame(meetings):
    out = []
    for m in meetings:
        ya = str(int(m[:4]) + 1); x = ind[ind.meeting == m]
        y = x[x.year == ya][["person", "ff", "core", "u"]]; lr = x[x.year == "LR"][["person", "u", "ff"]].rename(columns={"u": "lru", "ff": "lrff"})
        z = y.merge(lr, on="person").dropna(subset=["ff", "core", "u", "lru", "lrff"]); z["ugap"] = z.u - z.lru; z["meeting"] = m; out.append(z)
    return pd.concat(out, ignore_index=True)
XV = ["core", "ugap", "lrff"]
def demean(z, cols): return z[cols] - z.groupby("meeting")[cols].transform("mean")
def fit_b(z):
    A = demean(z, XV).values; y = demean(z, ["ff"]).values.ravel(); return np.linalg.lstsq(A, y, rcond=None)[0]
def lomo(z):
    per = {}; ssd = ssf = 0.0
    for m, g in z.groupby("meeting"):
        b = fit_b(z[z.meeting != m]); fit = g[XV].values @ b
        sd_ = np.sum((g.ff - g.ff.mean()) ** 2); sf = np.sum((fit - fit.mean()) ** 2); ssd += sd_; ssf += sf
        per[m] = dict(n=len(g), sd_dot=float(g.ff.std(ddof=1)), sd_fit=float(np.std(fit, ddof=1)), ratio=float(np.sqrt(sd_ / sf)) if sf > 0 else np.nan, b_lomo=b.tolist())
    return float(np.sqrt(ssd / ssf)), per
def boot(z, B=2000):
    rng = np.random.default_rng(SEED); groups = {m: g for m, g in z.groupby("meeting")}; out = []
    for _ in range(B):
        zz = pd.concat([g.iloc[rng.integers(0, len(g), len(g))] for g in groups.values()], ignore_index=True)
        try: out.append(lomo(zz)[0])
        except Exception: pass
    return np.array(out)
def fe_fit(z):
    A = sm.add_constant(demean(z, XV).values, has_constant="add"); y = demean(z, ["ff"]).values.ravel()
    groups = pd.factorize(z.person)[0]
    f = sm.OLS(y, A).fit(cov_type="cluster", cov_kwds={"groups": groups})
    return f
decm = sorted(m for m in ind.meeting.unique() if m[4:6] == "12"); allm = sorted(ind.meeting.unique())
for tid, ms in [("T2a", decm), ("T2b", allm)]:
    z = t2_frame(ms); f = fe_fit(z); ratio, per = lomo(z); bs = boot(z, 2000 if tid == "T2a" else 500)
    p = float(np.mean(bs >= 1)) if len(bs) else np.nan
    R[tid] = dict(n_obs=len(z), n_meetings=len(ms), coef=dict(zip(["const"] + XV, f.params.tolist())), se=dict(zip(["const"] + XV, f.bse.tolist())),
                  within_r2=float(f.rsquared), pooled_ratio=ratio, boot_ci90=[float(np.quantile(bs, .05)), float(np.quantile(bs, .95))], p=p, B=len(bs), per_meeting=per)
    test(tid, f"pooled excess tightness ratio, leave-one-meeting-out rule ({'Decembers' if tid=='T2a' else 'all SEPs'}); p = share of bootstrap >= 1",
         ratio, len(z), p, "low")
    if tid == "T2a": ZDEC, FDEC = z, f
# per-meeting leave-one-meeting-out ratios, one file per rule (follow-up fix: the old single t2_meetings.csv held only the all-SEP rule)
for tid, fn in [("T2b", "t2_meetings_allsep_rule.csv"), ("T2a", "t2_meetings_dec_rule.csv")]:
    pd.DataFrame([dict(meeting=m, **{k: v for k, v in d.items() if k != "b_lomo"}) for m, d in R[tid]["per_meeting"].items()]).to_csv(O / fn, index=False)
# T2c: Dec 2026 projection
b = fit_b(ZDEC)
cors = []
for m, g in ZDEC.groupby("meeting"):
    c = g[["core", "u", "lru", "lrff"]].corr().values
    if not np.isnan(c).any(): cors.append(c)
C = np.mean(cors, axis=0); d26 = dist("20261209")
sds = np.array([np.std(d26["core"], ddof=1), np.std(d26["u"], ddof=1), np.std(d26["lru"], ddof=1), np.std(d26["lrff"], ddof=1)])
S = C * np.outer(sds, sds); Amap = np.array([[1, 0, 0, 0], [0, 1, -1, 0], [0, 0, 0, 1]])
pred_sd = float(np.sqrt(b @ Amap @ S @ Amap.T @ b)); obs_sd = float(np.std(d26["dots"], ddof=1)); ratio26 = obs_sd / pred_sd
hist_ratios = [R["T2a"]["per_meeting"][m]["ratio"] for m in decm]; k, p = rank_p(hist_ratios, ratio26)
R["T2c"] = dict(b=b.tolist(), avg_corr=C.round(3).tolist(), sd_inputs=dict(zip(["core", "u", "lru", "lrff"], sds.round(4).tolist())),
                pred_sd=pred_sd, obs_sd=obs_sd, ratio=ratio26, hist_ratios=dict(zip(decm, hist_ratios)), k=k, p=p,
                below_all=bool(ratio26 < min(hist_ratios)), inside_range=bool(min(hist_ratios) <= ratio26 <= max(hist_ratios)))
test("T2c", "Dec 2026 excess tightness ratio (observed / rule-predicted SD, historical correlations) rank among 2012-2020 Dec ratios", ratio26, 9, p, "low")
# post-hoc like-for-like (D2): historical Decembers through the same marginal-SD + average-correlation construction
lfl = {}
for m in decm:
    g = ZDEC[ZDEC.meeting == m]; bm = fit_b(ZDEC[ZDEC.meeting != m]); Cm = np.mean([c for mm, c in zip(sorted(ZDEC.meeting.unique()), cors) if mm != m], axis=0)
    dm = dist(m); sm_ = np.array([np.std(dm["core"], ddof=1), np.std(dm["u"], ddof=1), np.std(dm["lru"], ddof=1), np.std(dm["lrff"], ddof=1)])
    lfl[m] = float(np.std(dm["dots"], ddof=1) / np.sqrt(bm @ Amap @ (Cm * np.outer(sm_, sm_)) @ Amap.T @ bm))
k2, p2 = rank_p(list(lfl.values()), ratio26); R["T2c_lfl"] = dict(hist=lfl, k=k2, p=p2)
test("T2c_D2", "post-hoc: T2c vs historical ratios built the same approximate way", ratio26, 9, p2, "low", family="post_hoc", note="D2, not pre-registered")

# ---------------- T3 ----------------
def zlb_meeting(m):
    ya = str(int(m[:4]) + 1); x = ind[(ind.meeting == m) & (ind.year == ya)].ff; return zlb(x.values)
ZLBM = {m: zlb_meeting(m) for m in allm}
tr = []
for a, c in zip(allm[:-1], allm[1:]):
    Y = str(int(a[:4]) + 1)
    A_ = ind[(ind.meeting == a) & (ind.year == Y)].set_index("person"); C_ = ind[(ind.meeting == c) & (ind.year == Y)].set_index("person")
    LA = ind[(ind.meeting == a) & (ind.year == "LR")].set_index("person").ff; LC = ind[(ind.meeting == c) & (ind.year == "LR")].set_index("person").ff
    med = float(A_.ff.median())
    for pers in sorted(set(A_.index) & set(C_.index)):
        tr.append(dict(trans=f"{a}-{c}", prev=a, curr=c, person=pers, d_dot=C_.ff[pers] - A_.ff[pers], d_core=C_.core[pers] - A_.core[pers],
                       d_u=C_.u[pers] - A_.u[pers], d_lrff=LC.get(pers, np.nan) - LA.get(pers, np.nan), gap=med - A_.ff[pers], dot_prev=A_.ff[pers],
                       zlb_any=ZLBM[a] or ZLBM[c]))
T3 = pd.DataFrame(tr).dropna(subset=["d_dot", "d_core", "d_u", "d_lrff"]).reset_index(drop=True)
def t3_fit(z, gapcol="gap"):
    X = pd.get_dummies(z.trans, drop_first=True, dtype=float); X[["d_core", "d_u", "d_lrff", "g"]] = z[["d_core", "d_u", "d_lrff", gapcol]].values
    X = sm.add_constant(X); f = sm.OLS(z.d_dot.values, X).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(z.person)[0]})
    return f
f3 = t3_fit(T3); g = float(f3.params["g"]); se = float(f3.bse["g"]); p3 = float(stats.norm.sf(g / se))
R["T3a"] = dict(n=len(T3), transitions=int(T3.trans.nunique()), persons=int(T3.person.nunique()), g=g, se=se, p=p3, ci90=[g - 1.645 * se, g + 1.645 * se],
                b=dict(d_core=float(f3.params["d_core"]), d_u=float(f3.params["d_u"]), d_lrff=float(f3.params["d_lrff"])))
test("T3a", "revision pull toward previous median, g (one-sided g>0), transition FE, cluster by person", g, len(T3), p3, "high")
rng = np.random.default_rng(SEED); gp = []
prevdots = {m: ind[(ind.meeting == m) & (ind.year == str(int(m[:4]) + 1))].set_index("person").ff for m in allm}
for _ in range(500):
    z = T3.copy(); pg = []
    for r in z.itertuples():
        others = prevdots[r.prev].drop(r.person); pg.append(float(others.iloc[rng.integers(len(others))]) - r.dot_prev)
    z["gap_p"] = pg; gp.append(float(t3_fit(z, "gap_p").params["g"]))
gp = np.array(gp); pd.DataFrame({"g_placebo": gp}).to_csv(O / "t3_placebo.csv", index=False)
p3b = float(np.mean(gp >= g)); R["T3b"] = dict(g=g, placebo_mean=float(gp.mean()), placebo_ci90=[float(np.quantile(gp, .05)), float(np.quantile(gp, .95))], p=p3b, draws=len(gp))
test("T3b", "placebo: g vs pull toward a random peer's previous dot (p = share of placebo g >= g)", g - float(gp.mean()), len(T3), p3b, "high")
Tz = T3[~T3.zlb_any]; f3c = t3_fit(Tz); gc, sec = float(f3c.params["g"]), float(f3c.bse["g"])
R["T3c"] = dict(n=len(Tz), transitions=int(Tz.trans.nunique()), g=gc, se=sec, p=float(stats.norm.sf(gc / sec)))
test("T3c", "T3a excluding ZLB-constrained transitions", gc, len(Tz), R["T3c"]["p"], "high")

# ---------------- T4 ----------------
tb = pd.read_excel(D / "raw/spf/Individual_TBILL.xlsx"); cp = pd.read_excel(D / "raw/spf/Individual_COREPCE.xlsx")
sp = tb[["YEAR", "QUARTER", "ID", "TBILL6"]].merge(cp[["YEAR", "QUARTER", "ID", "COREPCEB"]], on=["YEAR", "QUARTER", "ID"])
sp = sp[(sp.QUARTER == 4) & (sp.YEAR.between(2012, 2026))].dropna(subset=["TBILL6", "COREPCEB"])
SPF = sp.groupby("YEAR").agg(n=("ID", "size"), sd_tbill=("TBILL6", lambda s: s.std(ddof=1)), sd_core=("COREPCEB", lambda s: s.std(ddof=1))).reset_index()
SPF["ratio_spf"] = SPF.sd_tbill / SPF.sd_core
DEC["year"] = DEC.meeting.str[:4].astype(int); SPF = SPF.merge(DEC[["year", "ratio_core"]].rename(columns={"year": "YEAR", "ratio_core": "ratio_fomc"}), on="YEAR")
SPF["rel"] = SPF.ratio_fomc / SPF.ratio_spf
Hs = SPF[SPF.YEAR < 2026]; s26 = SPF[SPF.YEAR == 2026].iloc[0]
for tid, col, desc in [("T4a", "ratio_spf", "SPF Q4 2026 SD(T-bill) / SD(core PCE) rank among Q4 2012-2025"),
                       ("T4b", "rel", "FOMC ratio / SPF ratio for 2026, rank among 2012-2025")]:
    k, p = rank_p(Hs[col], s26[col]); R[tid] = dict(value=float(s26[col]), k=k, n=len(Hs), p=p, median_hist=float(Hs[col].median()))
    test(tid, desc, float(s26[col]), len(Hs), p, "low")
SPF.to_csv(O / "t4_spf.csv", index=False)

# ---------------- BH + labels + verdict ----------------
T = pd.DataFrame(TESTS); fam = T.family == "BH16"
from statsmodels.stats.multitest import multipletests
T["bh_p"] = np.nan; T.loc[fam, "bh_p"] = multipletests(T.loc[fam, "p"], alpha=0.10, method="fdr_bh")[1]
T3_WITHDRAWN = ("T3a", "T3b", "T3c")  # v4: the test cannot identify a pull toward the median (REVISIONS.md)
def label(r):
    if r.test_id in T3_WITHDRAWN: return "WITHDRAWN (v4)"
    if r.family == "prior_only": return "INCONCLUSIVE (prior-only)"
    if r.family == "post_hoc": return "POST-HOC (not a verdict)"
    if r.p < 0.10 and r.bh_p < 0.10: return "HOLDS"
    if r.p < 0.10: return "WEAK"
    return "KILLED" if r.test_id not in ("T1h",) else ("H0 consistent" if r.p >= 0.10 else "H0 rejected")
T.loc[T.test_id.isin(T3_WITHDRAWN), "note"] = "v4: transition fixed effects absorb the median, so g is mean reversion; see REVISIONS.md"
T["verdict"] = T.apply(label, axis=1); BH = dict(zip(T.test_id, T.bh_p))
T.to_csv(O / "tests.csv", index=False)
fam_size = int(fam.sum())
low_t1 = (BH["T1a"] < 0.10) or (BH["T1b"] < 0.10); t1h_rej = BH["T1h"] < 0.10
H0_killed = t1h_rej or (BH["T1a"] < 0.10 and BH["T1b"] < 0.10)
H1_kills = dict(T1b_not_low=R["T1b"]["k"] / 1.0 > 2, g_le_0=R["T3a"]["g"] <= 0, placebo=R["T3b"]["p"] >= 0.10, T2c_inside=R["T2c"]["inside_range"])
H2_kills = dict(T2c_below_all=R["T2c"]["below_all"], T2a_compression=(R["T2a"]["pooled_ratio"] < 1 and BH["T2a"] < 0.10))
H3_kills = dict(T4a_above_median=R["T4a"]["value"] > R["T4a"]["median_hist"], T4b_low=BH["T4b"] < 0.10)
if not low_t1 and not t1h_rej: verdict = "H0"
elif not any(H3_kills.values()) and R["T4a"]["p"] <= 2 / 15: verdict = "H3"
elif R["T3a"]["g"] > 0 and BH["T3a"] < 0.10 and R["T3b"]["p"] < 0.10 and R["T2c"]["below_all"]: verdict = "H1"
elif not any(H2_kills.values()): verdict = "H2"
else: verdict = "inconclusive"
R.update(bh=BH, family_size=fam_size, H0_killed=H0_killed, H1_kills=H1_kills, H2_kills=H2_kills, H3_kills=H3_kills, verdict=verdict)
EV.to_csv(O / "events.csv", index=False)
json.dump(R, open(O / "results.json", "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
print(T[["test_id", "statistic", "n", "p", "bh_p", "verdict", "family"]].to_string(index=False))
print("verdict:", verdict, "| H1 kills", H1_kills, "| H2 kills", H2_kills, "| H3 kills", H3_kills)
