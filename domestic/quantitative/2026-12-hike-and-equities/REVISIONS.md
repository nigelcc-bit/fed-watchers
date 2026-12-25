# Revisions: hike and equities

Follows the repo rule in [`docs/REVISIONS.md`](../../../docs/REVISIONS.md).
- `PREREGISTRATION.md` and every file under `versions/` are frozen.
- `RESULT.md` is always the current version.

## Versions

| Version | Date | Who challenged | What was challenged | What changed | Verdict before -> after | Deviation from pre-registration |
|---|---|---|---|---|---|---|
| v1 | 2026-12-01, last added to 2026-12-19 | n/a (first issue) | n/a | First issue, with dated scoring sections added to 19 Dec | n/a -> H5 WEAK, H6 HOLDS, H7 INCONCLUSIVE, H8 WEAK; 9 Dec read (c) HIT, recorded as supported | Listed in `RESULT.md`, "Ledger and deviations" |
| v2 | 2026-12-25 | Research desk check (Claude), relayed by Nigel | (a) H6 passed narrowly and cannot tell Fed days from ordinary days. (b) One event was labelled supported, ahead of the study's own 8-week rule. (c) `t_fit` p-values are too small | Every desk number was reproduced first. (a) Calibrated p and ordinary-day comparison added; sentences saying H6 survives the false-discovery check corrected; the two single slopes now carry their ranges. (b) Base rate of read (c) added. (c) Cause reported and dependent labels listed; `t_fit` itself not changed. Three dated post-hoc sections and 11 ledger rows added. No pre-registered number was recomputed or replaced | H6: **HOLDS -> WEAK** (finding: supported -> weak). 9 Dec reads: **supported -> prior-only**; the read (c) HIT stands. H5, H7, H8 and the payrolls result: unchanged | **D6:** calibrated p for H6 by simulation. **D7:** H6's regression on non-FOMC days. **D8:** base rate of the read (c) rule. None was pre-registered. All three were run after the results were known, and all are in the ledger family "posthoc-2026-12-25", outside the pre-registered BH family |
| v3 | 2026-12-25 | Research desk check (Claude checking Claude's work), relayed by Nigel; for Cora to review | v2 found that `t_fit` p-values are too small but did not fix them. Putting the factor back is not enough: false alarms stay at 15% to 31% on FOMC-day data | Every desk number was reproduced first. `t_fit` now includes the factor; p-values come from a new random-sign test (`t_sign_test`). All t-fit p-values in H5, H6 and H8 replaced, with the old ones shown beside them. False-discovery result unchanged. `tests/test_tfit_size.py` now has to pass. New numbers are in `outputs/posthoc_tfit_fixed.csv`, `outputs/posthoc_tfit_false_alarms.json` and `outputs/posthoc_h5_h8_kill_basis.json`; 14 ledger rows added | H8: **WEAK -> INCONCLUSIVE** (finding: weak -> inconclusive). H5: WEAK -> WEAK, t-fit p <0.001 -> 0.040. H6: WEAK, unchanged. H7, 9 Dec reads: unchanged | **D9:** random-sign p-values replace the t-fit p-values of the pre-registered tail-audit. **D10:** ranges, chances of finding and drop-one checks for H5 and H8. Both post-hoc, outside the pre-registered BH family. The smallest effects that matter were chosen after the results were known (H8: +15bp on HY spreads per +10bp; H5: -0.20% on the S&P per +10bp) |

## Problem found while checking v2, fixed in v3

`t_fit` in `run/common.py` left out the (nu + 3) / (nu + 1) information factor, and it assumed that every day is equally noisy. v3 fixes the first and replaces the p-value because of the second. The three other studies that import it were checked at the same time: hiking-into-supply (v3), first-print-payrolls (v2) and data-lost-its-grip (no result changes).

## Not edited

- `outputs/h5_h8_results.json`, `outputs/h6_ex_crisis.json`, `outputs/posthoc_tfit_dependence.csv` and every earlier ledger row keep the old t-fit p-values. Rerunning `run/h5_h8.py` or `run/h6_ex_crisis.py` now would write the new ones.
- `run/check_tfit_size.py`, `run/check_tfit_covariance.py`, `run/check_h6_real_vs_breakeven.py` and `run/check_h6_addons.py` document the old fault, so they now ask for the old formula by name (`cov="em"`).
