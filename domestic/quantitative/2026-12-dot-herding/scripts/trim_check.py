"""POST-HOC independent check of scripts/trim_sensitivity.py (written separately; does not import it).
Same single rule: in every December SEP 2012-2026 drop the one year-ahead dot farthest from the meeting median.
Dots come from the study's own sources: data/sep_individual.csv for 2012-2020, data/agg_dots.csv for 2021-2026.
Macro SDs come from outputs/events.csv (the study's T1 values). Also reports ties for the farthest dot and the
T1h-style 90% prediction interval for the trimmed regression. Writes outputs/post_hoc_trim_check.json."""
import json
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
ST = Path(__file__).resolve().parents[1]
ind = pd.read_csv(ST / "data/sep_individual.csv", dtype={"meeting": str, "year": str})
agg = pd.read_csv(ST / "data/agg_dots.csv", dtype={"meeting": str, "year": str})
ev = pd.read_csv(ST / "outputs/events.csv", dtype={"meeting": str}); ev = ev[ev.december == True].set_index("meeting")
rows, ties = [], {}
for m in ev.index:
    ya = str(int(m[:4]) + 1)
    if int(m[:4]) <= 2020: v = ind[(ind.meeting == m) & (ind.year == ya)].ff.dropna().to_numpy()
    else:
        a = agg[(agg.meeting == m) & (agg.year == ya)]; v = np.repeat(a.rate.to_numpy(), a["count"].to_numpy())
    dist = np.abs(v - np.median(v)); far = np.flatnonzero(np.isclose(dist, dist.max()))
    alts = sorted({round(float(np.std(np.delete(v, i), ddof=1)), 6) for i in far})
    if len(alts) > 1: ties[m] = alts
    keep = np.delete(v, far[0])
    rows.append(dict(meeting=m, n=len(v), sd=float(np.std(v, ddof=1)), sd_trim=float(np.std(keep, ddof=1)), sd_core=float(ev.loc[m, "sd_core"]), sd_u=float(ev.loc[m, "sd_u"])))
df = pd.DataFrame(rows).set_index("meeting"); df["ratio_trim"] = df.sd_trim / df.sd_core
h, d = df.drop("20261209"), df.loc["20261209"]
rank = lambda s, x: int(1 + (s < x - 1e-12).sum())
X = np.column_stack([h.sd_core, h.sd_u, np.ones(len(h))]); x0 = np.array([d.sd_core, d.sd_u, 1.0]); res = {}
for col in ["sd", "sd_trim"]:
    b, *_ = np.linalg.lstsq(X, h[col].to_numpy(), rcond=None); e = h[col].to_numpy() - X @ b; s2 = e @ e / (len(h) - 3)
    se = float(np.sqrt(s2 * (1 + x0 @ np.linalg.inv(X.T @ X) @ x0))); pred = float(x0 @ b); tq = stats.t.ppf(.95, len(h) - 3)
    res[col] = dict(pred=pred, actual=float(d[col]), pi90=[pred - tq * se, pred + tq * se], t=float((d[col] - pred) / se), p_two_sided=float(2 * stats.t.sf(abs((d[col] - pred) / se), len(h) - 3)))
out = dict(rule="drop the single year-ahead dot farthest from the median, every December 2012-2026 (only rule run)",
           trimmed_sd_rank_of_15=rank(h.sd_trim, d.sd_trim), trimmed_ratio_rank_of_15=rank(h.ratio_trim, d.ratio_trim),
           trimmed_ratio_rank_p=(int((h.ratio_trim <= d.ratio_trim + 1e-12).sum()) + 1) / 15,
           regression=res, dec2026=dict(sd=float(d.sd), sd_trim=float(d.sd_trim), ratio_trim=float(d.ratio_trim)),
           ties_changing_sd=ties, table=df.round(4).reset_index().to_dict("records"))
json.dump(out, open(ST / "outputs/post_hoc_trim_check.json", "w"), indent=1)
print({k: v for k, v in out.items() if k != "table"})
