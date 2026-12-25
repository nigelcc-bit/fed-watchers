"""POST-HOC (25 Dec 2026, not pre-registered). H1's like-for-like table on the SF Fed file published 23 Dec 2026 (data to Nov 2026).
Usage: python check_h1_november_vintage.py <repo> <out_json>. Also scores the pre-registered live test (>= 1.35 and rising 4 months, or <= 1.20)."""
import json, sys
from pathlib import Path
import pandas as pd
F = Path(sys.argv[1]) / "data/raw/pce_supply_demand_wages/1_sf_fed_supply_demand_pce/supply-demand-pce-inflation_2026-12-23.xlsx"
x = pd.read_excel(F, sheet_name="Data").iloc[:, :4]; x.columns = ["m", "D", "A", "S"]
x = x.apply(lambda c: c if c.name == "m" else pd.to_numeric(c, errors="coerce")).dropna(); x["T"] = x.D + x.A + x.S; x = x.set_index("m")
on = x[(x["T"] >= 1.75) & (x["T"] <= 2.25)]; last, base = x.iloc[-1], on.mean(); over = last - base; d = x.D.iloc[-5:].round(2)
rising4 = bool((d.diff().dropna() > 0).all())
out = dict(month=x.index[-1], n_on_target=len(on), now=last.round(2).to_dict(), on_target_mean=base.round(3).to_dict(), ratio=(last / base).round(2).to_dict(),
           overshoot_pp=over.round(2).to_dict(), share_of_overshoot=(over / over["T"]).drop("T").round(3).to_dict(), demand_path=d.to_dict(), rising_4_months=rising4,
           live_test="hawks' case strengthens" if d.iloc[-1] >= 1.35 and rising4 else ("mirage case strengthens" if d.iloc[-1] <= 1.20 else "no change"))
Path(sys.argv[2]).write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
