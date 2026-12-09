"""Append filled copies of earlier surprise_log.csv rows once FRED publishes DGS2 for their release date.
Old rows are never edited; each new row repeats the original prediction and adds actual_d2y_bp, with a note
"supersedes <logged date> row". Usage: python supersede_release.py --date 2026-12-04"""
import argparse
import datetime as dt

import pandas as pd

from common import OUT, fred

ap = argparse.ArgumentParser()
ap.add_argument("--date", required=True)
a = ap.parse_args()
t = pd.Timestamp(a.date)
s = fred("DGS2", refresh=True).dropna()
if t not in s.index:
    raise SystemExit(f"DGS2 for {a.date} not yet on FRED; nothing appended")
prev = s.loc[: t - pd.Timedelta(days=1)]
actual = round(float((s[t] - prev.iloc[-1]) * 100), 2)

path = OUT / "surprise_log.csv"
log = pd.read_csv(path)
old = log[(log.release_date_ET == a.date) & log.actual_d2y_bp.isna() & ~log.note.fillna("").str.contains("supersedes")]
done = log[(log.release_date_ET == a.date) & log.note.fillna("").str.contains("supersedes")]
old = old[~old.indicator.isin(done.indicator)]
if old.empty:
    raise SystemExit("no unfilled rows to supersede")
now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
new = old.copy()
new["logged_utc"] = now
new["actual_d2y_bp"] = actual
new["note"] = [f"supersedes {r[:10]} row; DGS2 {prev.index[-1].date()} {prev.iloc[-1]:.2f} -> {t.date()} {s[t]:.2f} (FRED)" for r in old.logged_utc]
new.to_csv(path, mode="a", header=False, index=False)
print(new.to_string(index=False))
