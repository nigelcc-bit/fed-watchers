"""POST-HOC (25 Dec 2026, not pre-registered). Is t_fit's covariance formula wrong, or is the model misspecified for this data?
Usage: python check_tfit_covariance.py <repo> <out_json>

common.t_fit reports cov = s2 * inv(X' W X). At the maximum E[weights] gives s2 * inv(X'WX) ~ tau^2 * inv(X'X), with tau the t scale.
That is the EM "complete data" covariance. The Fisher information of a t regression is (nu+1)/(nu+3) * X'X / tau^2, so the asymptotic
covariance is larger by (nu+3)/(nu+1): 1.5x in variance (1.22x in standard error) at nu = 3, and 1x as nu goes to infinity.
Test: if the formula is the fault, the false-positive rate is too high on textbook data (iid t(3) errors, standard normal regressors)
and goes back to about 5% once the factor is applied. If only the design is the fault, textbook data is fine.
Note: the desk script check_tfit_size.py labels one case "iid_t3_normalX" but its else-branch draws NORMAL errors, so that case
never tested fat tails. Here the errors really are t(3)."""
import importlib.util, json, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
REPO = Path(sys.argv[1]); ST = REPO / "domestic/quantitative/2026-12-hike-and-equities"
spec = importlib.util.spec_from_file_location("fw_common", ST / "run/common.py"); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
P = pd.read_csv(ST / "outputs/fomc_event_panel.csv", parse_dates=["date"]).set_index("date")
D = P.loc["2003-01-02":].dropna(subset=["r_spx", "dreal", "dbe"]); X = D[["dreal", "dbe"]].values; y = D.r_spx.values; n = len(D)
Xr = np.column_stack([np.ones(n), X.sum(1)]); fr = Xr @ np.linalg.lstsq(Xr, y, rcond=None)[0]; er = y - fr
R = np.array([0.0, 1.0, -1.0])
CASES = {"t3_errors_normal_X_n190": 600, "t3_errors_normal_X_n1000": 300, "t3_errors_H6_design": 600, "t5_errors_H6_design": 400,
         "H6_returns_shuffled": 600, "H6_wild_null_imposed": 600}


def one(a):
    kind, seed = a; rng = np.random.default_rng(seed); m = 1000 if kind.endswith("n1000") else n
    Xs = rng.standard_normal((m, 2)) if "normal_X" in kind else X
    if kind.startswith("t3"): ys = rng.standard_t(3, m)
    elif kind.startswith("t5"): ys = rng.standard_t(5, m)
    elif "shuffled" in kind: ys = rng.permutation(y)
    else: ys = fr + rng.choice([-1.0, 1.0], n) * er
    t = C.t_fit(ys, Xs, iters=300, cov="em"); d = float(R @ t["b"]); s = float(np.sqrt(R @ t["cov"] @ R)); k = np.sqrt((t["nu"] + 3) / (t["nu"] + 1))
    return d, s, s * k, 2 * stats.t.sf(abs(d / s), m - 3), 2 * stats.t.sf(abs(d / (s * k)), m - 3), t["nu"]


if __name__ == "__main__":
    out = {}
    with Pool(4) as pool:
        for kind, M in CASES.items():
            r = np.array(pool.map(one, [(kind, 5000 + s) for s in range(M)], chunksize=10))
            out[kind] = dict(runs=M, reject_5pct_as_reported=float(np.mean(r[:, 3] < .05)), reject_5pct_with_information_factor=float(np.mean(r[:, 4] < .05)),
                             true_sd_of_estimate=float(r[:, 0].std(ddof=1)), mean_reported_se=float(r[:, 1].mean()), mean_corrected_se=float(r[:, 2].mean()),
                             median_nu=float(np.median(r[:, 5])))
            print(kind, {k: round(v, 4) for k, v in out[kind].items()}, flush=True)
    t = C.t_fit(y, X, cov="em"); d = float(R @ t["b"]); s = float(np.sqrt(R @ t["cov"] @ R)); k = float(np.sqrt((t["nu"] + 3) / (t["nu"] + 1)))
    out["H6_observed"] = dict(diff_t=d, nu=t["nu"], se_reported=s, p_reported=float(2 * stats.t.sf(abs(d / s), n - 3)), se_corrected=s * k,
                              p_corrected=float(2 * stats.t.sf(abs(d / (s * k)), n - 3)))
    print("H6_observed", out["H6_observed"]); Path(sys.argv[2]).write_text(json.dumps(out, indent=1))
