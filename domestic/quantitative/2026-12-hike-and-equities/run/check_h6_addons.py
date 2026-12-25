# POST-HOC desk check (25 Dec 2026). Not pre-registered; decides no pre-registered test. Written by the research desk after the results were known,
# copied here unchanged below this header. Results: outputs/posthoc_h6_addons.json
"""H6 add-ons. Usage: python check_h6_addons.py <repo_path> <out_json>
(1) t-fit leg false-positive rate with more runs (4 processes). (2) Which slope differs on FOMC days vs ordinary days."""
import json, sys
from pathlib import Path
from multiprocessing import Pool
import numpy as np, pandas as pd
import statsmodels.api as sm
from scipy import stats
import importlib.util

REPO = Path(sys.argv[1]); OUTF = Path(sys.argv[2])
ST = REPO / "domestic/quantitative/2026-12-hike-and-equities"
spec = importlib.util.spec_from_file_location("fw_common", ST / "run" / "common.py"); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
R = np.array([0.0, 1.0, -1.0])
P = pd.read_csv(ST / "outputs/fomc_event_panel.csv", parse_dates=["date"]).set_index("date")
D = P.loc["2003-01-02":].dropna(subset=["r_spx", "dreal", "dbe"])
y = D.r_spx.values; X = D[["dreal", "dbe"]].values; n = len(y); Xc = np.column_stack([np.ones(n), X])
Xr = np.column_stack([np.ones(n), X.sum(1)]); br = np.linalg.lstsq(Xr, y, rcond=None)[0]; fr = Xr @ br; er = y - fr
BH_RAW = 0.10 / 6


def one(seed):
    rng = np.random.default_rng(seed)
    res = []
    for kind in ("wild", "shuffle"):
        ys = fr + rng.choice([-1.0, 1.0], n) * er if kind == "wild" else rng.permutation(y)
        t = C.t_fit(ys, X, iters=300, cov="em"); dt_ = float(R @ t["b"]); st_ = float(np.sqrt(R @ t["cov"] @ R)); pt = float(2 * stats.t.sf(abs(dt_ / st_), n - 3))
        f = sm.OLS(ys, Xc).fit(cov_type="HAC", cov_kwds={"maxlags": C.nw_lag(n)}); d = float(R @ f.params); se = float(np.sqrt(R @ f.cov_params() @ R))
        ph = float(2 * stats.norm.sf(abs(d / se)))
        res.append((pt, ph, d, dt_))
    return res


if __name__ == "__main__":
    M = 1000
    with Pool(4) as pool:
        rs = pool.map(one, range(1000, 1000 + M), chunksize=10)
    A = np.array(rs)  # M x 2 x 4
    out = {"tfit_leg": {}}
    for i, kind in enumerate(("wild_null_imposed", "shuffle_returns")):
        pt, ph, d, dt_ = A[:, i, 0], A[:, i, 1], A[:, i, 2], A[:, i, 3]
        ok = (d < 0) & (ph <= BH_RAW) & (pt < 0.05) & (np.abs(dt_ - d) / np.abs(d) <= 0.25)   # the study's HOLDS rule
        out["tfit_leg"][kind] = dict(M=M, tfit_reject_5pct=float(np.mean(pt < 0.05)), tfit_reject_1pct=float(np.mean(pt < 0.01)),
                                     share_tfit_p_at_or_below_0p00025=float(np.mean(pt <= 0.00025)),
                                     hac_reject_5pct=float(np.mean(ph < 0.05)), full_HOLDS_rule_fires=float(ok.mean()),
                                     full_HOLDS_rule_fires_either_sign=float(np.mean((ph <= BH_RAW) & (pt < 0.05) & (np.abs(dt_ - d) / np.abs(d) <= 0.25))))
    # (2) which slope differs on FOMC days
    def fred(sid):
        s = pd.read_csv(REPO / "data/raw/fred" / f"{sid}.csv"); s.columns = ["date", sid]; s["date"] = pd.to_datetime(s["date"])
        return pd.to_numeric(s.set_index("date")[sid], errors="coerce").dropna()
    j = json.loads((REPO / "data/raw/yahoo/IDX_GSPC.json").read_text())["chart"]["result"][0]
    spx = pd.Series(j["indicators"]["quote"][0]["close"], index=pd.to_datetime(j["timestamp"], unit="s").normalize()).dropna()
    spx = spx[~spx.index.duplicated(keep="last")]
    daily = pd.DataFrame({"r_spx": np.log(spx).diff() * 100, "dreal": fred("DFII10").diff() * 100, "dbe": fred("T10YIE").diff() * 100}).dropna().loc["2003-01-02":"2026-10-28"]
    ev = pd.read_csv(ST / "data/fomc_meetings_1994_2026.csv", parse_dates=["decision_date"])
    ND = daily[~daily.index.isin(set(ev.decision_date))]
    A_ = pd.concat([D[["r_spx", "dreal", "dbe"]].assign(f=1.0), ND.assign(f=0.0)]).sort_index()
    Xp = np.column_stack([np.ones(len(A_)), A_.dreal, A_.dbe, A_.f, A_.f * A_.dreal, A_.f * A_.dbe])
    fp = sm.OLS(A_.r_spx.values, Xp).fit(cov_type="HC3")
    nm = ["const", "dreal", "dbe", "fomc", "fomc_x_dreal", "fomc_x_dbe"]
    out["pooled_interactions_hc3"] = {k: dict(b=float(b), se=float(s), p=float(p)) for k, b, s, p in zip(nm, fp.params, fp.bse, fp.pvalues)}
    out["pooled_interactions_hc3"]["n"] = int(len(A_))
    # ordinary days by sub-period, to show the every-day gap is not one episode
    per = {}
    for a, b in [("2003", "2007"), ("2008", "2009"), ("2010", "2014"), ("2015", "2019"), ("2020", "2021"), ("2022", "2026")]:
        Z = ND.loc[a:b]; f = sm.OLS(Z.r_spx.values, sm.add_constant(Z[["dreal", "dbe"]].values)).fit(cov_type="HC3")
        d = float(R @ f.params); se = float(np.sqrt(R @ f.cov_params() @ R))
        per[f"{a}-{b}"] = dict(n=len(Z), b_real=float(f.params[1]), b_be=float(f.params[2]), diff=d, z=d / se)
    out["ordinary_days_by_period"] = per
    # sd of regressors on FOMC vs ordinary days
    out["sd"] = dict(fomc=dict(dreal=float(D.dreal.std()), dbe=float(D.dbe.std()), r=float(D.r_spx.std()), corr_real_be=float(D.dreal.corr(D.dbe))),
                     ordinary=dict(dreal=float(ND.dreal.std()), dbe=float(ND.dbe.std()), r=float(ND.r_spx.std()), corr_real_be=float(ND.dreal.corr(ND.dbe))))
    OUTF.write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=0))
