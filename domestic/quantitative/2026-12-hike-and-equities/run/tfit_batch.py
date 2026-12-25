"""Batch Student-t regression (same model as fed-watchers common.t_fit) and six ways to get a p-value for ONE coefficient.
Everything is written for many samples at once: Y is (B, n), Z is (n, q) nuisance columns incl. the constant, x is the (n,) tested column."""
import numpy as np
from scipy import stats
from scipy.special import digamma, polygamma
LO, HI = 2.05, 300.0


def fit(Y, X, iters=2000, tol=1e-6, lo=LO, hi=HI):
    """ML fit by PX-EM with nu from the actual likelihood. Returns b (B,k), tau (t scale), nu, e, w=(nu+1)/(nu+z^2)."""
    Y = np.atleast_2d(np.asarray(Y, float)); X = np.asarray(X, float); B, n = Y.shape; k = X.shape[1]
    scale = np.sqrt((X ** 2).mean(0)); Xs = X / scale
    b = np.linalg.lstsq(Xs, Y.T, rcond=None)[0].T; e = Y - b @ Xs.T; t2 = e.var(1) * .6; nu = np.full(B, 5.0)
    act = np.arange(B); XX = Xs[:, :, None] * Xs[:, None, :]; XX = XX.reshape(n, k * k)
    for it in range(iters):
        ya, ea, ta, na = Y[act], e[act], t2[act], nu[act]
        w = (na[:, None] + 1) / (na[:, None] + ea ** 2 / ta[:, None])
        A = (w @ XX).reshape(-1, k, k); r = (w * ya) @ Xs; bn = np.linalg.solve(A, r[..., None])[..., 0]
        en = ya - bn @ Xs.T; tn = (w * en ** 2).sum(1) / w.sum(1); z2 = en ** 2 / tn[:, None]
        q = na[:, None] + z2                                              # one safeguarded Newton step for log(nu) on the actual likelihood
        g = n * (digamma((na + 1) / 2) - digamma(na / 2) - 1 / na) - (np.log(q).sum(1) - n * np.log(na)) + (na + 1) / na * (z2 / q).sum(1)
        dg = n * (polygamma(1, (na + 1) / 2) / 2 - polygamma(1, na / 2) / 2 + 1 / na ** 2) - (1 / q).sum(1) + n / na - (z2 / q).sum(1) / na ** 2 - (na + 1) / na * (z2 / q ** 2).sum(1)
        step = np.where(dg < 0, -g / np.where(dg < 0, dg, -1) / na, np.sign(g) * .5); nn = np.clip(na * np.exp(np.clip(step, -.5, .5)), lo, hi)
        d = np.maximum(np.maximum(np.abs(bn - b[act]).max(1) / np.sqrt(tn), np.abs(tn / ta - 1)), np.minimum(np.abs(nn / na - 1), np.abs(1 / nn - 1 / na)))
        b[act], e[act], t2[act], nu[act] = bn, en, tn, nn
        if it > 10: act = act[(d > tol)]
        if not len(act): break
    w = (nu[:, None] + 1) / (nu[:, None] + e ** 2 / t2[:, None])
    return b / scale, np.sqrt(t2), nu, e, w


def signs(n, R=999, seed=99): return np.random.default_rng(seed).choice([-1.0, 1.0], (n, R))


def tests(Y, Z, x, S=None, lo=LO):
    """dict of two-sided p-values C0..C5 for the coefficient on x, plus estimate, se of each, nu."""
    Y = np.atleast_2d(Y); n = Y.shape[1]; X = np.column_stack([Z, x]); k = X.shape[1]; XX = (X[:, :, None] * X[:, None, :]).reshape(n, k * k)
    b, tau, nu, e, w = fit(Y, X, lo=lo); est = b[:, -1]; t2 = tau ** 2; out = dict(est=est, nu=nu, b=b, se={}, p={})
    Wi = np.linalg.inv((w @ XX).reshape(-1, k, k)); f = (nu + 3) / (nu + 1)
    V0 = t2 * Wi[:, -1, -1]                                             # = common.t_fit
    out["se"]["C0"] = np.sqrt(V0); out["se"]["C1"] = np.sqrt(V0 * f)
    D = nu[:, None] * t2[:, None] + e ** 2; psi = (nu[:, None] + 1) * e / D; dpsi = (nu[:, None] + 1) * (nu[:, None] * t2[:, None] - e ** 2) / D ** 2
    H = np.linalg.pinv((dpsi @ XX).reshape(-1, k, k)); out["se"]["C2"] = np.sqrt(np.maximum(H[:, -1, -1], 1e-300))
    M = ((psi ** 2) @ XX).reshape(-1, k, k); out["se"]["C3"] = np.sqrt((H @ M @ H)[:, -1, -1])
    lev = w * np.einsum("ni,bij,nj->bn", X, Wi, X, optimize=True); a = psi / (1 - np.clip(lev, 0, .99)); M = ((a ** 2) @ XX).reshape(-1, k, k)
    out["se"]["C4"] = np.sqrt((H @ M @ H)[:, -1, -1])
    for c, s in out["se"].items(): out["p"][c] = 2 * stats.t.sf(np.abs(est / s), n - k)
    out["p"]["C5"], out["one"] = score(Y, Z, x, S, lo); return out


def score(Y, Z, x, S=None, lo=LO):
    """C5: fit with the tested coefficient held at 0; a_i = psi_i * (x_i made orthogonal to Z); p = share of random sign patterns with |sum s_i a_i| at least |sum a_i|."""
    Y = np.atleast_2d(Y); n = Y.shape[1]; S = signs(n) if S is None else S; q = Z.shape[1]
    b, tau, nu, e, w = fit(Y, Z, lo=lo); ZZ = (Z[:, :, None] * Z[:, None, :]).reshape(n, q * q)
    g = np.linalg.solve((w @ ZZ).reshape(-1, q, q), ((w * x) @ Z)[..., None])[..., 0]; a = w * e / tau[:, None] ** 2 * (x - g @ Z.T)
    T = a.sum(1); R = a @ S; eps = 1e-9 * np.abs(a).sum(1)[:, None]
    p2 = (1 + (np.abs(R) >= np.abs(T)[:, None] - eps).sum(1)) / (S.shape[1] + 1)
    return p2, dict(lower=(1 + (R <= T[:, None] + eps).sum(1)) / (S.shape[1] + 1), upper=(1 + (R >= T[:, None] - eps).sum(1)) / (S.shape[1] + 1))
