# Revisions: dot herding

Follows the repo rule in [`docs/REVISIONS.md`](../../../docs/REVISIONS.md).
- `PREREGISTRATION.md` and every file under `versions/` are frozen.
- `RESULT.md` is always the current version.

## Versions

| Version | Date | Who challenged | What was challenged | What changed | Verdict before -> after | Deviation from pre-registration |
|---|---|---|---|---|---|---|
| v1 | 2026-12-21 | n/a (first issue, PR #25) | n/a | First issue | n/a -> **H0** (H1 killed, H2 not reached, H3 killed; T3 revision pull HOLDS) | D1 (T3 via the Fed's participant key, pre-registered), D2 (post-hoc like-for-like T2c check), D3 (key-parser fix before analysis) |
| v2 | 2026-12-21 | Cora's review, relayed by Nigel (follow-up prompt) | (a) T2b bootstrap draws; (b) the per-meeting T2 file mismatched the numbers quoted; (c) a degenerate decision-rule leg; (d) the 2026 SD rests on one dissenting dot; (e) commit timing; (f) the headline overstated support for H0 | (a) **D4** logged; T2b rerun with 2,000 draws, p unchanged at **1.0**. (b) Per-meeting file split by rule, and a duplicate-column bug in `events.csv` fixed. (c) Documented: the leg can never fire, and H1 was unreachable at decision step 3. (d) POST-HOC trimmed-dissenter sensitivity (one rule), outside BH. (e) Timing disclosed. (f) Headline reworded with a power note; FINDINGS confidence **65% -> 55%**. H4 pre-registered in `PREREGISTRATION_H4.md`, not run | Pre-registered labels unchanged: **H0 -> H0**, H1 KILLED, H2 not reached, H3 KILLED, T3 HOLDS. Headline wording: "H0" -> **"H0 not rejected; the study has low power at N=14"** | **D4:** the pre-registration says T2b uses the same 2,000-draw bootstrap as T2a; `run/analysis.py` used 500. The original T2b output is kept; the rerun sits beside it (`outputs/t2b_rerun_2000.json`). Recorded here, not in PREREGISTRATION.md |
| v3 | 2026-12-22 | Cora's second review (22 Dec 2026), relayed by Nigel | (a) Wording that claimed normality, which a failure to reject at N=14 does not show; (b) "H1 killed" read as stronger than the rule allows; (c) DH-C5 cited but not defined; (d) the trim script credited to the reviewer | Wording, plus the confidence figure in (e). (a) Exhibit 1 and 5 titles, the verdict paragraph and the cluster bullet reworded. (b) H1 qualified in RESULT.md, FINDINGS and README; label kept. (c) DH-C5 defined in RESULT.md, scored on the December rule. (d) Script credited to the research desk. (e) RESULT.md confidence aligned to the 55% set in v2; v2 changed it only in FINDINGS. No test number, label or verdict changed; confidence aligned to 55% | **H0 not rejected, low power -> H0 not rejected, low power** | None new |
| v4 | 2026-12-24 | Research desk check, relayed by Nigel | T3 cannot identify a pull toward the median: the transition fixed effects absorb the median, so g is the coefficient on minus a participant's own previous dot | Reproduced first: g is **0.242221** with the median, 0, 100 or a random number per meeting as the target. T3a, T3b and T3c withdrawn as evidence; the sentence saying the placebo rules out plain mean reversion removed; Exhibit 4 retitled; `run/t3_identification_check.py` added. No number was recomputed or replaced, and no replacement test was run | T3 revision pull: **HOLDS -> INCONCLUSIVE (not identified)**. Overall verdict: **H0 not rejected, low power -> unchanged**. H1 KILLED (on T1b), H2 not reached, H3 KILLED: unchanged | None. T3 was run as pre-registered; the fault is in the pre-registered test |
| v5 | 2026-12-25 | Research desk audit of every killed finding (Claude checking Claude's work), relayed by Nigel; for Cora to review | H1 was called killed on a test (T1b) that had little chance of seeing a real squeeze | Reproduced from `outputs/t4_spf.csv`: a 30% squeeze is caught in 2 of 13 past Decembers (15%). H1 paragraph, hypothesis table and the summary line in `CHARTS.md` reworded; dated post-hoc section and kill-basis line added. No number, chart or output file changed | H1: **KILLED -> INCONCLUSIVE**. Overall verdict: **H0 not rejected, low power -> unchanged**. H2 not reached, H3 KILLED, T3 withdrawn: unchanged | Post-hoc power check. The smallest effect that matters was chosen after the results were known (dots 30% tighter than normal) |
| v6 | 2026-12-25 | Research desk check after Cora's second-wave review, relayed by Nigel | H3 was killed on a rank (T4a), which does not say what is ruled out | 90% ranges computed for the 2026 SPF ratio with five measures of spread; three of the five still contain the same squeeze as the Fed's. Hypothesis table, T4 card and a dated post-hoc section updated; kill-basis line added. No number, chart or published output file changed | H3: **KILLED -> INCONCLUSIVE**. Overall verdict: **H0 not rejected, low power -> unchanged** | Post-hoc ranges. The mark was chosen after the result was known |

`outputs/results.json` is byte-identical in every version, and v5 and v6 leave `outputs/tests.csv` as it was in v4. `outputs/tests.csv` is byte-identical in v1, v2 and v3; v4 changes only the note and verdict of the three T3 rows, and the earlier file is in `versions/v3/outputs/`.

## Why the overall verdict does not move in v4

- **H0 is decided at step 1** of the decision rule, on T1a, T1b and T1h. T3 is not used there.
- **BH does not depend on T3.** Ranking the remaining 13 tests without it gives BH p of 0.87 (T1a), 0.77 (T1b) and 1.00 (T1h). Nothing rejects either way.
- **H1 stays killed on T1b** (36th percentile, not at or below 2/15). Its T3 legs never fired, and now carry no information.

## Open problem found while checking v4

`PREREGISTRATION_H4.md` (strategic signalling, **not run**) has the same gap. Its signal is the fitted dot minus the previous median, with SEP fixed effects, so the median drops out and the slope is only the slope on the fitted dot. The file is frozen and is not edited. H4 should get a new pre-registration before the 2021 compilation is used.

## Challenges that did not change the result

- **2026-12-21, T2b bootstrap size (part of the v2 challenge).** The 2,000-draw rerun gives the same pooled ratio (**1.65**) and the same p (**1.0**), with 90% CI 1.47-1.77 (v1: 1.47-1.76).
- **2026-12-21, trimmed-dissenter sensitivity (part of the v2 challenge).** Dropping the single dot farthest from each December's median moves 2026 to SD rank **4 of 15**, ratio rank **3 of 15**, and predicted **0.245** vs actual **0.129**. This is still above the pre-registered 2/15 threshold and inside the 90% prediction interval (0.03-0.46). No verdict change.
