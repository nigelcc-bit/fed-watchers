# Revisions: has data lost its grip

Follows the repo rule in [`docs/REVISIONS.md`](../../../docs/REVISIONS.md).
- `PREREGISTRATION.md` and every file under `versions/` are frozen.
- `RESULT.md` is always the current version.

## Versions

| Version | Date | Who challenged | What was challenged | What changed | Verdict before -> after | Deviation from pre-registration |
|---|---|---|---|---|---|---|
| v1 | 2026-12-14, live test scored 2026-12-18 | n/a (first issue) | n/a | First issue, then the pre-registered live test | n/a -> H1a KILLED, H1b KILLED, H1c WEAK, H2 KILLED, H3 KILLED | None listed |
| v2 | 2026-12-25 | Research desk audit of every killed finding (Claude checking Claude's work), relayed by Nigel; for Cora to review | (a) H3 compared 2008 speech days with no 2008 release days. (b) H1a and H2 were worded more broadly than their ranges allow | The published H3 was reproduced first (-0.13, -0.33 to +0.07), then rerun from 2016-01-04 (-0.05, -0.20 to +0.10); both are shown. False-discovery table recomputed: nothing survives, as before. H1a and H2 narrowed. The "2016-2026" sample label on H3 corrected. Kill-basis lines added | H3: **KILLED -> INCONCLUSIVE**. H1a: KILLED -> KILLED, "does not halve". H2: KILLED -> KILLED, "does not stop". H1b, H1c, H4: unchanged | **D1 (25 Dec 2026):** the pre-registration sets the H3 window at 2008-03 to 2026-12-10 and v1 followed it. v2 uses 2016-01-04 to 2026-12-10, because no release day exists before that. The smallest effect that matters was chosen after the results were known (H1a: the response halves; H2: no response; H3: +0.10 in the ratio) |

## Not edited

- `outputs/results.json` and `outputs/ledger.csv` keep the v1 H3 numbers. The corrected ones are in `outputs/posthoc_kill_basis.json`.
- `run/analysis.py` still starts its panel in March 2008, as pre-registered.
- `CHARTS.md` has no H3 chart. Its H1a and H2 captions still say KILLED, which is still the verdict.

## Challenges that did not change the result

- **2026-12-25, research desk check (Claude checking Claude's work), relayed by Nigel: the fat-tail fit's p-values were too small.** Checked with the random-sign test from hike-and-equities v3. H1a, change after a hike: two-sided p 0.24 -> 0.30, 90% range -0.14 to +0.65, which still rules out a halving (-0.50). H1b: 0.39 -> 0.35. H1c: 0.61 -> 0.70. H2: 0.90 -> 0.90, 90% range -0.79 to +0.79. No verdict here rests on a t-fit p and `RESULT.md` quotes none, so there is no new version. `run/analysis.py` now uses the new test; `outputs/results.json` and `outputs/ledger.csv` keep the old values. The smallest effect that matters for H1a was chosen after the results were known.
