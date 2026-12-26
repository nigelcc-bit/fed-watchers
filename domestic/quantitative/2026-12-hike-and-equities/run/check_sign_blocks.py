"""POST-HOC (25 Dec 2026). Does the random-sign p-value hold when neighbouring events are related? Raised by Cora, the critic bot.
common.t_sign_test gives every event its own random sign. Here 2, 4 or 8 events in a row share one sign. A block can start at any event, so each
p-value is given for the usual start and as the average over every start. Two more checks: is there a link between neighbours in the data, and how
often does each version give a false alarm at a nominal 5% when there is one. H3 of hiking-into-supply is also refitted without 2008-09.
Reads committed panels. Writes outputs/posthoc_sign_blocks.json (about 15 seconds on 4 cores)."""
import json
from multiprocessing import Pool
from pathlib import Path
import numpy as np, pandas as pd
import check_tfit_fixed as F
from tfit_batch import fit, score, signs
O = Path(__file__).resolve().parents[1] / "outputs"; BL = (1, 2, 4, 8); C = {}
for s, t, y, X, c, lag in F.cases():
    y, X, c = np.asarray(y, float), np.asarray(X, float), np.r_[0, np.asarray(c, float)]; A = np.column_stack([np.ones(len(y)), X])
    C[f"{s}: {t}"] = (y, A @ np.linalg.svd(c[None])[2][1:].T, A @ (c / (c @ c)))
H5, H6, H8 = ("hike-and-equities: " + k for k in ("H5 2y surprise slope", "H6 gap", "H8 HY spread")); H3 = "hiking-into-supply: H3-a d2y x share"
REAL = [H5, H6, "hike-and-equities: H6 gap without 2008-09", H8, H3, "hiking-into-supply: H3-a d2y", "first-print-payrolls: P5 payrolls, release day", "first-print-payrolls: P5 unemployment, release day"]


def contrib(Y, Z, x):
    """Each event's contribution to the test of a zero slope on x (the a_i of common.t_sign_test), for many samples at once."""
    Y = np.atleast_2d(Y); n, q = Z.shape; b, tau, nu, e, w = fit(Y, Z); ZZ = (Z[:, :, None] * Z[:, None, :]).reshape(n, q * q)
    g = np.linalg.solve((w @ ZZ).reshape(-1, q, q), ((w * x) @ Z)[..., None])[..., 0]; return w * e / tau[:, None] ** 2 * (x - g @ Z.T)


def pval(a, block, start=0, flips=19999, seed=99):
    k = (np.arange(a.shape[1]) + start) // block; S = np.random.default_rng(seed).choice([-1., 1.], (k.max() + 1, flips))[k]
    return (1 + (np.abs(a @ S) >= np.abs(a.sum(1))[:, None] - 1e-9 * np.abs(a).sum(1)[:, None]).sum(1)) / (flips + 1)


def ac(v): return float((v[1:] * v[:-1]).sum() / (v ** 2).sum())
def blocks(a): return {f"block_{b}": dict(usual_start=float(pval(a, b)[0]), average=float(np.mean([pval(a, b, k)[0] for k in range(b)]))) for b in BL}


def link(a):
    """Correlation between neighbouring contributions, and how often random signs on the same sizes give one as large."""
    R = a[:, None] * signs(len(a), 19999, 3); s = (R[1:] * R[:-1]).sum(0) / (a ** 2).sum(); return dict(correlation=ac(a), p=float((np.abs(s) >= abs(ac(a))).mean()))


def real(t):
    y, Z, x = C[t]; b = fit(y, np.column_stack([Z, x]))[0][0, -1]; a = contrib(y, Z, x)
    return t, dict(n=len(y), p=blocks(a), neighbours_slope_at_zero=link(a[0]), neighbours_slope_as_fitted=link(contrib(y - b * x, Z, x)[0]))


def false_alarm(a):
    """No effect; real dates and sizes of the misses; the sign of each day's contribution follows a chain with latent correlation rho."""
    t, rho, seed = a; y, Z, x = C[t]; n = len(y); rng = np.random.default_rng(seed); f = Z @ np.linalg.lstsq(Z, y, rcond=None)[0]; xr = x - Z @ np.linalg.lstsq(Z, x, rcond=None)[0]
    z = rng.standard_normal((1000, n))
    for i in range(1, n): z[:, i] = rho * z[:, i - 1] + np.sqrt(1 - rho ** 2) * z[:, i]
    A = contrib(f + np.sign(z) * np.where(xr >= 0, 1, -1) * np.abs(y - f), Z, x)
    return t, rho, float(np.mean([ac(v) for v in A])), [float((pval(A, b, 0, 1999, seed + b) < .05).mean()) for b in BL]


def supply(drop):
    """hiking-into-supply H3, the interaction: both 90% ranges, with or without 2008-09."""
    d = pd.read_csv(F.HS / "h3_panel_with_share.csv").dropna(subset=["r_spx", "s", "d2y"]); s = d.s - d.s.mean(); k = ~d.date.str[:4].isin(["2008", "2009"]) if drop else d.s.notna()
    d, s = d[k], s[k]; r = F.one(("", "", d.r_spx, np.column_stack([d.d2y, s, d.d2y * s]), [0, 0, 1], None)); return dict(n=r["n"], ols=r["b_ols"], ols_range90=[r["ols90_lo"], r["ols90_hi"]], fat_tail=r["b_tfit"], fat_tail_range90=[r["new90_lo"], r["new90_hi"]])


if __name__ == "__main__":
    mark = json.loads((F.HS / "posthoc_h3_h4_kill_basis.json").read_text())["H3_interaction"]["smallest_effect"]
    with Pool(4) as p:
        out = dict(p_values=dict(p.map(real, REAL, chunksize=1))); q = p.map(false_alarm, [(t, r, s) for t in (H5, H6, H8) for r in (0., .3, .6) for s in range(5)], chunksize=1); h = p.map(supply, (False, True))
    out["false_alarms_at_5pct"] = [dict(design=t, neighbour_correlation=float(np.mean([v[2] for v in q if v[:2] == (t, r)])), **dict(zip((f"block_{b}" for b in BL), np.mean([v[3] for v in q if v[:2] == (t, r)], 0).round(4).tolist()))) for t in (H5, H6, H8) for r in (0., .3, .6)]
    y, Z, x = C[H5]; out["H5_p_against_smallest_effect_-0.02"] = blocks(contrib(y + .02 * x, Z, x))
    y, Z, x = C[H3]; out["supply_H3"] = dict(smallest_effect=mark, all_days=h[0], without_2008_09=h[1], fat_tail_p_against_smallest_effect=blocks(contrib(y - mark * x, Z, x)))
    (O / "posthoc_sign_blocks.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
