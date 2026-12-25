Version: v2, 2026-12-25

# Result: Has data lost its grip on Fed pricing?

Run 2026-12-14. Pre-registration: [PREREGISTRATION.md](PREREGISTRATION.md), committed and pushed at **2026-12-14 05:11:55 UTC** (commit 1ed0326), before any outcome was computed. Charts: [CHARTS.md](CHARTS.md). Every test: [outputs/ledger.csv](outputs/ledger.csv). Code: `run/build.py`, `run/analysis.py`, `run/charts.py`.

**What v2 changes** (v1 is frozen at [versions/v1/RESULT.md](versions/v1/RESULT.md); reasons in [REVISIONS.md](REVISIONS.md) and [the last section](#recheck-of-the-killed-results-added-25-dec-2026-post-hoc)):
- **H3 speakers: KILLED -> INCONCLUSIVE.** Its data mixed 2008 speech days with no 2008 release days.
- **H1a and H2 stay KILLED, with narrower claims.** H1a rules out the response halving, not a smaller drop. H2 rules out soft data having no effect, not a weaker effect.

## Conclusion

**No. After the Fed commits to a hawkish path, the 2-year yield reacts at least as much to data surprises as in normal times, and dovish data still buys relief.**

- **H1a dampening is KILLED.** Sensitivity in post-commitment windows rises rather than falls: d = **+0.47** (HAC se 0.34) against a claim of d < 0. The t-fit agrees on the sign (+0.24). (v2: this rules out the response halving, not a smaller drop.)
- **H2 asymmetry is KILLED.** Dovish surprises move the 2y slightly *more* in POST (1.53bp per bp of expected move vs 1.10 in normal times). The difference-in-differences is **+0.05** (se 0.57), and the t-fit flips its sign. (v2: soft data still pulls the 2y down; whether it pulls less than before is not settled.)
- **H3 speakers vs data is INCONCLUSIVE (v2; v1 said KILLED).** v1 reported less weight on speech days in POST (ratio 0.78 vs 0.91, gap **-0.13**), but that comparison included 2008 speech days and no 2008 release days. From 2016 on the gap is **-0.05**, with a 90% range of -0.20 to +0.10.
- **Payrolls (H1c) is the only test with the right sign,** d = **-0.52**, and it is far from significant (one-sided p 0.35). WEAK.
- **None of the 5 tests survives BH** (every BH-adjusted p is 0.91).
- **Where we are now (H4):** the rolling sensitivity is **0.92**, the **50th percentile** of its post-2015 history. Data has its normal grip today.

**Strongest rival:** in 2022-23 every sensitivity was several times its normal size (see chart 1), so POST windows, which cluster in 2022-23, carry big data reactions. Dropping 2022-23 brings d to **-0.03**: no dampening, but no amplification either. The "after commitment" effect here is mostly "during the 2022-23 inflation scare".

**Would change if:** the 15 and 16 Dec prints (PPI, retail sales) and the next payrolls and CPI move the 2y by much less than normal sensitivity implies. The PPI and retail sales days are a weak test by design (see live test).

**Next step:** score the live test once FRED publishes DGS2 for 15-16 Dec; add payrolls (9 Jan 2027, to verify) and CPI to the scoring.

**Data flags**
- **Investing.com consensus is not the Bloomberg median.**
- **Daily closes include other news on the day,** which biases sensitivities toward zero in both regimes.
- **Only three hiking cycles outside the ZLB** (2015-18, 2022-23, 2026), plus short hawkish-day episodes in 2019, 2024 and 2025.
- **The effective sample starts 2016-01-04.** The trailing-36 z needs 24 earlier consensus surprises, so the first z values arrive in 2010. All 2010-2015 release days are at the ZLB and are excluded. The 2008 non-ZLB months have no z.
- **POST overlaps with Fed communication,** so POST measures "more Fed talk" as well as "after commitment".
- **9 Dec 2026** was a hike (an event) but not a hawkish day: the 2y fell 5bp.

## Gates

- **PR #17** (PPI and retail sales consensus, PPIFIS registry): **open, not merged.** This study did not merge it.
- **Pack:** present, rebuilt 14 Dec 2026, unzipped into the gitignored folder. The 1 Dec files are kept in a local backup folder.
- **Pending rows:** PPI m/m **-0.2%** and core PPI m/m **0.2%** (15 Dec); retail sales m/m **0.0%** and core retail sales m/m **-0.1%** (16 Dec).
- **Placeholder rows** (day 1 at 04:00 or 05:00 ET): **267** in the pack, **0** in the study sample.
- **Pack z check:** the pack's `surprise_z_rolling36` equals this study's trailing-36 z to within 1e-14 on all 9 series.
- **ZLB:** **438** primary release days excluded, **487** kept.
- **Yields:** DGS2 and DGS10 refreshed from FRED at build (last value 2026-12-10). Two Good Friday payroll days have no DGS2 and are dropped.

## Step A: normal-times sensitivities

Non-POST, non-ZLB primary release days (n = 316, R-squared 0.12). bp of 2y per 1-sd surprise:

| Indicator | b_i | HAC se |
|---|---|---|
| Core CPI m/m | **3.08** | 0.85 |
| Nonfarm payrolls | **3.00** | 0.87 |
| ISM manufacturing | 2.49 | 0.67 |
| Unemployment rate (sign flipped) | 1.89 | 1.30 |
| Core PPI m/m | 1.13 | 0.65 |
| Core retail sales m/m | 0.60 | 0.38 |

## POST release days by cycle (42-day window, non-ZLB)

| Cycle | POST primary release days |
|---|---|
| 2022-23 | 78 |
| 2015-18 | 49 |
| 2026 | 23 |
| hawk-2025 | 11 |
| hawk-2019 | **5** (fewer than 10) |
| hawk-2024 | **5** (fewer than 10) |
| **Total** | **171** |

## H1 Dampening

```
VERDICT: KILLED, narrowed in v2 to "does not halve" | confidence 70%
Claim: After a hike or hawkish FOMC day, the 2y responds less to data surprises (d < 0 in d2y = a + g E + d E x POST).
Method: OLS-HAC (lag 4) and Student-t EM fit; one-sided; leave-one-cycle-out.
Data: 487 non-ZLB primary release days 2016-2026, 171 in POST | Trials counted: 3 in BH family (H1a, H1b, H1c)
```

| Test | n (POST) | g | **d** | HAC se | One-sided p | t-fit d | BH p | Verdict |
|---|---|---|---|---|---|---|---|---|
| H1a pooled E | 487 (171) | 1.00 | **+0.47** | 0.34 | 0.91 | +0.24 | 0.91 | **KILLED** (wrong sign) |
| H1b core CPI z | 105 (35) | 3.21 | **+2.64** | 2.21 | 0.88 | +0.92 | 0.91 | **KILLED** (wrong sign) |
| H1c payrolls z | 107 (39) | 2.73 | **-0.52** | 1.39 | 0.35 | -0.65 | 0.91 | **WEAK** (right sign, not significant, flips when 2015-18 is dropped) |

- **Tails:** nu about 3.1, LR vs Gaussian 61.8 (critical value 2.71), Hill alpha 2.9 to 3.5. The lowest-weight days are 2023-03-10 and 2023-03-15 (SVB), 2023-12-13 (PPI on an FOMC day), 2024-08-02 (a weak payrolls report) and 2022-06-15 (retail sales on the 75bp hike day). Same sign in both fits.
- **Leave-one-cycle-out, H1a d:** dropping 2015-18 **+1.02**; 2022-23 **-0.03**; 2026 +0.75; hawk-2019 +0.53; hawk-2024 +0.40; hawk-2025 +0.37. Only the 2022-23 cut turns the sign, and only to about zero.
- **Robustness (H1a d, none negative):** DGS10 +0.35; vol-scaled d2y +0.08; 21-day window +0.31; 63-day window +0.23; ZLB days included +0.55; headline CPI, retail sales and PPI +0.52.
- **Confidence 70%:** the sign is consistent across fits and cuts, but the test rests on three cycles plus short episodes.

## H2 Asymmetry

```
VERDICT: KILLED, narrowed in v2 to "soft data does not stop working" | confidence 70%
Claim: Dovish surprises are discounted more after commitment: (gamma+ minus gamma-) in POST exceeds normal times.
Method: d2y on E+, E-, E+ x POST, E- x POST; one-sided Wald on dp - dm; OLS-HAC and t-fit; beta-binomial count.
Data: 487 days, 171 in POST | Trials counted: 1 in BH family
```

| | gamma+ (hawkish) | gamma- (dovish) |
|---|---|---|
| Normal | 0.91 | 1.10 |
| POST | 1.39 | **1.53** |

- **Difference-in-differences: +0.05** (HAC se 0.57, one-sided p 0.47, BH p 0.91). **The t-fit gives -0.05: the sign flips.** KILLED.
- **Dovish surprises buy more relief in POST, not less.**
- **Small-sample count** (dovish days with E < -0.5 sd(E) = -1.12bp, where the 2y fell by less than half of g E): **19/43** in POST (posterior 44%, 90% CI 33% to 57%) vs **36/77** in normal times (47%, 37% to 56%). P(POST rate > normal) = **0.40**. No discounting.
- **Leave-one-cycle-out:** dp - dm is +0.13, +0.05, -0.06, +0.00, +0.01 and +0.22. The sign is unstable and the values are all near zero.
- **Robustness:** DGS10 -0.45; vol-scaled +0.04; 21-day -0.72; 63-day +0.07; headline +0.60. None is significant.

## H3 Speakers vs data

```
VERDICT: INCONCLUSIVE (v2, 25 Dec 2026; v1 said KILLED, confidence 65%)
Claim: In POST, Board speech days (no primary release) move the 2y more relative to release days than in normal times.
Method: ratio of mean |d2y|, speech-only days / primary release days, POST minus normal; month block bootstrap, 5,000 draws.
Data: federalreserve.gov speeches and testimony (Chair, Vice Chairs, Governors), 1,548 events; non-ZLB days Mar 2008 to Dec 2026 as run in v1 (v1 said 2016-2026, which was wrong) | Trials counted: 1 in BH family
```

**As published in v1** (includes 64 speech days from 2008 and no release day before 2016):

| | Speech-only days: mean abs d2y | Primary release days: mean abs d2y | Ratio |
|---|---|---|---|
| Normal | 4.41bp (312 days) | 4.84bp (316 days) | 0.91 |
| POST | 4.75bp (180 days) | 6.07bp (171 days) | **0.78** |

- **Difference: -0.13** (90% bootstrap CI -0.33 to +0.07; one-sided p 0.86; BH p 0.91). Wrong sign: in POST, release days gain relative weight.

**Corrected in v2, from 2016-01-04** (deviation D1; same method, same seed):

| Days used | Normal ratio | POST ratio | Gap | 90% range | One-sided p |
|---|---|---|---|---|---|
| As published, from Mar 2008 | 0.91 | 0.78 | -0.13 | -0.33 to +0.07 | 0.86 |
| **From 2016-01-04** | **0.77** | **0.73** | **-0.05** | **-0.20 to +0.10** | **0.71** |
| 2022 and 2023 only | 0.56 | 0.72 | +0.16 | -0.09 to +0.31 | 0.11 |
| From 2016 without 2022 and 2023 | 0.80 | 0.86 | +0.05 | -0.19 to +0.33 | 0.37 |

- **Why the published number was off:** 2-year moves on the 2008 speech days averaged **8.2bp**, about twice normal, so they inflated the speech side of the ratio with nothing on the release side.
- **The sign is not stable:** it is negative when the periods are pooled and positive in each one. Neither is significant.
- **Data was reachable** from federalreserve.gov's JSON feeds, so H3 counts as a trial. Reserve Bank presidents are not in these feeds.

## H4 Where we are now (descriptive)

- **Rolling sensitivity:** g over the trailing 24 primary release days is **0.92** at 2026-12-10, the **50th percentile** since 2016. In 2022-23 it peaked near 11.
- **4 Dec 2026 payrolls:** E = -2.2bp and d2y = **-7bp**, against a prediction of -1.8bp. The residual of **-5.2bp** is the **65th percentile** of absolute residuals: unremarkable. Not in POST (the last event was 16 Sep).
- **10 Dec 2026 CPI:** a zero surprise (E = 0) and **0bp** move; the residual is the **8th percentile**. In POST (1 day after the hike).

## False-discovery check (BH, q = 0.10, 5 tests)

| Test | One-sided p | BH p |
|---|---|---|
| H1a | 0.91 | 0.91 |
| H1b | 0.88 | 0.91 |
| H1c | 0.35 | 0.91 |
| H2 | 0.47 | 0.91 |
| H3 (v2, from 2016) | 0.71 (v1: 0.86) | 0.91 |

**None survives, before or after the H3 correction.** Every BH p is still 0.91. The ledger also logs the t-fits, the leave-one-cycle-out runs and the robustness runs (not in the family).

## Live test (predictions committed before 08:30 ET on 15 Dec 2026)

**Rule (from the pre-registration):** normal prediction = g E, POST prediction = (g + d) E, with E = b_i z. Both days are in POST (6 and 7 days after the 9 Dec hike). Headline rows use the headline robustness model. The intercept (about +0.4bp) is not included, as specified.

Because d came out positive, the "POST" prediction here is *larger* than the normal one. If the 2y moves less than the normal prediction, that favours the mirage, not the estimated POST model.

| Date | Release | Consensus | Actual at -1 / 0 / +1 sd | Normal g E (bp) | POST (g + d) E (bp) |
|---|---|---|---|---|---|
| 15 Dec | **Core PPI m/m** (primary) | 0.2% | -0.1% / 0.2% / 0.5% | **-1.1 / 0 / +1.1** | **-1.7 / 0 / +1.7** |
| 15 Dec | PPI m/m (headline) | -0.2% | -0.6% / -0.2% / 0.2% | -0.9 / 0 / +0.9 | -1.4 / 0 / +1.4 |
| 16 Dec | **Core retail sales m/m** (primary) | -0.1% | -0.4% / -0.1% / 0.2% | **-0.6 / 0 / +0.6** | **-0.9 / 0 / +0.9** |
| 16 Dec | Retail sales m/m (headline) | 0.0% | -0.3% / 0.0% / 0.3% | -0.8 / 0 / +0.8 | -1.3 / 0 / +1.3 |

- **At consensus** (z = 0), both predictions are 0bp.
- **Scoring:**
  - the realised d2y is scored as closer to POST or to normal (absolute error);
  - a dovish surprise (E < 0) where d2y falls by less than half of the normal prediction counts one point for H2.
- **Weak test, stated in advance:** core PPI (b 1.13) and core retail sales (b 0.60) have small sensitivities, and typical daily 2y noise is several bp. These days are scored, not used to change any verdict.
- Full table: `outputs/live_test_predictions.csv`.

## Live test scored (added 18 Dec 2026; pre-registered rule unchanged)

**Outcome: one release closer to normal sensitivity (core PPI), one closer to POST (core retail sales, by 0.09bp), headline PPI closer to normal, headline retail a tie. No dovish surprise, so H2 gets 0 points.** These are weak tests by design, as stated in advance: core PPI and core retail sales have small b_i, and on both days the 2y moved several bp against the predicted direction or far beyond it. **No verdict changes.**

**Sources and fetch**
- **2y:** FRED DGS2 (`fredgraph.csv`), fetched **2026-12-18 14:45 UTC**: 4.72 (14 Dec), 4.67 (15 Dec), 4.71 (16 Dec).
- **Prints:** Nov m/m first prints computed from the FRED seasonally adjusted index levels (PPIFES, PPIFIS, RSFSXMV, RSAFS), rounded to one decimal as published. The ALFRED vintage of 17 Dec gives the same levels.
  - BLS and Census could not be reached directly from this session (BLS is blocked at the proxy; Census is not on the allowlist).
  - The two primary prints match Investing.com's release history (core PPI **0.4%** vs 0.2%; core retail sales **0.0%** vs -0.1%), read via Firecrawl on 18 Dec.
- **Consensus:** the pending rows in the 14 Dec pack, as written into PREREGISTRATION.md section 7.
- **Script:** `run/score_live_test.py`, output `outputs/live_test_scored.json`.

| Date | Release | Print vs consensus | z (trailing-36 sd) | Normal g E | POST (g + d) E | **Actual d2y** | Abs error normal / POST | Closer to | H2 point |
|---|---|---|---|---|---|---|---|---|---|
| 15 Dec | **Core PPI m/m** (primary) | **0.4%** vs 0.2% | **+0.62** (sd 0.32) | +0.70bp | +1.03bp | **-5bp** | 5.70 / 6.03 | **Normal** | 0 (hawkish) |
| 15 Dec | PPI m/m (headline) | -0.1% vs -0.2% | +0.27 (sd 0.37) | +0.24bp | +0.37bp | -5bp | 5.24 / 5.37 | Normal | 0 (hawkish) |
| 16 Dec | **Core retail sales m/m** (primary) | **0.0%** vs -0.1% | **+0.29** (sd 0.34) | +0.17bp | +0.26bp | **+4bp** | 3.83 / 3.74 | **POST** | 0 (hawkish) |
| 16 Dec | Retail sales m/m (headline) | 0.0% vs 0.0% | 0.00 | 0bp | 0bp | +4bp | 4.00 / 4.00 | Tie | 0 (no surprise) |

**Read**
- **Both "closer to" calls are decided by fractions of a bp, against errors of 4 to 6bp.**
  - On 15 Dec the 2y fell **5bp** on a hawkish core PPI beat. Something other than PPI drove the day.
  - On 16 Dec the 2y rose **4bp** on an in-line to slightly firm retail report.
  - Neither day says anything about sensitivity.
- **Contamination check:** no other primary release (core CPI, payrolls, unemployment, ISM manufacturing) printed on 15 or 16 Dec.
- **This is exactly the weak test the pre-registration warned about.** The scores are recorded; H1a, H1b, H2 and H3 stay KILLED and H1c stays WEAK. (v2: H3 is now INCONCLUSIVE, for a reason unrelated to this test.)

## Skills and routes

All four skills were run through the Skill tool:
- `data-surprise-map`: the trailing-36 standardisation and per-release sensitivities (Step A);
- `tail-audit`: every H1 and H2 regression, through the hike-and-equities helpers. OLS p-values use the pre-registered lag 4; the helper's own lag rule is not used for inference;
- `small-sample-truth`: the H2 count;
- `chart-pack`: the four exhibits.

## Recheck of the killed results (added 25 Dec 2026; post-hoc)

**A killed result should say what it rules out.** The numbers below come from `run/check_kill_basis.py` (output `outputs/posthoc_kill_basis.json`), which reads the study's own files. The smallest effects that matter were chosen after the results were known.

**H1a, "the 2y responds less to data after a hike": rules out halving, not a smaller drop.**

| Version of the test | Change in response | 90% range | Half of the normal response | Halving ruled out? |
|---|---|---|---|---|
| As pre-registered | +0.47 | -0.10 to +1.03 | -0.50 | Yes |
| Letting 2022-23 have its own normal response | +0.14 | -0.35 to +0.62 | -0.43 | Yes |
| Dropping the 2022-23 after-hike days | -0.03 | -0.53 to +0.48 | -0.50 | **Just missed** |

- The test would have found a true halving only **42%** of the time. The range does the work here, not the test's power.

**H2, "soft data stops pulling the 2y down": rules out "stops", not "weakens".**
- After a hike, the 2y moves **1.53**bp per bp of expected move on soft data, with a 90% range of **0.89 to 2.17**. Without 2022-23 it is **1.09** (**0.51 to 1.67**). Both ranges exclude zero.
- The pre-registered test compares soft with firm data. It would have found a halving of the pull **25%** of the time, so it cannot say whether the pull weakens.

**H3, "speeches matter more relative to data": not settled.**
- **The fault:** the pre-registered window starts in March 2008, and no usable release day exists before 2016 because the surprise measure needs 24 earlier releases and 2010 to 2015 is at the zero bound. The panel therefore held **64** speech days from 2008 (**46** in the normal group, **18** in the after-hike group) and **0** release days.
- **Chance of finding it:** a gain of 0.10 in the ratio, about an eighth, would have been found **30%** of the time.
- **H1a, H1b, H1c, H2 and H4 do not use any day before 2016-01-04.** One H1 robustness row does, by design: "ZLB days included" uses 438 zero-bound release days, 321 of them before 2016. The trailing-36 surprise measure also uses earlier releases to set its scale.

Kill basis: fw-2026-12-data-lost-its-grip-h1-dampening | smallest effect that matters -0.50 (the response halves) | 90% range -0.10 to +1.03 | chance of finding it 42%

Kill basis: fw-2026-12-data-lost-its-grip-h2-asymmetry | smallest effect that matters 0 response to soft data ("stops") | 90% range 0.89 to 2.17 | chance of finding it n/a, the range excludes it

Kill basis: fw-2026-12-data-lost-its-grip-h3-speakers | smallest effect that matters +0.10 | 90% range -0.20 to +0.10 | chance of finding it 30%

The H3 line does not support a kill, which is why that verdict is inconclusive. Its range stops at +0.10, right at the mark, so it does not clearly rule out the effect either.
