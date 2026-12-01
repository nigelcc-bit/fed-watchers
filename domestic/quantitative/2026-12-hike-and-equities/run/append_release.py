"""Append an actual release to outputs/surprise_log.csv (PREREGISTRATION.md section 4).
Usage: python append_release.py --indicator Nonfarm_Payrolls --actual 120000 [--date 2026-12-04]
Surprise z = (actual - consensus) / SD of the trailing 36 surprises (same scaling as the pack's surprise_z_rolling36).
The actual 2y move is taken from FRED DGS2 once it is published (rerun later if it is not yet out); the predicted move uses the
current-window fit in outputs/surprise_fits.json. Earlier rows are never edited."""
import argparse
import csv
import datetime as dt
import json

import pandas as pd

from common import OUT, PACK, fred

ap = argparse.ArgumentParser()
ap.add_argument("--indicator", required=True)
ap.add_argument("--actual", type=float, required=True, help="same units as the pack's 'actual' column")
ap.add_argument("--date", help="release date ET (default: the pack's pending row for this indicator)")
a = ap.parse_args()

d = pd.read_csv(PACK / "2_consensus_vs_actual" / "ALL_consensus_vs_actual_long.csv", parse_dates=["release_date_ET"])
g = d[d.indicator == a.indicator].sort_values("release_date_ET")
row = g[g.actual.isna() & g.consensus.notna()]
if a.date:
    row = g[g.release_date_ET == pd.Timestamp(a.date)]
row = row.iloc[0]
t = row.release_date_ET
hist = g[(g.release_date_ET < t) & g.surprise.notna()].surprise.tail(36)
surprise = a.actual - row.consensus
z = surprise / hist.std()
fits = json.loads((OUT / "surprise_fits.json").read_text())["fits"][a.indicator]["current"]
pred = fits["a"] + fits["b"] * z
s = fred("DGS2", refresh=True).dropna()
d2y = (s[t] - s.loc[: t - pd.Timedelta(days=1)].iloc[-1]) * 100 if t in s.index else None
out = dict(logged_utc=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), indicator=a.indicator, release_date_ET=str(t.date()),
           actual=a.actual, consensus=row.consensus, surprise=surprise, z=round(z, 3), predicted_d2y_bp=round(pred, 2),
           actual_d2y_bp=None if d2y is None else round(d2y, 2), note="" if d2y is not None else "DGS2 not yet published; rerun to fill")
p = OUT / "surprise_log.csv"
new = not p.exists()
with open(p, "a", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(out))
    if new:
        w.writeheader()
    w.writerow(out)
print(out)
print("Next: take a fresh ZQ snapshot and run fed_priced.py on it to update the 9 Dec priced path.")
