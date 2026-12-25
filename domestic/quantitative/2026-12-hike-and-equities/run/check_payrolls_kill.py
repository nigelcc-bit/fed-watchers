"""POST-HOC (25 Dec 2026). "Payrolls move the 2-year more now than in the prior three years": do both fits rule out a rise that matters?
The mark is +3bp per typical surprise, chosen after the results were known. An earlier desk note gave the fat-tail range as about -12 to +4bp.
That used the standard error of the old t_fit formula, in two short windows. Here the range comes from random signs instead.
Reads first-print-payrolls/outputs/p5_events.csv, which reproduces the published slopes. Writes outputs/posthoc_payrolls_kill.json (about 1 minute)."""
import json
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
from scipy.optimize import minimize_scalar
from tfit_batch import fit, score, signs
from check_sign_blocks import contrib, pval
HE = Path(__file__).resolve().parents[1] / "outputs"; MARK = 3.0
E = pd.read_csv(HE.parents[1] / "2026-12-first-print-payrolls/outputs/p5_events.csv"); E = E[(E.release_date_ET >= "2020-12-01") & (E.release_date_ET <= "2026-11-30")]


def ols(Y, z, cur):
    """Change in the HAC slope between the windows, and its standard error; the study's own method, for many samples at once."""
    D = V = 0
    for w, s in ((cur == 1, 1), (cur == 0, -1)):
        X = np.column_stack([np.ones(w.sum()), z[w]]); G = np.linalg.inv(X.T @ X); B = Y[:, w] @ X @ G; u = (Y[:, w] - B @ X.T) * (X @ G)[:, 1]; L = max(1, int(np.floor(4 * (w.sum() / 100) ** (2 / 9)))); v = (u ** 2).sum(1)
        for k in range(1, L + 1): v = v + 2 * (1 - k / (L + 1)) * (u[:, k:] * u[:, :-k]).sum(1)
        D, V = D + s * B[:, 1], V + v
    return D, np.sqrt(V)


def two_fit_p(d, y, z, cur, S):
    """Random-sign p for a change of d when each window has its own noise size and tail weight."""
    def one(w, slope):
        o = np.ones((w.sum(), 1)); r = y[w] - slope * z[w]; b, t, nu, e, wt = fit(r, o); t, nu, e, wt = t[0], nu[0], e[0], wt[0]; zt = z[w] - (wt @ z[w]) / wt.sum()
        return float(stats.t.logpdf(e / t, nu).sum() - len(r) * np.log(t)), wt * e / t ** 2 * zt, (wt * zt ** 2).sum() / t ** 2
    L = lambda b: one(cur == 1, b + d)[0] + one(cur == 0, b)[0]; g = np.linspace(0, 45, 46); b0 = g[int(np.argmax([L(b) for b in g]))]
    b = minimize_scalar(lambda q: -L(q), bounds=(b0 - 1.5, b0 + 1.5), method="bounded", options=dict(xatol=1e-3)).x
    (_, ac, ic), (_, ap, ip) = one(cur == 1, b + d), one(cur == 0, b); a = np.zeros(len(y)); a[cur == 1] = ac * ip / (ic + ip); a[cur == 0] = -ap * ic / (ic + ip)
    return float((1 + (np.abs(a @ S) >= abs(a.sum()) - 1e-9 * np.abs(a).sum()).sum()) / (S.shape[1] + 1))


def upper(p, lo, hi, step):
    g = np.arange(lo, hi, step); return float([v for v in g if p(v) > .10][-1])


def run(e):
    y, z, cur = e.d0.values, e.z_nfp.values, (e.release_date_ET >= "2023-12-01").values.astype(float); n = len(y); Z, x = np.column_stack([np.ones(n), cur, z]), z * cur; S = signs(n, 9999, 5)
    d, s = ols(y[None], z, cur); d, s = float(d[0]), float(s[0]); one = lambda v: float(score(y - v * x, Z, x, S)[0][0]); two = lambda v: two_fit_p(v, y, z, cur, S); ym = y - MARK * x; f = Z @ np.linalg.lstsq(Z, ym, rcond=None)[0]; T = abs(np.divide(*ols(ym[None], z, cur))[0]); cal = {}
    for b in (1, 2, 4): R = np.random.default_rng(1).choice([-1., 1.], (40000, n))[:, np.arange(n) // b]; cal[f"block_{b}"] = float((np.abs(np.divide(*ols(f + R * (ym - f), z, cur))) >= T).mean())
    a = contrib(ym, Z, x)
    return dict(n=[int(cur.sum()), int(n - cur.sum())], slope_now=float(ols(y[None], z, cur)[0][0] + np.polyfit(z[cur == 0], y[cur == 0], 1)[0]), slope_before=float(np.polyfit(z[cur == 0], y[cur == 0], 1)[0]), ols=dict(change=d, range90=[d - 1.645 * s, d + 1.645 * s], p_against_mark_calibrated=cal),
                fat_tail_one_fit=dict(change=float(fit(y, np.column_stack([Z, x]))[0][0, -1]), range90_top=upper(one, -10, 8, .1), p_against_mark={f"block_{b}": float(np.mean([pval(a, b, k)[0] for k in range(b)])) for b in (1, 2, 4)}),
                fat_tail_fit_per_window=dict(range90_top=upper(two, -4, 8, .25), p_against_mark=two(MARK)))


def false_alarms(M=6000):
    """Share of samples with no change where each 90% range misses zero (should be 10%). Noise: the real misses with random signs."""
    y, z, cur = E.d0.values, E.z_nfp.values, (E.release_date_ET >= "2023-12-01").values.astype(float); n = len(y); Z, x = np.column_stack([np.ones(n), cur, z]), z * cur; F = np.column_stack([Z, x]); b = np.linalg.lstsq(F, y, rcond=None)[0]
    Y = Z @ b[:3] + np.random.default_rng(1).choice([-1., 1.], (M, n)) * (y - F @ b); S = signs(n, 999, 4); return dict(ols=float((np.abs(np.divide(*ols(Y, z, cur))) > 1.645).mean()), random_sign=float(np.mean([(score(Y[i:i + 500], Z, x, S)[0] <= .10).mean() for i in range(0, M, 500)])))


if __name__ == "__main__":
    big = [g.z_nfp.abs().idxmax() for _, g in E.groupby(E.release_date_ET >= "2023-12-01")]
    out = dict(mark_bp=MARK, all_releases=run(E), without_the_largest_surprise_in_each_window=run(E.drop(index=big)), false_alarms_at_10pct=false_alarms())
    (HE / "posthoc_payrolls_kill.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
