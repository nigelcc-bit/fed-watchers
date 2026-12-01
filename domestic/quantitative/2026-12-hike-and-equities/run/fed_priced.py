"""Meeting-by-meeting priced path from a ZQ snapshot (fed-priced skill method, as in peak-hawk A1).
Usage: python fed_priced.py ../../../../data/raw/futures/zq_snapshot_YYYYMMDD.json
Dec 9 2026: day 9 of 31 split on the Dec contract; Jan 27 2027 late month -> Feb contract; Mar 17 split; Apr 28 -> May contract."""
import json
import sys
from pathlib import Path

import pandas as pd

from common import OUT, fred

snap = json.loads(Path(sys.argv[1]).read_text())
r = {x["contract_month"]: 100 - x["mid"] for x in snap["rows"]}
effr = float(fred("DFF", refresh=True).dropna().iloc[-1])
dec_post = (r["202612"] * 31 - effr * 9) / 22
path = [("2026-12-09", effr, dec_post), ("2027-01-27", dec_post, r["202702"]),
        ("2027-03-17", r["202702"], (r["202703"] * 31 - r["202702"] * 17) / 14), ("2027-04-28", (r["202703"] * 31 - r["202702"] * 17) / 14, r["202705"])]
rows = []
for m, pre, post in path:
    mv = (post - pre) / 0.25
    rows.append(dict(meeting=m, implied_rate=round(post, 4), move_bp=round((post - pre) * 100, 1), cumulative_bp=round((post - effr) * 100, 1),
                     p_hold=round(max(0, 1 - mv), 3) if mv <= 1 else 0.0, p_25=round(min(mv, 1), 3) if mv <= 1 else round(2 - mv, 3),
                     p_50=round(max(0, mv - 1), 3)))
T = pd.DataFrame(rows)
stamp = max(x["ts_utc"] for x in snap["rows"])
tag = Path(sys.argv[1]).stem.split("_")[-1]
T.to_csv(OUT / f"priced_path_{tag}.csv", index=False)
print(f"EFFR {effr:.2f}; quotes to {stamp}; end-2027 implied {r['202712']:.3f}")
print(T.to_string(index=False))
