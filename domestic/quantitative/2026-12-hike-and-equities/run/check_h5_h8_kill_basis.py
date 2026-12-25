"""POST-HOC (25 Dec 2026). What H5, H8 and hiking-into-supply H3 can and cannot rule out once the fat-tail p-value is fixed.
Smallest effects that matter, chosen after the results were known: H8 +1.5bp of HY spread per 1bp surprise; H5 -0.02% on the S&P per 1bp;
H3 -0.1132, stocks hurt twice as much (hiking-into-supply, outputs/posthoc_h3_h4_kill_basis.json).
Chance of finding = share of simulated samples with a true effect of that size where the two-sided p is below 0.05. The noise is the real misses
with random signs, taken two ways: "slope_zero" measures the misses with the slope forced to zero (the research desk's way; it counts part of any
real effect as noise and so understates the chance), "fitted" measures them from the fitted line.
Reads committed panels. Writes outputs/posthoc_h5_h8_kill_basis.json and hiking-into-supply/outputs/posthoc_h3_fat_tail.json (about 1 minute)."""
import json, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent)); from tfit_batch import fit, score, signs  # noqa: E402
Q = Path(__file__).resolve().parents[2]; HE = Q / "2026-12-hike-and-equities/outputs"; HS = Q / "2026-12-hiking-into-supply/outputs"
def data():
    W = pd.read_csv(HE / "h8_event_windows.csv").dropna(subset=["dhy_20", "d2y"]); P = pd.read_csv(HE / "fomc_event_panel.csv").dropna(subset=["r_spx", "d2y"]); H = pd.read_csv(HS / "h3_panel_with_share.csv").dropna(subset=["r_spx", "s", "d2y"]); s = H.s - H.s.mean(); o = lambda d: np.ones(len(d))
    mark = json.loads((HS / "posthoc_h3_h4_kill_basis.json").read_text())["H3_interaction"]["smallest_effect"]
    return {"H8": (W.dhy_20.values, np.column_stack([o(W)]), W.d2y.values, 1.5), "H5": (P.r_spx.values, np.column_stack([o(P), P.hike, P.hike * P.d2y]), P.d2y.values, -.02), "H3": (H.r_spx.values, np.column_stack([o(H), H.d2y, s]), (H.d2y * s).values, mark)}
D = data()
def hac(Y, Z, x):
    X = np.column_stack([Z, x]); n = len(x); lag = max(1, int(np.floor(4 * (n / 100) ** (2 / 9)))); G = np.linalg.inv(X.T @ X); B = Y @ X @ G; u = (Y - B @ X.T) * (X @ G)[:, -1]; v = (u ** 2).sum(1)
    for k in range(1, lag + 1): v = v + 2 * (1 - k / (lag + 1)) * (u[:, k:] * u[:, :-k]).sum(1)
    return B[:, -1], np.sqrt(v)
def power(a):
    k, how, seed = a; y, Z, x, m = D[k]; n = len(y); F = np.column_stack([Z, x]); rng = np.random.default_rng(seed); B = 2500
    if how == "fitted": b = np.linalg.lstsq(F, y, rcond=None)[0]; f, e = Z @ b[:-1], y - F @ b
    else: f = Z @ np.linalg.lstsq(Z, y, rcond=None)[0]; e = y - f
    Y = f + m * x + rng.choice([-1., 1.], (B, n)) * e; p = np.concatenate([score(Y[i:i + 500], Z, x, signs(n, 1999, seed + i))[0] for i in range(0, B, 500)]); b, s = hac(Y, Z, x); return k, how, float((p < .05).mean()), float((np.abs(b / s) > 1.96).mean())
def refit(a):
    k, seed = a; y, Z, x, _ = D[k]; F = np.column_stack([Z, x]); q = F.shape[1]; FF = (F[:, :, None] * F[:, None, :]).reshape(len(y), -1); b, _, _, e, _ = fit(y, Z); f = (b @ Z.T)[0]
    def t(Y): b, tau, nu, _, w = fit(Y, F); return np.abs(b[:, -1]) / np.sqrt(tau ** 2 * np.linalg.inv((w @ FF).reshape(-1, q, q))[:, -1, -1] * (nu + 3) / (nu + 1))
    return k, float((t(f + np.random.default_rng(seed).choice([-1., 1.], (1000, len(y))) * e) >= t(y[None])[0]).mean())
def drop(a): k, i = a; y, Z, x, _ = D[k]; q = np.arange(len(y)) != i; return k, float(score(y[q], Z[q], x[q], signs(int(q.sum()), 19999, 5))[0][0])
if __name__ == "__main__":
    out = {k: dict(n=len(D[k][0]), smallest_effect=D[k][3]) for k in D}
    with Pool(4) as pool:
        for nm, i in (("fat_tail_fit", 2), ("ols", 3)):
            r = pool.map(power, [(k, h, s) for k in D for h in ("slope_zero", "fitted") for s in range(8)], chunksize=1) if i == 2 else r
            for k in D: out[k][f"chance_of_finding_{nm}"] = {h: float(np.mean([v[i] for v in r if v[:2] == (k, h)])) for h in ("slope_zero", "fitted")}
        r = pool.map(refit, [(k, s) for k in ("H8", "H5") for s in range(20)], chunksize=1); d = pool.map(drop, [(k, i) for k in ("H8", "H5") for i in range(len(D[k][0]))], chunksize=8)
    for k in ("H8", "H5"): out[k]["p_refit_20000_random_sign_samples"] = float(np.mean([v for q, v in r if q == k])); p = np.array([v for q, v in d if q == k]); out[k]["drop_one_meeting"] = dict(p_min=p.min(), p_max=p.max(), share_above_005=float((p > .05).mean()))
    for k in D:
        y, Z, x, m = D[k]; ym = y - m * x; b, s = hac(y[None], Z, x); out[k]["ols_range90"] = [float(b[0] - 1.645 * s[0]), float(b[0] + 1.645 * s[0])]; out[k]["fat_tail_p_against_smallest_effect"] = float(score(ym, Z, x, signs(len(y), 199999, 1))[0][0])
        f = Z @ np.linalg.lstsq(Z, ym, rcond=None)[0]; b0, s0 = hac(ym[None], Z, x); rng = np.random.default_rng(1); c = 0
        for _ in range(10): b, s = hac(rng.choice([-1., 1.], (10000, len(y))) * (ym - f), Z, x); c += int((np.abs(b / s) >= abs(b0[0] / s0[0])).sum())
        out[k]["ols_p_against_smallest_effect_calibrated"] = c / 100000
    h3 = out.pop("H3"); (HE / "posthoc_h5_h8_kill_basis.json").write_text(json.dumps(out, indent=1)); (HS / "posthoc_h3_fat_tail.json").write_text(json.dumps(h3, indent=1)); print(json.dumps({**out, "H3": h3}, indent=1))
