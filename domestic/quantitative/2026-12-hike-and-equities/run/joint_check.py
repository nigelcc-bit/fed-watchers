"""Same-day check for a jobs report (NFP + unemployment released together). Refits the current-window joint model from
surprise_map.py (d2y on z_NFP and z_UR, HAC) with its intercept, and compares, for one release date:
  - the sum of the two per-indicator predictions in outputs/surprise_log.csv (each includes its own intercept), and
  - the joint-fit prediction,
with the actual DGS2 change once FRED publishes it. Usage: python joint_check.py [--date 2026-12-04]
Writes outputs/joint_check_<date>.json (overwritten on rerun; the log rows themselves are never edited)."""
import argparse
import json

import numpy as np
import pandas as pd

from common import OUT, fred, ols_hac
from surprise_map import CUR, releases, with_d2y

ap = argparse.ArgumentParser()
ap.add_argument("--date", default="2026-12-04")
a = ap.parse_args()
t = pd.Timestamp(a.date)

dgs2 = fred("DGS2", refresh=True)
d = with_d2y(releases(), dgs2)
h = d.dropna(subset=["actual", "consensus", "surprise_z_rolling36"])
cw = h[(h.release_date_ET >= CUR[0]) & (h.release_date_ET <= CUR[1])]
pair = ["Nonfarm_Payrolls", "Unemployment_Rate"]
w = cw[cw.indicator.isin(pair)].pivot_table(index="release_date_ET", columns="indicator", values="surprise_z_rolling36")
w = w.join(cw.groupby("release_date_ET").d2y.first()).dropna()
f = ols_hac(w.d2y.values, w[pair].values)
p = np.asarray(f.params)
joint = dict(n=len(w), intercept=float(p[0]), b_nfp=float(p[1]), b_ur=float(p[2]))

log = pd.read_csv(OUT / "surprise_log.csv", parse_dates=["release_date_ET"])
day = log[log.release_date_ET == t].drop_duplicates("indicator", keep="first").set_index("indicator")
z_nfp, z_ur = float(day.at["Nonfarm_Payrolls", "z"]), float(day.at["Unemployment_Rate", "z"])
sum_pred = float(day.loc[pair, "predicted_d2y_bp"].sum())
joint_pred = joint["intercept"] + joint["b_nfp"] * z_nfp + joint["b_ur"] * z_ur
joint_pred_ex_const = joint["b_nfp"] * z_nfp + joint["b_ur"] * z_ur
s = dgs2.dropna()
actual = float((s[t] - s.loc[: t - pd.Timedelta(days=1)].iloc[-1]) * 100) if t in s.index else None
out = dict(date=a.date, z_nfp=z_nfp, z_ur=z_ur, sum_of_per_indicator_predictions_bp=round(sum_pred, 2),
           note_sum="each per-indicator prediction includes its own intercept, so the sum counts an intercept twice",
           joint_fit=joint, joint_prediction_bp=round(joint_pred, 2), joint_prediction_ex_intercept_bp=round(joint_pred_ex_const, 2),
           actual_d2y_bp=None if actual is None else round(actual, 2),
           actual_note="" if actual is not None else "DGS2 not yet published; rerun to fill")
(OUT / f"joint_check_{t.date()}.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
