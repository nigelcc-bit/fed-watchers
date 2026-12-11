"""H6 robustness (logged deviation, added 11 Dec 2026): rerun the real-vs-breakeven regression excluding FOMC days in 2008-2009.
Uses the frozen event panel outputs/fomc_event_panel.csv (same sample as the 1 Dec run), so only the exclusion changes.
Writes outputs/h6_ex_crisis.json and appends one row to outputs/ledger.csv (robustness family, not in the pre-registered BH family)."""
import csv
import datetime as dt
import json

import numpy as np
import pandas as pd
from scipy import stats

from common import OUT, tail_audit, tail_label

P = pd.read_csv(OUT / "fomc_event_panel.csv", parse_dates=["date"]).set_index("date")


def fit(D):
    names = ["dreal", "dbe"]
    ta, diag, f, t = tail_audit(D.r_spx.values, D[names].values, names, D.index)
    R = np.array([0, 1, -1])
    diff = float(R @ np.asarray(f.params))
    se = float(np.sqrt(R @ np.asarray(f.cov_params()) @ R))
    p = float(2 * (1 - stats.norm.cdf(abs(diff / se))))
    diff_t = float(R @ t["b"])
    se_t = float(np.sqrt(R @ t["cov"] @ R))
    p_t = float(2 * (1 - stats.t.cdf(abs(diff_t / se_t), len(D) - 3)))
    return dict(n=len(D), b_real=ta["dreal"]["b_ols"], p_real=ta["dreal"]["p_ols"], b_be=ta["dbe"]["b_ols"], p_be=ta["dbe"]["p_ols"],
                b_real_t=ta["dreal"]["b_t"], b_be_t=ta["dbe"]["b_t"], diff=diff, se=se, p=p, diff_t=diff_t, p_t=p_t,
                tail_label=tail_label(diff, p, diff_t, p_t), nu=diag["nu"], lowest_weight_dates=diag["lowest_weight_dates"][:5])


base = P.loc["2003-01-02":].dropna(subset=["r_spx", "dreal", "dbe"])
ex = base[(base.index < "2008-01-01") | (base.index > "2009-12-31")]
out = dict(full=fit(base), ex_2008_09=fit(ex), excluded_dates=[str(d.date()) for d in base.index.difference(ex.index)])
(OUT / "h6_ex_crisis.json").write_text(json.dumps(out, indent=1))
e = out["ex_2008_09"]
with open(OUT / "ledger.csv", "a", newline="") as fh:
    csv.writer(fh).writerow(["H6_diff_ex_2008_09", "H6", f"bR - bB ex 2008-09: OLS {e['diff']:.4f} (p {e['p']:.4f}) vs t {e['diff_t']:.4f}; tail {e['tail_label']}",
                             e["n"], e["p"], "", "H6-robustness", dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")])
print(json.dumps(out, indent=1))
