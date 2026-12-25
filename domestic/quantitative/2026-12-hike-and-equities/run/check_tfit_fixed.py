"""POST-HOC (25 Dec 2026, not pre-registered). Every slope in the repo that was tested with common.t_fit, rerun from the committed panels.
Columns: p_published_formula (cov="em"), p_factor (information factor put back), p_new (random-sign test) and its 90% range.
p-values come from common.t_sign_test. The ranges are the same test inverted with tfit_batch (a faster fit of the same model) and 49,999 sign
patterns, because common.t_sign_range would take about 6 minutes here. Writes outputs/posthoc_tfit_fixed.csv. Overwrites no published result."""
import sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np, pandas as pd, statsmodels.api as sm
from scipy import stats
sys.path.insert(0, str(Path(__file__).parent)); import common as C  # noqa: E402
from tfit_batch import score, signs  # noqa: E402
REPO = Path(__file__).resolve().parents[4]; Q = REPO / "domestic/quantitative"; HE = Q / "2026-12-hike-and-equities/outputs"; HS = Q / "2026-12-hiking-into-supply/outputs"


def cases():
    """(study, test, y, X, contrast on the X columns, Newey-West lag or None for the study's own rule)"""
    P = pd.read_csv(HE / "fomc_event_panel.csv", parse_dates=["date"]).set_index("date"); D = P.dropna(subset=["r_spx", "d2y"]); X = np.column_stack([D.d2y, D.hike, D.hike * D.d2y]); s = "hike-and-equities"
    for i, nm in enumerate(["2y surprise slope", "hike dummy", "hike x surprise"]): yield s, "H5 " + nm, D.r_spx, X, np.eye(3)[i], None
    D = P.loc["2003-01-02":].dropna(subset=["r_spx", "dreal", "dbe"]); X = D[["dreal", "dbe"]].values
    for nm, c in (("real slope", [1, 0]), ("breakeven slope", [0, 1]), ("gap", [1, -1])): yield s, "H6 " + nm, D.r_spx, X, c, None
    E = D[~D.index.year.isin([2008, 2009])]; yield s, "H6 gap without 2008-09", E.r_spx, E[["dreal", "dbe"]].values, [1, -1], None
    W = pd.read_csv(HE / "h8_event_windows.csv", parse_dates=["date"]).set_index("date")
    for nm, yc, xc in (("HY spread", "dhy_20", "d2y"), ("CCC minus BB", "dcccbb_20", "d2y"), ("credit-equity beta", "dhy_day", "r_spx")): Z = W.dropna(subset=[yc, xc]); yield s, "H8 " + nm, Z[yc], Z[[xc]].values, [1], None
    s = "hiking-into-supply"; H = pd.read_csv(HS / "h3_panel_with_share.csv", parse_dates=["date"])
    for tag, xs in (("H3-a", ["d2y"]), ("H3-b", ["dreal", "dbe"])):
        d = H.dropna(subset=["r_spx", "s"] + xs).copy(); d["sc"] = d.s - d.s.mean(); X = np.column_stack([d[xs].values, d.sc] + [d[q] * d.sc for q in xs]); nm = xs + ["share"] + [q + " x share" for q in xs]
        for i, q in enumerate(nm): yield s, f"{tag} {q}", d.r_spx, X, np.eye(len(nm))[i], None
    for tag in ("hikes", "hawk"):
        d0 = pd.read_csv(HS / f"h4_events_{tag}.csv", parse_dates=["date"])
        for yc in ("nfci4", "nfci8", "hy20"): d = d0.dropna(subset=[yc, "s"]).sort_values("date"); yield s, f"H4 {tag} {yc}", d[yc], d[["supply"]].values, [1], None
    s = "data-lost-its-grip"; PR = ["Core_CPI_MoM", "Nonfarm_Payrolls", "Unemployment_Rate", "Core_Retail_Sales_MoM", "Core_PPI_MoM", "ISM_Manufacturing_PMI"]; zc = ["z_" + i for i in PR]
    A = pd.read_csv(Q / "2026-12-data-lost-its-grip/data/daily_panel.csv", parse_dates=["date"]).set_index("date"); A = A[(A.index >= "2008-03-01") & (A.index <= "2026-12-10")].copy(); A["post"] = A.post42
    S = A[(A[["r_" + i for i in PR]].sum(axis=1) > 0) & (A.zlb == 0)].dropna(subset=["d2y"]).copy(); T = S[S.post == 0]; S["E"] = S[zc].values @ np.linalg.lstsq(np.column_stack([np.ones(len(T)), T[zc]]), T.d2y, rcond=None)[0][1:]
    for nm, d, x in (("H1a change after a hike", S, "E"), ("H1b core CPI", S[S.r_Core_CPI_MoM == 1], "z_Core_CPI_MoM"), ("H1c payrolls", S[S.r_Nonfarm_Payrolls == 1], "z_Nonfarm_Payrolls")): yield s, nm, d.d2y, np.column_stack([d[x], d[x] * d.post]), [0, 1], 4
    up, dn = S.E.clip(lower=0), S.E.clip(upper=0); yield s, "H2 dp minus dm", S.d2y, np.column_stack([up, dn, up * S.post, dn * S.post]), [0, 0, 1, -1], 4
    s = "first-print-payrolls"; e = pd.read_csv(Q / "2026-12-first-print-payrolls/outputs/p5_events.csv")
    for h, hn in (("d0", "release day"), ("d3", "t+3")):
        for i, nm in enumerate(("payrolls", "unemployment")): yield s, f"P5 {nm}, {hn}", e[h], e[["z_nfp", "z_ur"]].values, np.eye(2)[i], None
    m = pd.read_parquet(REPO / "data/processed/fpp_fred_monthly.parquet"); m = pd.DataFrame({"du": m["UNRATE"].diff(), "dp": m["PAYEMS"].diff()}).loc["1948-02-01":]; m = m[~((m.index >= "2020-03-01") & (m.index <= "2021-12-01"))].dropna()
    for w in (24, 36): v = m[(m.index > pd.Timestamp("2026-11-01") - pd.DateOffset(months=w)) & (m.index <= "2026-11-01")]; yield s, f"P6 slope {w}m", v.du, v[["dp"]].values, [1], None


def sign_range(y, X, c, est, se, level=.90):
    """Values of c'b the random-sign test does not reject: a coarse grid, then a fine one around each edge."""
    Xc = np.column_stack([np.ones(len(y)), X]); x = Xc @ (c / (c @ c)); Z = Xc @ np.linalg.svd(c[None])[2][1:].T; S = signs(len(y), 49999, 5)
    pv = lambda g, s: np.concatenate([score(y - g[i:i + 50, None] * x, Z, x, s)[0] for i in range(0, len(g), 50)]); edge = []
    for side in (-1, 1):
        g = est + side * np.linspace(0, 8, 161) * se; k = int(np.argmax(pv(g, S[:, :4999]) < 1 - level)); assert k, "no edge found"
        f = np.linspace(g[max(k - 5, 0)], g[min(k + 5, 160)], 81); q = pv(f, S) < 1 - level; edge.append(float(f[int(np.argmax(q)) - 1])); assert q.any() and not q[0]
    return edge


def one(a):
    study, test, y, X, c, lag = a; y, X, c = np.asarray(y, float), np.asarray(X, float), np.r_[0, np.asarray(c, float)]; n, k = len(y), len(c)
    f = C.ols_hac(y, X) if lag is None else sm.OLS(y, sm.add_constant(X, has_constant="add")).fit(cov_type="HAC", cov_kwds={"maxlags": lag}); bo = float(c @ np.asarray(f.params)); so = float(np.sqrt(c @ np.asarray(f.cov_params()) @ c))
    r = dict(study=study, test=test, n=n, b_ols=bo, p_ols=float(2 * stats.norm.sf(abs(bo / so))), ols90_lo=bo - 1.645 * so, ols90_hi=bo + 1.645 * so)
    for nm, cov in (("p_published_formula", "em"), ("p_factor", "information")): t = C.t_fit(y, X, cov=cov); b = float(c @ t["b"]); r[nm] = float(2 * stats.t.sf(abs(b) / np.sqrt(c @ t["cov"] @ c), n - k))
    q = C.t_sign_test(y, X, c); lo, hi = sign_range(y, X, c, b, max(so, float(np.sqrt(c @ t["cov"] @ c))))
    return {**r, "nu": t["nu"], "b_tfit": b, "p_new": q["p"], "p_new_lower": q["p_lower"], "p_new_upper": q["p_upper"], "new90_lo": lo, "new90_hi": hi}


if __name__ == "__main__":
    with Pool(4) as pool: R = pd.DataFrame(pool.map(one, list(cases()), chunksize=1))
    R.to_csv(HE / "posthoc_tfit_fixed.csv", index=False, float_format="%.5g")
    print(R.drop(columns=["study", "p_new_lower", "p_new_upper"]).round(4).to_string()); print("slopes", len(R), "| published p < 0.05:", int((R.p_published_formula < .05).sum()), "| new p < 0.05:", int((R.p_new < .05).sum()))
