# POST-HOC desk check (25 Dec 2026). Not pre-registered; decides no pre-registered test. Written by the research desk after the results were known,
# copied here unchanged below this header. Results: outputs/posthoc_tfit_size.json
# Correction to the label below: the case named "iid_t3_normalX" draws NORMAL errors, not t(3) errors, because of the else-branch in one().
# So its 5.7% does not show that the fit is sound on fat tails. See check_tfit_covariance.py, which draws real t(3) errors.
"""Is the tail-audit t-fit p-value honest? Size of the t-fit test of bR - bB = 0 on the H6 design with clean iid errors.
Usage: python check_tfit_size.py <repo> <out_json>"""
import json, sys
from pathlib import Path
from multiprocessing import Pool
import numpy as np, pandas as pd
from scipy import stats
import importlib.util
REPO = Path(sys.argv[1]); OUTF = Path(sys.argv[2]); ST = REPO / "domestic/quantitative/2026-12-hike-and-equities"
spec = importlib.util.spec_from_file_location("fw_common", ST / "run" / "common.py"); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
P = pd.read_csv(ST / "outputs/fomc_event_panel.csv", parse_dates=["date"]).set_index("date")
D = P.loc["2003-01-02":].dropna(subset=["r_spx", "dreal", "dbe"]); X = D[["dreal", "dbe"]].values; n = len(D); R = np.array([0.0, 1.0, -1.0])
def one(a):
    seed, kind = a; rng = np.random.default_rng(seed)
    e = rng.standard_t(3, n) if kind == "iid_t3" else (rng.standard_t(5, n) if kind == "iid_t5" else rng.standard_normal(n))
    Xs = X if not kind.endswith("_normalX") else rng.standard_normal((n, 2))
    t = C.t_fit(e, Xs, iters=300, cov="em"); d = float(R @ t["b"]); s = float(np.sqrt(R @ t["cov"] @ R)); p = float(2 * stats.t.sf(abs(d / s), n - 3))
    pc = float(2 * stats.t.sf(abs(t["b"][1] / t["se"][1]), n - 3))
    return p, pc
if __name__ == "__main__":
    out = {}
    with Pool(4) as pool:
        for kind in ("iid_t3", "iid_t5", "iid_normal", "iid_t3_normalX"):
            r = np.array(pool.map(one, [(s, kind) for s in range(600)], chunksize=10))
            out[kind] = dict(M=600, diff_reject_5pct=float(np.mean(r[:, 0] < 0.05)), diff_reject_1pct=float(np.mean(r[:, 0] < 0.01)), single_coef_reject_5pct=float(np.mean(r[:, 1] < 0.05)))
            print(kind, out[kind], flush=True)
    OUTF.write_text(json.dumps(out, indent=1))
