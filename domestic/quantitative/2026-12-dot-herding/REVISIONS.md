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

`outputs/results.json` and `outputs/tests.csv` are byte-identical in v1, v2 and v3.

## Challenges that did not change the result

- **2026-12-21, T2b bootstrap size (part of the v2 challenge).** The 2,000-draw rerun gives the same pooled ratio (**1.65**) and the same p (**1.0**), with 90% CI 1.47-1.77 (v1: 1.47-1.76).
- **2026-12-21, trimmed-dissenter sensitivity (part of the v2 challenge).** Dropping the single dot farthest from each December's median moves 2026 to SD rank **4 of 15**, ratio rank **3 of 15**, and predicted **0.245** vs actual **0.129**. This is still above the pre-registered 2/15 threshold and inside the 90% prediction interval (0.03-0.46). No verdict change.
