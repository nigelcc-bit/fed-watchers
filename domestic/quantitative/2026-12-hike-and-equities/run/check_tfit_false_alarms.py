"""POST-HOC (25 Dec 2026). False-alarm rate of six ways to get a p-value from the fat-tail fit, on simulated data with no effect.
Written by the research desk. C0 published formula, C1 factor put back, C2 second derivatives, C3 sandwich, C4 leverage-corrected, C5 random signs.
Usage: python check_tfit_false_alarms.py <fed-watchers> <out.json> [runs]   (10000 runs take about 40 seconds on 4 cores)"""
import sys, json, zlib; from pathlib import Path; from multiprocessing import Pool; import numpy as np, pandas as pd
from tfit_batch import *
Q = Path(sys.argv[1]) / "domestic/quantitative"; M = int(sys.argv[3]) if len(sys.argv) > 3 else 4000; CH = 500
P = pd.read_csv(Q / "2026-12-hike-and-equities/outputs/fomc_event_panel.csv", parse_dates=["date"]).set_index("date"); W = pd.read_csv(Q / "2026-12-hike-and-equities/outputs/h8_event_windows.csv", parse_dates=["date"]).set_index("date")
def design(d):
    if d == "H6": D = P.loc["2003-01-02":].dropna(subset=["r_spx", "dreal", "dbe"]); return D.r_spx.values, np.column_stack([np.ones(len(D)), D.dreal + D.dbe]), ((D.dreal - D.dbe) / 2).values
    if d == "H5": D = P.dropna(subset=["r_spx", "d2y"]); return D.r_spx.values, np.column_stack([np.ones(len(D)), D.hike, D.hike * D.d2y]), D.d2y.values
    D = W.dropna(subset=["dhy_20", "d2y"]); return D.dhy_20.values, np.ones((len(D), 1)), D.d2y.values
def noise(kind, y, Z, x, rng, B):
    n = len(y); f = Z @ np.linalg.lstsq(Z, y, rcond=None)[0]; r = y - f; xr = np.abs(x - x.mean()); sc = np.sqrt(.25 + (xr / xr.std()) ** 2)
    if kind == "signs": return f + rng.choice([-1., 1.], (B, n)) * r
    if kind == "shuffled": return rng.permuted(np.tile(y, (B, 1)), axis=1)
    if kind == "normal": return rng.standard_normal((B, n))
    if kind == "skewed": return rng.standard_t(3, (B, n)) + 1.5 * rng.standard_exponential((B, n)) ** 1.5
    if kind == "spread_skew": return (rng.standard_exponential((B, n)) ** 1.5 - 1.3293) * sc
    if kind.startswith("spread"): return rng.standard_t(3 if kind == "spread_t3" else 8, (B, n)) * sc
    return rng.standard_t(float(kind[1:]), (B, n))
CASES = [("textbook190", "t3"), ("textbook1000", "t3"), ("textbook190", "normal"), ("H6", "t3"), ("H6", "t5"), ("H6", "normal"), ("H6", "shuffled"), ("H6", "signs"), ("H6", "spread_t3"), ("H6", "spread_t8"),
         ("H5", "t3"), ("H5", "shuffled"), ("H5", "signs"), ("H5", "spread_t3"), ("H8", "t3"), ("H8", "t2.07"), ("H8", "shuffled"), ("H8", "signs"), ("H8", "spread_t3"), ("H8", "skewed"), ("H8", "spread_skew"), ("H5", "spread_skew"), ("textbook36", "t3"), ("textbook24", "t3")]
def job(a):
    (d, k), c = a; rng = np.random.default_rng([20261225, zlib.crc32((d + k).encode()), c]); B = CH
    if d.startswith("textbook"): n = int(d[8:]); y = np.zeros(n); Z = np.ones((n, 1)); x = rng.standard_normal(n)
    else: y, Z, x = design(d)
    o = tests(noise(k, y, Z, x, rng, B), Z, x, signs(len(x), seed=c)); return a, o["p"], o["nu"], o["est"], o["se"]
if __name__ == "__main__":
    res = {}
    with Pool(4) as pool:
        for a, p, nu, est, se in pool.imap_unordered(job, [(c, i) for c in CASES for i in range(M // CH)]): res.setdefault(a[0], []).append((p, nu, est, se))
    out = {}
    for c in CASES:
        r = res[c]; key = "/".join(c); out[key] = dict(runs=M, median_nu=float(np.median(np.concatenate([q[1] for q in r]))), sd_est=float(np.concatenate([q[2] for q in r]).std()))
        for m in ("C0", "C1", "C2", "C3", "C4", "C5"):
            pv = np.concatenate([q[0][m] for q in r]); out[key][m] = [float((pv < .05).mean()), float((pv < .01).mean())]
        print(f"{key:22s} nu {out[key]['median_nu']:6.2f} | 5%: " + "  ".join(f"{m} {100*out[key][m][0]:5.1f}" for m in ("C0", "C1", "C2", "C3", "C4", "C5")) + " | 1%: " + " ".join(f"{100*out[key][m][1]:4.1f}" for m in ("C0", "C1", "C2", "C3", "C4", "C5")), flush=True)
    big = [k for k in out if not k.startswith(("textbook36", "textbook24")) and "spread_skew" not in k]  # spread_skew was added after a 500-run trial, so it is outside the choice rule
    print("worst case, n>=100:", {m: round(100 * max(out[k][m][0] for k in big), 1) for m in ("C0", "C1", "C2", "C3", "C4", "C5")}); Path(sys.argv[2]).write_text(json.dumps(out, indent=1))
