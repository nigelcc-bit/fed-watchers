"""Score the pre-registered live test (PREREGISTRATION.md section 7) for 15-16 Dec 2026.
Actuals: first prints, m/m % from FRED SA index levels as published (rounded to 1 dp, as BLS/Census publish),
cross-checked against Investing.com's release history. Consensus: the pending rows in the 14 Dec pack (also in PREREGISTRATION.md).
z = (actual - consensus) / trailing-36 sd from data/live_test_sd.csv. Predictions: g E and (g + d) E from outputs/results.json."""
import json, sys, datetime as dt, subprocess
from pathlib import Path
import pandas as pd
ST = Path(__file__).resolve().parents[1]; O = ST / "outputs"

def fred(sid, start="2026-09-01", end="2026-12-18"):
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}&cosd={start}&coed={end}"
    raw = subprocess.run(["curl", "-sfL", url], capture_output=True, check=True).stdout.decode()
    rows = [l.split(",") for l in raw.strip().splitlines()[1:]]
    return pd.Series({pd.Timestamp(d): float(v) for d, v in rows if v not in ("", ".")})

fetched = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
dgs2 = fred("DGS2", "2026-12-10")
def mom(sid):
    s = fred(sid); n, o = s.loc["2026-11-01"], s.loc["2026-10-01"]
    return round((n / o - 1) * 100, 1), float(n), float(o)
R = json.load(open(O / "results.json")); sd = pd.read_csv(ST / "data/live_test_sd.csv").set_index("indicator")["sd_trail36_for_next_release"]
g, d = R["H1a"]["g"]["b_ols"], R["H1a"]["d"]["b_ols"]; bA = R["stepA"]["b"]
hb, hg, hd = R["robust"]["headline"]["b"], R["robust"]["headline"]["g"], R["robust"]["headline"]["H1a_d"]
spec = [("2026-12-15", "Core_PPI_MoM", "PPIFES", 0.2, "primary"), ("2026-12-15", "PPI_MoM", "PPIFIS", -0.2, "headline"),
        ("2026-12-16", "Core_Retail_Sales_MoM", "RSFSXMV", -0.1, "primary"), ("2026-12-16", "Retail_Sales_MoM", "RSAFS", 0.0, "headline")]
rows = []
for day, ind, sid, cons, model in spec:
    act, lvl_n, lvl_o = mom(sid)
    z = (act - cons) / sd[ind]
    b, gg, dd = (bA[ind], g, d) if model == "primary" else (hb[ind], hg, hd)
    E = b * z; pn, pp = gg * E, (gg + dd) * E
    t = pd.Timestamp(day); prev = dgs2[dgs2.index < t].iloc[-1]; d2y = round((dgs2[t] - prev) * 100, 1)
    en, ep = abs(d2y - pn), abs(d2y - pp)
    closer = "tie" if abs(en - ep) < 1e-9 else ("POST" if ep < en else "normal")
    h2_point = int(E < 0 and d2y > 0.5 * pn)  # dovish surprise and d2y fell by less than half the normal prediction
    rows.append(dict(date=day, indicator=ind, model=model, fred_series=sid, nov_index=lvl_n, oct_index=lvl_o, print_mom=act,
                     pending_expectation_mom=cons, surprise=round(act - cons, 2), sd=round(float(sd[ind]), 4), z=round(z, 3), E_bp=round(E, 3),
                     pred_normal_bp=round(pn, 2), pred_post_bp=round(pp, 2), dgs2_prev=float(prev), dgs2_day=float(dgs2[t]), d2y_bp=d2y,
                     abs_err_normal=round(en, 2), abs_err_post=round(ep, 2), closer=closer, dovish=bool(E < 0), h2_point=h2_point))
out = dict(fetched_utc=fetched, source="FRED fredgraph.csv (DGS2, PPIFES, PPIFIS, RSFSXMV, RSAFS); actuals cross-checked on Investing.com release history",
           params=dict(g=g, d=d, headline_g=hg, headline_d=hd), rows=rows)
json.dump(out, open(O / "live_test_scored.json", "w"), indent=1)
print(pd.DataFrame(rows)[["date", "indicator", "print_mom", "pending_expectation_mom", "z", "pred_normal_bp", "pred_post_bp", "d2y_bp", "abs_err_normal", "abs_err_post", "closer", "h2_point"]].to_string())
