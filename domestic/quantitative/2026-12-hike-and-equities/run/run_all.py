#!/usr/bin/env python3
"""H5-H8 and the section 4 data-surprise map, end to end (seed 7). Pre-registration: ../PREREGISTRATION.md (commit 7470295).
Later steps: append_release.py (after each release), fed_priced.py (new ZQ snapshot), score_dec9.py (after 9 Dec)."""
import json
import sys

from common import OUT, Ledger
import h5_h8
import surprise_map

refresh = "--no-refresh" not in sys.argv
L = Ledger()
R, P = h5_h8.run(L, refresh=refresh)
S = surprise_map.run(L)
L.bh("S4")
L.write(OUT / "ledger.csv")
print(json.dumps(R["verdicts"]))
print(f"H5: {10 * R['h5']['coef']['d2y']['b_ols']:+.2f}% S&P per +10bp 2y (OLS); t-fit {10 * R['h5']['coef']['d2y']['b_t']:+.2f}%")
print(f"H7 effective N {R['h7']['effective_n']}; groups {R['h7']['primary']['above_n']} / {R['h7']['primary']['below_n']}")
print(S["map"][["indicator", "b_current", "verdict"]].to_string(index=False))
print(f"ledger rows: {len(L.rows)}")
