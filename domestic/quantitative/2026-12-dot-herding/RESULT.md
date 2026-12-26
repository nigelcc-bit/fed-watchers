Version: v6, 2026-12-25

# Result: Dot herding

Run 2026-12-21.
- **Pre-registration:** [PREREGISTRATION.md](PREREGISTRATION.md), commit 96e1052, written after the data gates (6cb336a) and before any outcome.
- **Gates:** [data/GATES.md](data/GATES.md).
- **Every test:** [outputs/tests.csv](outputs/tests.csv).
- **Per-SEP table:** [outputs/events.csv](outputs/events.csv).
- **Charts:** [CHARTS.md](CHARTS.md).
- **Code:** `run/parse_*.py`, `run/gates.py`, `run/analysis.py`, `run/charts.py`; follow-up checks in `run/t2b_rerun.py`, `run/t3_identification_check.py` and `scripts/trim_*.py`.
- **Version history:** v1 issued 21 Dec 2026 (PR #25), frozen at [versions/v1/RESULT.md](versions/v1/RESULT.md). v2 adds corrections and disclosures, listed in [REVISIONS.md](REVISIONS.md) and in [the last section](#follow-up-corrections-and-disclosures-added-2026-12-21-post-results); it is frozen at [versions/v2/RESULT.md](versions/v2/RESULT.md). v3 changes wording and aligns the confidence to 55%; it is frozen at [versions/v3/RESULT.md](versions/v3/RESULT.md). No pre-registered number, verdict or test result changed in v2 or v3. **v4 withdraws T3a, T3b and T3c** as evidence of a pull toward the median: the test cannot identify it. The overall verdict (H0 not rejected) does not change. v4 is frozen at [versions/v4/RESULT.md](versions/v4/RESULT.md). **v6 moves H3 (private forecasters) from KILLED to INCONCLUSIVE:** see [the H3 recheck](#h3-recheck-what-does-the-range-rule-out-added-25-dec-2026-post-hoc). v5 is frozen at [versions/v5/RESULT.md](versions/v5/RESULT.md). **v5 moves H1 (herding) from KILLED to INCONCLUSIVE:** the test it was killed on had little chance of seeing a real squeeze. No test number changes, and H0 is still not rejected.

## Verdict: H0 not rejected; the study has low power at N=14

**For Dec 2026, the test does not reject the historical relationship between the dispersion of rate dots and the dispersion of participants' own macro forecasts. This shows neither compression nor normality. With 14 historical Decembers, the data do not support H0 over modest herding: they fail to reject it.** See the power note in the follow-up section.

- **Rate dots:** the year-ahead rate SD is **0.29pp**, rank **8 of 15** Decembers (**50th percentile**).
- **Relative to inflation views:** the rate SD divided by the core PCE SD is **1.31**, rank **6 of 15** (**36th percentile**).
- **Against the historical relationship:** a regression of rate SD on core and unemployment SD predicts **0.30** for 2026, against an actual **0.29** (90% prediction interval **0.09 to 0.50**).
- **The look of the cluster comes from one dissenter:** 17 of 18 dots sit inside 25bp. That share is high (**86th percentile**), but not significant. Two earlier Decembers (2019, 2020) had all dots inside 25bp.

**Withdrawn in v4: the pull toward the previous median.** v1 to v3 said participants' revisions drift toward the previous median (**g = 0.24**, against **0.12** toward a random peer). That test cannot show it.
- **Why:** the test has a fixed effect for each transition, and the previous median is one number per transition. The fixed effect absorbs it, so g is only the coefficient on minus a participant's own previous dot. That is ordinary mean reversion.
- **The check:** g is **0.242221** with the median as the target, and also with 0, with 100, or with a random number per meeting.
- **The placebo does not rule out plain mean reversion.** It is lower because one peer's dot adds noise to the regressor, which shrinks the slope. Adding pure noise of the same size to the median gives **0.12** as well.
- **What is left:** whether revisions pull toward the median is **inconclusive**. It is not shown to be false.

**H1 is inconclusive (v5; v1 to v4 said killed).** The 2026 ratio sits at the **36th percentile**, which misses the pre-registered bar, but the bar would have caught dots 30% tighter than normal only about **15%** of the time. So herding is unproven, not disproved. Historically, dots are **1.82 times** as dispersed as participants' own forecasts predict under a common rule, not less. That speaks to 2012-2020 on average, not to a squeeze in 2026.

**Would change if:**
- the **Dec 2021 compilation and key** (due about January 2027 on the Fed's 5-year schedule) show 2021's excess tightness ratio below 1;
- the **2026 individual projections** (about 2031) put 2026 below every 2012-2020 December ratio.

**Next step:** rerun T2 with the 2021 compilation when it is released. T3 is not rerun as written; a test of the pull toward the median needs its own pre-registration.

## Hypothesis table (killed and surviving, equally prominent)

| Hypothesis | Status | Deciding numbers |
|---|---|---|
| **H0** no anomaly | **NOT REJECTED (verdict; low power at N=14)** | T1h t **-0.03**, p **0.97**; T1a and T1b BH p **0.78** and **0.67** |
| **H1** herding | **INCONCLUSIVE** (v5; was KILLED) | It did not clear the pre-registered bar (T1b 36th percentile), but a 30% squeeze would have been seen about **15%** of the time. The rule could never have returned H1 as the verdict, because that needed a 2026 ratio below Dec 2020's 0.00. Herding is not ruled out. T1b rank **6 of 15**; T2c 2026 ratio **1.42** sits inside the 2012-2020 range. The revision-pull leg (T3) is **withdrawn**, not failed |
| **H2** shared rule shift | Not reached (H0 wins first); not killed | Dots are **more** dispersed than the rule predicts (pooled **1.82**); 2026 projection **1.42** is not below every past December |
| **H3** common information | **INCONCLUSIVE** (v6; was KILLED) | SPF 2026 rate/inflation ratio **1.56**, above its 2012-2025 median **1.24** (rank **12 of 15**). The range rules out the Fed's squeeze with the standard deviation, but not with three measures that lean less on far-out forecasts |

**Confidence: 55%.**
- No T1 measure comes near significance, but the tests could not have cleared the bar on rank alone (power note below). This is a failure to reject, not evidence for H0.
- But **N = 14** historical Decembers, 2026 is aggregate-only, and T2c leans on past correlations.
- Three of the 14 historical Decembers (2012, 2013, 2020) sit at the zero bound, and in 2020 every dot is at the floor.

## T1 Aggregate base rate (all December SEPs 2012-2026)

```
VERDICT: H0 consistent | confidence 55%
Claim: Dec 2026 rate dispersion is unusually low for the macro dispersion behind it.
Method: year-ahead dot SD, IQR, 25bp cluster share; core PCE and unemployment SD from 0.2-point bucket midpoints; rank p = (k+1)/(n+1); OLS prediction interval.
Data: 15 December SEPs 2012-2026 (individual compilations 2012-2020, accessible tables 2021-2026) | Trials counted: 8
```

| Test | Dec 2026 | Rank / percentile | p | BH p | Label |
|---|---|---|---|---|---|
| T1a rate SD | **0.29pp** | 8 of 15; **50th** | 0.53 | 0.78 | KILLED (not low) |
| T1b rate SD / core PCE SD | **1.31** | 6 of 15; **36th** | 0.40 | 0.67 | KILLED (not low) |
| T1c rate SD / unemployment SD | 1.42 | 6 of 15; 36th | 0.40 | 0.67 | KILLED |
| T1d rate IQR | 0.25pp | 57th | 0.60 | 0.80 | KILLED |
| T1e cluster share in 25bp | **0.94** | **86th** (toward high) | 0.20 | 0.59 | KILLED (not significant) |
| T1f rate/core ratio vs all 58 earlier SEPs | 1.31 | 21st | 0.22 | 0.59 | KILLED |
| T1g ZLB Decembers excluded (2012, 2013, 2020; n = 11) | 1.31 | 5 of 12 | 0.42 | 0.67 | KILLED |
| T1h vs historical relationship (two-sided) | actual 0.29 vs predicted **0.30** | t = -0.03 | 0.97 | 1.00 | **H0 consistent** |

- **Small-sample intervals (Beta(1,1)), share of Decembers at or below 2026:**
  - rate SD: **7 of 14**, posterior **0.50** (90% CI **0.30 to 0.70**);
  - rate/core ratio: **5 of 14**, posterior **0.38** (90% CI **0.19 to 0.58**).
  - The Hoeffding half-width at n = 14 is **0.33**, so 14 Decembers cannot pin down a percentile to better than about a third.
- **Full table of December SEPs** (`outputs/events.csv`):

| Dec SEP | Dots | Rate SD | Core SD | U SD | Rate/core | Cluster 25bp | Median dot |
|---|---|---|---|---|---|---|---|
| 2012 (ZLB) | 19 | 0.21 | 0.16 | 0.24 | 1.31 | 0.89 | 0.13 |
| 2013 (ZLB) | 17 | 0.30 | 0.14 | 0.15 | 2.15 | 0.88 | 0.13 |
| 2014 | 17 | 0.59 | 0.18 | 0.10 | 3.19 | 0.41 | 1.13 |
| 2015 | 17 | 0.33 | 0.20 | 0.17 | 1.66 | 0.59 | 1.38 |
| 2016 | 17 | 0.32 | 0.10 | 0.10 | 3.11 | 0.59 | 1.38 |
| 2017 | 16 | 0.39 | 0.10 | 0.15 | 3.78 | 0.56 | 2.13 |
| 2018 | 17 | 0.26 | 0.09 | 0.16 | 2.80 | 0.65 | 2.88 |
| 2019 | 17 | 0.11 | 0.10 | 0.17 | 1.13 | 1.00 | 1.63 |
| 2020 (ZLB) | 17 | 0.00 | 0.19 | 0.66 | 0.00 | 1.00 | 0.13 |
| 2021 | 18 | 0.19 | 0.27 | 0.24 | 0.70 | 0.83 | 0.875 |
| 2022 | 19 | 0.21 | 0.26 | 0.29 | 0.80 | 0.79 | 5.125 |
| 2023 | 19 | 0.36 | 0.20 | 0.18 | 1.84 | 0.58 | 4.625 |
| 2024 | 19 | 0.28 | 0.22 | 0.09 | 1.25 | 0.68 | 3.875 |
| 2025 | 19 | 0.46 | 0.16 | 0.10 | 2.79 | 0.42 | 3.375 |
| **2026** | **18** | **0.29** | **0.22** | **0.21** | **1.31** | **0.94** | **4.625** |

## T2 Within-meeting rule (individual, 2012-2020)

```
VERDICT: KILLED (no compression) | confidence 70%
Claim: dots are tighter than participants' own forecasts imply under a common rule (excess tightness ratio below 1).
Method: dot_i on own year-ahead core PCE, own unemployment gap, own longer-run rate, meeting fixed effects, SEs clustered by person; leave-one-meeting-out ratios; participant bootstrap.
Data: 9 December SEPs (149 participant rows), 36 SEPs (594 rows), Fed participant keys | Trials counted: 3
```

- **Pooled December rule** (pp of dot per pp):

  | Term | Coefficient | Clustered SE |
  |---|---|---|
  | Own core PCE | **0.69** | 0.26 |
  | Own unemployment gap | -0.11 | 0.09 |
  | Own longer-run rate | **0.24** | 0.12 |

  - The **within-meeting R-squared is 0.27**: own forecasts explain about a quarter of the cross-sectional spread of dots. All 36 SEPs give 0.33, with core **1.15** and longer-run **0.31**.
- **T2a, pooled December excess tightness ratio: 1.82** (90% bootstrap CI **1.45 to 2.06**; p for a ratio below 1 is **1.00**). Dots are almost twice as dispersed as own forecasts imply. **No compression.**
- **T2b, all 36 SEPs: 1.65** (90% CI **1.47 to 1.76**).
- **By December** (December rule, from `outputs/t2_meetings_dec_rule.csv`; this also feeds `charts/03-excess-tightness.csv` and T2c):

  | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 |
  |---|---|---|---|---|---|---|---|---|
  | 1.01 | 2.26 | 3.94 | 1.51 | 2.61 | 3.43 | 2.62 | **0.87** | 0.00 (all dots at the floor) |

  Only 2019 and the zero-bound 2020 fall below 1.
- **T2c, Dec 2026 projection:** predicted SD **0.21**, from 2026 histogram SDs and the average 2012-2020 within-meeting correlations; observed **0.29**.
  - **Ratio 1.42.** Rank 4 of 10 among the nine December ratios plus 2026 (p **0.40**).
  - It sits **inside** the historical range.
- **D2 (post-hoc, not a verdict):** rebuilding the historical ratios the same approximate way as 2026 (histogram marginals plus average correlations) gives the same rank (p **0.40**).

## T3 Revision drift (individual, 2012-2020, key linkage; deviation D1): WITHDRAWN

```
VERDICT: INCONCLUSIVE, the test cannot identify the claim (v4; v1 to v3 said HOLDS, confidence 70%)
Claim: revisions pull toward the previous median beyond own forecast revisions (g > 0, and more than toward a random peer).
Method: fixed-event revisions; delta dot on delta own core PCE, delta own unemployment, delta own longer-run rate, gap to previous median; transition fixed effects; SEs clustered by person; 500-draw random-peer placebo.
Data: 557 participant transitions, 35 consecutive SEP pairs, 34 people | Trials counted: 3
```

**The numbers as run.** They are arithmetically right and answer a different question, so none counts as evidence of a pull toward the median:

| Test | g | 90% CI | p | BH p | Label |
|---|---|---|---|---|---|
| T3a median pull | 0.24 | 0.21 to 0.28 | 7e-30 | 5e-29 | **WITHDRAWN** (was HOLDS) |
| T3b vs random-peer placebo (mean 0.12, 90% range 0.10-0.14) | 0.24 vs 0.12 | | 0.000 (0 of 500 draws reached 0.24) | 0.000 | **WITHDRAWN** (was HOLDS) |
| T3c without zero-bound transitions (349 rows, 23 pairs) | 0.21 | | 1e-17 | 5e-17 | **WITHDRAWN** (was HOLDS) |

**The same regression with other targets** (`run/t3_identification_check.py`, `outputs/t3_identification_check.json`):

| Target in place of the previous median | g, all 557 rows | g, without zero-bound (349 rows) |
|---|---|---|
| Previous median (as published) | 0.242221 | 0.213656 |
| 0 | 0.242221 | 0.213656 |
| 100 | 0.242221 | 0.213656 |
| A random number per meeting | 0.242221 | 0.213656 |

- **Why they are equal:** the regressor is target minus own previous dot. Any target that is one number per transition is absorbed by the transition fixed effect.
- **What g measures:** a participant 50bp above colleagues moves about 12bp back by the next SEP. That is mean reversion of the participant's own dot. It would look the same if nobody looked at the median.
- **Why the placebo is lower:** a random peer's dot is the meeting average plus noise with about the same spread as the participant's own dot. Noise in a regressor shrinks its slope, here by about half. The median plus pure noise of that size gives **0.121**, against the placebo's **0.120**.
- **Own-forecast controls** are unaffected: a 1pp upward revision to own core PCE comes with a **0.23pp** higher dot; a 1pp higher own longer-run rate with **0.21pp**.
- **No replacement test is run here.** A replacement would have to compare meetings, or use a target that differs between people at the same meeting. It belongs in a new pre-registration.

## T4 Non-Fed baseline (SPF)

```
VERDICT: H3 INCONCLUSIVE (v6, 25 Dec 2026; v1 to v5 said KILLED, confidence 60%)
Claim: private forecasters show the same compression in 2026 (common information).
Method: Q4 SPF, SD of the next-year Q4 T-bill (TBILL6) over SD of next-year core PCE (COREPCEB); rank p.
Data: Q4 SPF 2012-2026, 18 to 34 respondents | Trials counted: 2
```

- **T4a:** the SPF 2026 ratio is **1.56**, rank 12 of 15 (p **0.80**), above its 2012-2025 median of **1.24**. Private forecasters are **not** tight on rates relative to inflation in 2026. **The pre-registered H3 kill condition was met.** v6 no longer treats that as a kill, because a rank does not say what is ruled out.
- **T4b:** FOMC ratio / SPF ratio = **0.84**, rank 3 of 15 (p **0.20**, BH **0.59**). The FOMC is somewhat tighter than private forecasters this year, but not significantly so.
- **Caveats:**
  - the T-bill is not the fed funds rate, and the SPF is surveyed about four weeks earlier;
  - the Q4/Q4 definition of COREPCEB was not checked against the SPF documentation (the fetch was refused in this session).

## False-discovery check (BH, q = 0.10, 16 tests)

The family has 16 tests, as pre-registered. No test was prior-only: T1g kept 11 Decembers.

**Survivors that count as evidence: none (v4).** T3a, T3b and T3c clear BH as computed (all BH p < 1e-16) but are withdrawn. **Killed or not significant:** every T1, T2 and T4 test (smallest BH p **0.59**). Ranking the other 13 tests without T3 gives a smallest BH p of **0.77**, so no verdict depends on whether T3 is counted. The full table is in `outputs/tests.csv`, which also logs the D2 post-hoc row (excluded from BH).

## Deviations

- **D1 (pre-registered, before results):** T3 links participants through the Fed's published participant key. The participant numbers themselves are randomized at each meeting (G1).
- **D2 (post-hoc, logged, not a verdict):** a like-for-like rebuild of the T2c comparison ratios. It does not change the rank.
- **D3 (parser fix after the gates commit):** the participant-key parser split two rows wrongly (a name and affiliation separated by a single space in two 2012-2013 keys). It was fixed by matching affiliations against the 12 Reserve Bank cities before any analysis ran. The gate claims are unchanged: 37 people, key counts equal SEP counts, no duplicate person within a meeting. `data/sep_keys.csv` is regenerated.
- **D4 (logged after results, in [REVISIONS.md](REVISIONS.md)):** T2b used 500 bootstrap draws, not the pre-registered 2,000. A rerun with 2,000 draws gives the same p (1.0). Details in the follow-up section.

## Honest limits

- **Small N:** 14 historical Decembers for T1 and T4, and 9 individual Decembers for T2.
- **2026 is aggregate-only.** Individual 2026 projections are due about 2031, so T2c uses past correlations.
- **Rounding:**
  - dots are 1/8-point midpoints;
  - macro forecasts are rounded to 0.1 and replaced by 0.2-point bucket midpoints in T1 (about 0.06pp of added SD);
  - rounding in a participant's own previous dot adds to T3's mean reversion.
- **Zero bound:** 2012, 2013 and 2020 Decembers have dots stuck at the floor. T1g and T3c exclude them, with the same conclusions.
- **Pull toward the median:** not identified (T3, withdrawn in v4). Even an identified pull would not separate herding from learning.
- **Related work:** the market side is in `2026-12-data-lost-its-grip`, where the 2y did not lose its sensitivity to data after commitment. The dot shift to **4.625%** for 2027 is recorded in `2026-11-peak-hawk-or-2018`.

## Follow-up corrections and disclosures (added 2026-12-21, post-results)

Added in **v2** (follow-up PR after review of PR #25; v1 is frozen at [versions/v1/RESULT.md](versions/v1/RESULT.md); the change log is in [REVISIONS.md](REVISIONS.md)). **No pre-registered number, verdict label or test result is changed** in v2 or v3: `outputs/results.json` and `outputs/tests.csv` were byte-identical to the v1 versions (v4 relabels the three T3 rows of `tests.csv`; `results.json` is still untouched), and PREREGISTRATION.md is untouched. Everything new here is **POST-HOC**, outside the BH family, and does not change the verdict.

### 1. Power note: what "H0 not rejected" means at N=14

- **The rank floor.** The December rank tests compare 2026 with 14 earlier Decembers, so the smallest possible rank p is **1/15 = 0.067**. This applies to T1a-e, T4a and T4b.
- **What BH needs at that p.** Under BH at q = 0.10 over 16 tests, a p of 0.067 clears only if **at least 11** of the 16 tests sit at p <= 0.067.
  - There are only seven such rank tests.
  - Even if all seven had sat at the floor alongside T3's three tiny p-values, that makes 10 tests, so none of the seven could clear.
  - T1g (floor 1/12) and T2c (floor 1/10) are weaker still.
  - **Only T1f** (ranked among 58 SEPs, floor 1/59 = 0.017, which needs 3 tests at or below it) and the non-rank tests (T1h, T2a, T2b) could have cleared BH.
- **T1h is wide.** Its 90% prediction interval for the 2026 rate SD is **0.09 to 0.50** around a prediction of 0.30. Any 2026 value between about a third and about one and two-thirds of the prediction would have looked "normal".
- **Reading:** the study fails to reject H0. **The data do not support H0 over modest herding.** A real but modest compression would very likely have produced the same result. The headline, FINDINGS and README now say "H0 not rejected; the study has low power at N=14".

### 2. D4: T2b bootstrap draws

- **The deviation:** PREREGISTRATION.md section 5 says T2b uses the same bootstrap as T2a (2,000 draws). `run/analysis.py` used **500** for T2b. This is logged as **D4** in this study's [REVISIONS.md](REVISIONS.md). Under the repo rule (`docs/REVISIONS.md`), deviations are not written into the frozen pre-registration.
- **The original stays:** 500 draws, 90% CI **1.47 to 1.76**, p **1.0**, unchanged in `results.json` and `tests.csv`.
- **The rerun:** 2,000 draws, seed 7, `run/t2b_rerun.py` reusing analysis.py's T2 functions unchanged, output `outputs/t2b_rerun_2000.json`.
  - pooled ratio **1.65** (identical);
  - 90% CI **1.47 to 1.77**;
  - **p 1.0**.
- **p does not change.**

### 3. Which T2 file feeds which number (fixes a mismatch)

The old `outputs/t2_meetings.csv` held per-meeting ratios from the **all-SEP rule** (Dec 2012 = **0.737**). The RESULT.md table, `charts/03-excess-tightness.csv` and T2c use the **December rule** (Dec 2012 = **1.005**). The file is now split:

| File | Rule | Feeds |
|---|---|---|
| `outputs/t2_meetings_dec_rule.csv` (new) | December rule (T2a, 9 Decembers) | the "By December" table above, `charts/03-excess-tightness.csv`, T2c's historical ratios |
| `outputs/t2_meetings_allsep_rule.csv` (renamed from `t2_meetings.csv`, content unchanged) | all-SEP rule (T2b, 36 SEPs) | T2b only |

- **`outputs/events.csv` now carries both** (`t2_ratio_dec_rule`, `t2_ratio_allsep_rule`).
- **A second bug is fixed in the same place.** `run/charts.py` merged the T2 columns into `events.csv` on every run, so a second run had left duplicate `_x`/`_y` columns. The merge is now idempotent.
- **The analysis code** now writes both files instead of the old one.

### 4. Degenerate decision-rule legs

- **The problem:** the Dec 2020 December-rule ratio is **0.00**. Every 2020 dot sat at the floor, so the observed SD is 0. No ratio can be below 0, which makes "T2c below every 2012-2020 December ratio" **impossible**. Three consequences:
  - **H2's kill leg** "T2c below every 2012-2020 ratio" can never fire.
  - **H1's kill leg** "T2c inside the 2012-2020 range" fires for any 2026 ratio from 0.00 up to 3.94, so it is close to automatic.
  - **Step 3 of the decision rule** needed T2c below every past ratio, so **H1 could never have been the verdict** under the pre-registered rule. This is a design flaw, disclosed here; the rule is not rewritten.
- **The verdict does not depend on these legs:**
  - **H0 is decided at step 1:** no T1a or T1b BH p is below 0.10, and T1h does not reject.
  - **The H1 kill stands separately on T1b** (v5: it no longer does, see [the H1 recheck](#h1-recheck-could-the-test-have-seen-a-squeeze-added-25-dec-2026-post-hoc))**:** the rate/core ratio is at the **36th percentile** (rank 6 of 15), not at or below the 2/15 compression threshold.
- **A better rule** would have compared T2c with the non-zero-bound Decembers only. That is noted for future studies and not applied here.

### 5. POST-HOC trimmed-dissenter sensitivity (one rule only)

- **Motivation:** the 2026 SD is driven by a single dissenting dot at 3.625. This check was requested in review after the results were seen, so it is **post-hoc and selection-prone by construction**.
- **Rule:** in every December 2012-2026, drop the **single** year-ahead dot farthest from that meeting's median, then recompute the rate SD, the rate/core ratio (untrimmed core SD) and the T1h-style regression. **Only this one rule was run.**
- **Code:** the reference script, written by the research desk (not by the reviewer), is pasted into `scripts/trim_sensitivity.py` (only file paths changed), output `outputs/post_hoc_trim_sensitivity.csv`. An independent re-implementation is in `scripts/trim_check.py`, output `outputs/post_hoc_trim_check.json`.
- **Result:** both reproduce the research desk's figures exactly.

| Measure | Untrimmed (study) | Trimmed (post-hoc) |
|---|---|---|
| Dec 2026 rate SD | 0.29 (rank 8 of 15) | **0.129** (rank **4 of 15**) |
| Rate/core ratio rank | 6 of 15 | **3 of 15** (rank p 0.20) |
| T1h-style regression, 2026 predicted vs actual | 0.295 vs 0.291 | **0.245 vs 0.129** |
| 90% prediction interval | 0.09 to 0.50 | 0.03 to 0.46 (t -0.99, two-sided p 0.34) |

- **Reading:** without the lone dissenter, 2026 moves toward the tight end (rank 3 of 15 on the ratio) but stays above the pre-registered 2/15 threshold, and inside the regression's prediction interval. It is consistent with the low-power reading: mild compression is plausible and not detectable here.
- **It changes no verdict** and is not in the BH family.
- **Tie disclosure:** in Dec 2023 two dots are equally far from the median. The reference script drops the first (trimmed SD 0.335; the other choice gives 0.312). Either way, 2023 stays above 2026's trimmed SD, so no rank changes.

### 6. Timing disclosure

- **The commits:**
  - gates **6cb336a** at 14:11:24Z;
  - pre-registration **96e1052** at 14:13:37Z (**2 minutes** later);
  - results **86d428c** at 14:23:17Z (**10 minutes** after the pre-registration).
- **Commit order cannot prove** that outcomes were not computed before the pre-registration was written. It shows only the order in which files were committed.
- **The Dec 2026 dot counts** (8 at 4.875, 9 at 4.625, 1 at 3.625) were known when the study prompt was written. The Dec 2026 histogram counts were printed while building the parser, before the pre-registration; this was disclosed in its section 2.

### 7. H4 strategic signalling (pre-registered, not run)

`PREREGISTRATION_H4.md` pre-registers a strategic-signalling test on the 2021 compilations. Participants would push dots away from the median in the direction their forecasts point. H4 is **not run** in this PR.

**Added in v4, before H4 is run:** H4 has the same gap as T3. Its signal is the rule-implied dot minus the previous median, with a fixed effect for each SEP, so the median is absorbed there too. As written it cannot show dots being pushed away *from the median*. The pre-registration is frozen and is not edited; H4 needs a new one before the 2021 data is used.

### 8. Pending resolution

**DH-C5 (research desk call):** when the Dec 2021 compilation is released, the 2021 T2 excess tightness ratio, computed on the December rule, is at or above 1.

- **Which rule scores:** the December rule. It gives **7 of 9** Decembers (2012-2020) at or above 1. The all-SEP rule gives **6 of 9**; the two differ on Dec 2012 (1.005 vs 0.737).
- **When it resolves:** when the Dec 2021 SEP compilation is published (about Jan 2027).

That release also feeds the T2 extension. T3 and H4 need new pre-registrations first (v4).

## H1 recheck: could the test have seen a squeeze? (added 25 Dec 2026; post-hoc)

**H1 moves from KILLED to INCONCLUSIVE.** T1b asks whether the 2026 rate/core ratio is among the two lowest of 15 Decembers. The audit asked how often that bar would catch a real squeeze. The numbers were reproduced from `outputs/t4_spf.csv` with `run/h1_power_check.py` (output `outputs/posthoc_h1_power.json`).

Each past December was squeezed in turn and ranked against the others. Dec 2020 is left out because its ratio is already 0.

| If the dots were | T1b would have caught it in | Chance of finding it |
|---|---|---|
| 30% tighter than normal | 2 of 13 Decembers | **15%** |
| 50% tighter | 5 of 13 | 38% |
| 70% tighter | 8 of 13 | 62% |

- **Even a 70% squeeze would be missed about four times in ten.** Failing this test says little.
- **The rule could not have returned H1 in any case,** as v2 already disclosed.
- **Where 2026 sits:** 5 of 14 past Decembers are at or below it. The 90% range for that share is 19% to 58%.
- **What does not change:** no test number, H0 (not rejected, low power), H2 (not reached), H3 (KILLED in v5; INCONCLUSIVE from v6). The per-test labels in the T1 and T2 tables are the pre-registered rule's own and are left as they were.
- **The 30% mark was chosen after the result was known.**

Kill basis: fw-2026-12-dot-herding-h1-compression | smallest effect that matters 30% tighter than normal | 90% range 19% to 58% of past Decembers at or below 2026 | chance of finding it 15%

The line above does not support a kill, which is why the verdict is inconclusive.

## H3 recheck: what does the range rule out? (added 25 Dec 2026; post-hoc)

**H3 moves from KILLED to INCONCLUSIVE.** H3 says private forecasters show the same squeeze as the Fed. The Fed's 2026 ratio is **0.75** of its usual level, so "the same squeeze" is 0.75 of the forecasters' own usual ratio. Each range resamples the **27** forecasters of 2026 (`run/spf_range_check.py`, `outputs/posthoc_h3_range.json`).

| How spread is measured | 2026 ratio | 90% range | The same squeeze | Ruled out? |
|---|---|---|---|---|
| Standard deviation (as tested) | 1.56 | 1.11 to 2.24 | 0.93 | **Yes** |
| Mean distance from the median | 1.64 | 1.08 to 2.54 | 1.00 | **Yes** |
| Standard deviation, two highest and two lowest dropped | 1.78 | 1.00 to 3.03 | 1.08 | **No** |
| Interquartile range | 2.28 | 0.81 to 4.17 | 1.08 | **No** |
| Median distance from the median | 2.59 | 0.65 to 4.51 | 1.06 | **No** |

- **Why it is not a kill:** the answer depends on how much weight a few far-out forecasts get, and 27 forecasters are too few to settle it.
- **What still points against H3:** every measure puts 2026 **above** its usual level, not below it.
- **It matters little either way.** The Fed squeeze that H3 would explain is itself unproven (H1 is inconclusive).
- **The mark was chosen after the result was known.**

Kill basis: fw-2026-12-dot-herding-h3-common-information | smallest effect that matters the same squeeze as the Fed (ratio 0.93) | 90% range 1.11 to 2.24 with the standard deviation, 0.81 to 4.17 with the interquartile range | chance of finding it 29%

The line above does not support a kill, which is why the verdict is inconclusive.
