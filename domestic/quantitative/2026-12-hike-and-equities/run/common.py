"""Shared helpers for the hike-and-equities study (pre-registration: PREREGISTRATION.md, commit 7470295).
Raw pulls cached under <repo>/data/raw/{fred,yahoo}; processed Parquet to <repo>/data/processed/ (prefix hikeeq_)."""
from __future__ import annotations

import csv
import datetime as dt
import json
import subprocess
import time
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import optimize, stats

STUDY = Path(__file__).resolve().parents[1]
REPO = STUDY.parents[2]
RAW = REPO / "data" / "raw"
PACK = RAW / "factset_consensus_ice_crwv"
PROC = REPO / "data" / "processed"
OUT = STUDY / "outputs"
SDATA = STUDY / "data"
for p in (RAW / "fred", RAW / "yahoo", PROC, OUT, SDATA):
    p.mkdir(parents=True, exist_ok=True)
SEED = 7


def _get(url, ua=False, tries=4):
    for i in range(tries):
        cmd = ["curl", "-sfL", "--http1.1", "-m", "90"] + (["-A", "Mozilla/5.0 (research script)"] if ua else []) + [url]
        r = subprocess.run(cmd, capture_output=True)
        if r.returncode == 0 and r.stdout:
            return r.stdout
        time.sleep(2 ** (i + 1))
    raise RuntimeError(f"fetch failed: {url}")


def fred(sid, refresh=False):
    f = RAW / "fred" / f"{sid}.csv"
    if refresh or not f.exists():
        raw = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}").decode()
        if f.exists():  # keep the cache a superset: some FRED series (e.g. ICE OAS) only serve a rolling window
            lines = raw.splitlines()
            rows = {ln.split(",", 1)[0]: ln for ln in f.read_text().splitlines()[1:] if ln}
            rows.update({ln.split(",", 1)[0]: ln for ln in lines[1:] if ln})
            raw = "\n".join([lines[0]] + [rows[k] for k in sorted(rows)]) + "\n"
        f.write_text(raw)
    d = pd.read_csv(f)
    d.columns = ["date", sid]
    d["date"] = pd.to_datetime(d["date"])
    return pd.to_numeric(d.set_index("date")[sid], errors="coerce")


def yahoo(sym, start="1990-01-01", refresh=False, subdir="yahoo"):
    (RAW / subdir).mkdir(parents=True, exist_ok=True)
    f = RAW / subdir / f"{sym.replace('^', 'IDX_')}.json"
    if refresh or not f.exists():
        p1, p2 = int(pd.Timestamp(start).timestamp()), int(time.time())
        f.write_bytes(_get(f"https://query2.finance.yahoo.com/v8/finance/chart/{sym.replace('^', '%5E')}?period1={p1}&period2={p2}&interval=1d", ua=True))
    j = json.loads(f.read_text())["chart"]["result"][0]
    idx = pd.to_datetime(j["timestamp"], unit="s").normalize()
    s = pd.Series(j["indicators"]["quote"][0]["close"], index=idx, name=sym).dropna()
    return s[~s.index.duplicated(keep="last")]


def fomc_events():
    e = pd.read_csv(SDATA / "fomc_meetings_1994_2026.csv", parse_dates=["decision_date"])
    e["scheduled"] = e["scheduled"].astype(str) == "True"
    return e


def prev_val(s: pd.Series, d):
    s = s.dropna()
    x = s.loc[: d - pd.Timedelta(days=1)]
    return x.iloc[-1] if len(x) else np.nan


def on_day(s: pd.Series, d):
    return s.get(d, np.nan)


# ------------------------------------------------------------------ ledger
class Ledger:
    def __init__(self):
        self.rows = []

    def add(self, test_id, hypothesis, statistic, n, p_or_posterior, family=""):
        self.rows.append(dict(test_id=test_id, hypothesis=hypothesis, statistic=statistic, n=n, p_or_posterior=p_or_posterior,
                              bh_p="", family=family, timestamp=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")))

    def bh(self, family, q=0.10):
        rs = [r for r in self.rows if r["family"] == family and isinstance(r["p_or_posterior"], float)]
        if not rs:
            return {}
        adj = bh_adjust(np.array([r["p_or_posterior"] for r in rs]))
        for r, a in zip(rs, adj):
            r["bh_p"] = float(a)
        return {r["test_id"]: r["bh_p"] for r in rs}

    def write(self, path):
        with open(path, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(self.rows[0].keys()))
            w.writeheader()
            w.writerows(self.rows)


def bh_adjust(p):
    n = len(p)
    o = np.argsort(p)
    r = p[o] * n / np.arange(1, n + 1)
    a = np.minimum.accumulate(r[::-1])[::-1]
    out = np.empty(n)
    out[o] = np.minimum(a, 1)
    return out


# ------------------------------------------------------------------ regressions
def nw_lag(n):
    return max(1, int(np.floor(4 * (n / 100) ** (2 / 9))))


def ols_hac(y, X):
    Xc = sm.add_constant(X, has_constant="add")
    return sm.OLS(y, Xc).fit(cov_type="HAC", cov_kwds={"maxlags": nw_lag(len(y))})


def t_fit(y, X, iters=1000):
    """Linear regression with Student-t errors by EM (tail-audit). Returns coef, cov, nu, weights, residuals, LR vs Gaussian."""
    y = np.asarray(y, float)
    Xm = np.column_stack([np.ones(len(y)), np.asarray(X, float)])
    b = np.linalg.lstsq(Xm, y, rcond=None)[0]
    e = y - Xm @ b
    s2 = e.var()
    nu = 5.0

    def ll(nu_, e_, s2_):
        sc2 = s2_ * (nu_ - 2) / nu_
        return float(np.sum(stats.t.logpdf(e_ / np.sqrt(sc2), nu_) - 0.5 * np.log(sc2)))

    for _ in range(iters):
        w = (nu + 1) / (nu - 2 + e ** 2 / s2)
        Wx = Xm * w[:, None]
        bn = np.linalg.solve(Xm.T @ Wx, Wx.T @ y)
        e = y - Xm @ bn
        s2n = np.mean(w * e ** 2)
        nun = optimize.minimize_scalar(lambda v: -ll(v, e, s2n), bounds=(2.05, 300), method="bounded").x
        done = np.max(np.abs(bn - b)) < 1e-10 and abs(nun - nu) < 1e-7
        b, s2, nu = bn, s2n, nun
        if done:
            break
    w = (nu + 1) / (nu - 2 + e ** 2 / s2)
    cov = s2 * np.linalg.inv(Xm.T @ (Xm * w[:, None]))
    b_ols = np.linalg.lstsq(Xm, y, rcond=None)[0]
    e_ols = y - Xm @ b_ols
    ll_g = float(np.sum(stats.norm.logpdf(e_ols, scale=e_ols.std())))
    return dict(b=b, cov=cov, se=np.sqrt(np.diag(cov)), nu=float(nu), w=w, e=e, lr=2 * (ll(nu, e, s2) - ll_g), n=len(y))


def hill(resid, frac):
    a = np.sort(np.abs(resid))[::-1]
    k = int(np.floor(frac * len(a)))
    if k < 2:
        return None, k
    return float(1 / np.mean(np.log(a[:k] / a[k]))), k


def tail_label(b_ols, p_ols, b_t, p_t):
    if np.sign(b_ols) != np.sign(b_t):
        return "KILLED"
    # tail-audit skill: WEAK = same sign but significance changes, or coefficient moves > 25%
    if (p_ols < 0.05) != (p_t < 0.05):
        return "WEAK"
    if b_ols != 0 and abs(b_t - b_ols) / abs(b_ols) > 0.25:
        return "WEAK"
    return "HOLDS"


def tail_audit(y, X, names, dates, df_resid=None):
    """OLS-HAC vs t-fit for each coefficient; returns dict per name plus diagnostics."""
    f = ols_hac(y, X)
    t = t_fit(y, X)
    dfr = df_resid or max(len(y) - len(names) - 1, 1)
    out = {}
    for i, nm in enumerate(["const"] + names):
        bo, po = float(np.asarray(f.params)[i]), float(np.asarray(f.pvalues)[i])
        bt, st_ = float(t["b"][i]), float(t["se"][i])
        pt = float(2 * (1 - stats.t.cdf(abs(bt / st_), dfr)))
        out[nm] = dict(b_ols=bo, se_ols=float(np.asarray(f.bse)[i]), p_ols=po, b_t=bt, se_t=st_, p_t=pt,
                       label=tail_label(bo, po, bt, pt) if nm != "const" else "")
    h5, k5 = hill(t["e"], 0.05)
    h10, k10 = hill(t["e"], 0.10)
    low = pd.Series(t["w"], index=dates).nsmallest(min(10, len(dates)))
    diag = dict(n=int(len(y)), nu=t["nu"], lr_t_vs_gauss=float(t["lr"]), lr_crit_5pct=2.71, hill_5pct=h5, k5=k5, hill_10pct=h10, k10=k10,
                lowest_weight_dates=[str(d.date()) for d in low.index], r2=float(f.rsquared), nw_lag=nw_lag(len(y)))
    return out, diag, f, t
