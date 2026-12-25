"""POST-HOC (25 Dec 2026). What 5 of 13 can and cannot rule out for H3. Reads outputs/C_h3_events.csv and outputs/C_h3_cards.csv only.
The smallest effect that matters (a true rate of 60%, a bit more than half) was chosen after the result was known."""
import json
from pathlib import Path
import pandas as pd
from scipy import stats
O = Path(__file__).resolve().parents[1] / "outputs"
e = pd.read_csv(O / "C_h3_events.csv").dropna(subset=["o12"]); c = pd.read_csv(O / "C_h3_cards.csv").iloc[0]; k, n, base = int(e.o12.sum()), len(e), float(c.base)
post = stats.beta(1 + k, 1 + n - k); need = next(j for j in range(n + 1) if stats.beta(1 + j, 1 + n - j).cdf(base) <= .05)
out = dict(hits=k, events=n, base_rate=base, base_hits=round(base * c.base_days), base_days=int(c.base_days), range90=[float(post.ppf(.05)), float(post.ppf(.95))], prob_rate_above_half=float(post.sf(.5)),
           hits_needed_to_beat_base=need, chance_of_finding={str(p): float(stats.binom.sf(need - 1, n, p)) for p in (.60, .65, .75)})
(O / "posthoc_h3_power.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
