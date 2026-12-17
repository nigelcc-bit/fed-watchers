"""Score read (c) of the 9 Dec FOMC reads (pre-registered rule, PREREGISTRATION.md section 5):
dT10YIE < 0 on the day, AND HY OAS widens by >= 15bp within 5 sessions, AND 2s10s flattens on the day.
HY leg: max(HY over sessions t..t+5) minus HY on the 8 Dec close, in bp. Uses the sessions FRED has published;
if fewer than 5 sessions after 9 Dec exist, says so. A widening already >= 15bp cannot be undone by later sessions."""
import json, sys, datetime as dt
from common import fred, OUT
import pandas as pd
T = pd.Timestamp("2026-12-09"); BASE = pd.Timestamp("2026-12-08")
hy = fred("BAMLH0A0HYM2", refresh=True).dropna()
be = fred("T10YIE", refresh=True).dropna(); y2 = fred("DGS2", refresh=True).dropna(); y10 = fred("DGS10", refresh=True).dropna()
win = hy[(hy.index >= T)].iloc[:6]                      # sessions t .. t+5
sessions_after = len(win) - 1
base = float(hy.loc[BASE])
path = {str(d.date()): dict(hy_oas_pct=float(v), change_vs_8dec_bp=round((float(v) - base) * 100, 1)) for d, v in win.items()}
max_w = round((float(win.max()) - base) * 100, 1)
first_hit = next((d for d, v in path.items() if v["change_vs_8dec_bp"] >= 15), None)
dbe = round((be.loc[T] - be.loc[BASE]) * 100, 1)
curve = round(((y10.loc[T] - y2.loc[T]) - (y10.loc[BASE] - y2.loc[BASE])) * 100, 1)
legs = dict(breakeven_down=bool(dbe < 0), hy_widens_15bp_5_sessions=bool(max_w >= 15), curve_flattens=bool(curve < 0))
out = dict(rule="dT10YIE < 0 AND HY OAS max widening >= 15bp within 5 sessions of 9 Dec (vs 8 Dec close) AND 2s10s flattens on 9 Dec",
           fetched_utc=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), source="FRED fredgraph.csv: BAMLH0A0HYM2, T10YIE, DGS2, DGS10",
           hy_base_8dec_pct=base, hy_path=path, hy_last_session_used=str(win.index[-1].date()), sessions_after_9dec_available=sessions_after,
           window_complete=sessions_after >= 5, hy_max_widening_bp=max_w, hy_first_session_at_or_above_15bp=first_hit,
           dT10YIE_bp=dbe, d2s10s_bp=curve, legs=legs, read_c="HIT" if all(legs.values()) else "MISS",
           final=all(legs.values()) or sessions_after >= 5)
json.dump(out, open(OUT / "dec9_read_c.json", "w"), indent=1)
print(json.dumps(out, indent=1))
