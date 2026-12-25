"""POST-HOC (25 Dec 2026). Could T1b, the test H1 was killed on, have seen a real squeeze? Reads outputs/t4_spf.csv (column ratio_fomc) only.
Each past December in turn is squeezed by 30%, 50% or 70% and ranked against the other 13; T1b's bar is rank 2 of 15 or lower.
Dec 2020 (ratio 0) cannot be squeezed, so 13 Decembers are used. The smallest effect that matters (30% tighter) was chosen after the result was known."""
import json
from pathlib import Path
import numpy as np, pandas as pd
O = Path(__file__).resolve().parents[1] / "outputs"; e = pd.read_csv(O / "t4_spf.csv"); H = e[e.YEAR < 2026].ratio_fomc.values; now = float(e[e.YEAR == 2026].ratio_fomc.iloc[0])
seen = {f"{int(c * 100)}% tighter": [int(sum((np.delete(H, i) <= H[i] * (1 - c)).sum() + 1 <= 2 for i in range(len(H)) if H[i] > 0)), int((H > 0).sum())] for c in (.3, .5, .7)}
out = dict(ratio_2026=now, past_decembers=len(H), at_or_below_2026=int((H <= now).sum()), seen=seen, chance_of_finding={k: a / b for k, (a, b) in seen.items()})
(O / "posthoc_h1_power.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
