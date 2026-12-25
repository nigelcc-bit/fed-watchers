# Revisions: hike and equities

Follows the repo rule in [`docs/REVISIONS.md`](../../../docs/REVISIONS.md).
- `PREREGISTRATION.md` and every file under `versions/` are frozen.
- `RESULT.md` is always the current version.

## Versions

| Version | Date | Who challenged | What was challenged | What changed | Verdict before -> after | Deviation from pre-registration |
|---|---|---|---|---|---|---|
| v1 | 2026-12-01, last added to 2026-12-19 | n/a (first issue) | n/a | First issue, with dated scoring sections added to 19 Dec | n/a -> H5 WEAK, H6 HOLDS, H7 INCONCLUSIVE, H8 WEAK; 9 Dec read (c) HIT, recorded as supported | Listed in `RESULT.md`, "Ledger and deviations" |
| v2 | 2026-12-25 | Research desk check (Claude), relayed by Nigel | (a) H6 passed narrowly and cannot tell Fed days from ordinary days. (b) One event was labelled supported, ahead of the study's own 8-week rule. (c) `t_fit` p-values are too small | Every desk number was reproduced first. (a) Calibrated p and ordinary-day comparison added; sentences saying H6 survives the false-discovery check corrected; the two single slopes now carry their ranges. (b) Base rate of read (c) added. (c) Cause reported and dependent labels listed; `t_fit` itself not changed. Three dated post-hoc sections and 11 ledger rows added. No pre-registered number was recomputed or replaced | H6: **HOLDS -> WEAK** (finding: supported -> weak). 9 Dec reads: **supported -> prior-only**; the read (c) HIT stands. H5, H7, H8 and the payrolls result: unchanged | **D6:** calibrated p for H6 by simulation. **D7:** H6's regression on non-FOMC days. **D8:** base rate of the read (c) rule. None was pre-registered. All three were run after the results were known, and all are in the ledger family "posthoc-2026-12-25", outside the pre-registered BH family |

## Open problem found while checking v2

`t_fit` in `run/common.py` leaves out the (nu + 3) / (nu + 1) information factor, so its p-values are too small. Fixing it would change numbers in this study and in the three others that import it. That needs its own revision of each study, so it is recorded here and not done.
