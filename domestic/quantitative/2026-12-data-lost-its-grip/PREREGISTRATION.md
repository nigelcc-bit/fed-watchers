# Pre-registration: Has data lost its grip on Fed pricing?

Written 2026-12-14 and committed **before** any outcome is computed: no sensitivity b_i, g or d, no asymmetry, no speech ratio and no rolling sensitivity has been estimated. The deadline for this commit is PPI at 08:30 ET on Tue 15 Dec 2026.

## 0. Disclosure: what was seen before this file

- **The pack README** (rebuilt 14 Dec 2026 from Investing.com) and `coverage.csv`. The pending rows: PPI m/m -0.2% and core PPI m/m 0.2% on 2026-12-15; retail sales m/m 0.0% and core retail sales m/m -0.1% on 2026-12-16.
- **The 10 Dec 2026 CPI rows** (core CPI m/m actual 0.2 vs consensus 0.2, a zero surprise), printed while checking the pending rows.
- **Build counts** in `outputs/build_log.json`: release counts, placeholder rows, ZLB days, POST day counts by cycle, commitment event counts, speech counts. The 9 Dec 2026 2y change (**-5bp**) was computed to decide whether 9 Dec is a hawkish day (it is not; the 9 Dec **hike** is an event).
- **The trailing-36 sd** of each live-test series (`data/live_test_sd.csv`), to size the scenario table.
- **Earlier repo work** on related questions: the data-surprise map in `2026-12-hike-and-equities` (per-release 2y sensitivities, current vs prior 36 months) was seen. Its results inform priors but are not re-used as inputs.
- **Not computed:** no regression of d2y on any z, no split by POST, no speech-day statistic.

## 1. Gates (all passed 2026-12-14)

- **PR #17** ("catch: PPI and retail sales consensus for 15-16 Dec; register PPIFIS"): **open, not merged.** Not merged by this study. This study reads the pack directly.
- **Pack present:** `data/raw/factset_consensus_ice_crwv/2_consensus_vs_actual/ALL_consensus_vs_actual_long.csv` (gitignored, rebuilt 14 Dec 2026). The 1 Dec files were kept in a local backup folder beside it.
- **Pending rows present:** as listed in section 0.
- **Licensing rule:** the raw pack and any column named actual, consensus, forecast, actual_raw or forecast_raw are never committed. Committed event-level files contain only dates, indicator names, standardised surprises (z) and market moves.

## 2. Question, mechanism, null

- **Question:** after the Fed commits to a hawkish path (a hike, or a hawkish FOMC day), does the 2-year yield respond less to macro data surprises, and does soft data in particular stop buying relief?
- **Mechanism:** if the market believes the reaction function now runs through the dots and Fed communication rather than incoming data, the mapping from surprise to expected path flattens. Soft data would be discounted most, because the Committee has signalled it will look through it.
- **Null:** release-day 2y sensitivity is the same inside and outside post-commitment windows, and symmetric.

## 3. Data (built by `run/build.py`; all point in time)

- **Surprises:** surprise = actual minus consensus. z = surprise / sd of the **previous 36 releases only** (current release excluded; at least 24 required; sample sd, ddof 1). The pack's `surprise_z_fullsample` is not used (look-ahead). The pack's `surprise_z_rolling36` was checked against this trailing version and **matches to within 1e-14** on every primary and headline series, so the two are interchangeable; this study uses its own.
- **Sign:** positive z = hawkish. Unemployment_Rate is flipped.
- **Primary indicators (6):** Core_CPI_MoM, Nonfarm_Payrolls, Unemployment_Rate, Core_Retail_Sales_MoM, Core_PPI_MoM, ISM_Manufacturing_PMI. Robustness only: CPI_MoM, Retail_Sales_MoM, PPI_MoM (headline swapped in for core).
- **Sample:** releases with a consensus, 2008-03 to 2026-12-10.
- **Placeholder rows** (release on day 1 at 04:00 or 05:00 ET) are dropped: **267** in the pack, **0** of them in the primary or headline sample with both actual and consensus (most are retail control, JOLTS, PPI y/y and core PCE).
- **Yields:** FRED DGS2 (primary) and DGS10 (robustness), refreshed at build (last value 2026-12-10). d2y = close on the release day minus close on the prior business day, in bp. Two release days have no DGS2 close (2017-04-14 and 2020-04-10, Good Friday payrolls) and are dropped.
- **Day level:** one row per business day, one z column per indicator (0 when it did not release). A **primary release day** has at least one primary release.
- **ZLB:** days with the fed funds target upper bound (DFEDTAR before 2008-12-16, DFEDTARU after) at or below 0.25% are excluded: **438** primary release days excluded, **487** kept.
- **Commitment events:**
  - target hikes from DFEDTARU increases through 2026-12-10, dated to the FOMC decision day when the change takes effect the next day (22 hikes, including the 9 Dec 2026 hike);
  - hawkish FOMC days: scheduled FOMC days with d2y >= +5bp, from `2026-12-hiking-into-supply/outputs/h4_events_hawk.csv` (41 days, 1994 to Oct 2026). 9 Dec 2026 had d2y = -5bp, so it is not a hawkish day.
- **POST window (primary):** a day is in POST if it is 1 to 42 calendar days after any commitment event. Robustness windows: 21 and 63 days.
- **Cycles:** each POST day takes the cycle of the most recent event in its window: **2015-18** (events Dec 2015 to Jan 2019), **2022-23** (Mar 2022 to Aug 2023), **2026**; any other event is a hawkish-day-only episode labelled **hawk-YYYY** by its year.
  - Non-ZLB POST primary release days (42-day window): **2022-23: 78; 2015-18: 49; 2026: 23; hawk-2025: 11; hawk-2019: 5; hawk-2024: 5.** Total **171**. hawk-2019 and hawk-2024 have **fewer than 10** POST release days.
- **Speeches (H3):** Board speeches and testimony from `federalreserve.gov/json/ne-speeches.json` and `ne-testimony.json` (2006-2026, fetched 14 Dec 2026), kept for Chair, Chairman, Vice Chair (including for Supervision) and Governors. A speech dated at or after 16:00 ET is assigned to the next business day. Reserve Bank presidents are not in these files.
- **Vol-scaled d2y:** d2y divided by the sd of daily d2y over the prior 60 business days (excluding the day itself).

## 4. Hypotheses (verbatim from the study brief)

### Step A: expected move
Estimate the normal-times sensitivities b_i by regressing d2y on the 6 z columns using **non-POST, non-ZLB days only**. Build E_t = sum of b_i z_i for every day (the move the market "should" make in normal times).

- Implementation: the Step A regression uses non-POST, non-ZLB **primary release days** (days with no primary release carry E = 0 and are not in H1 or H2).

### H1 Dampening
d2y = a + g E + d (E x POST). **Claim d < 0** (sensitivity is lower after commitment). One-sided.
- H1a pooled (primary).
- H1b Core CPI only and H1c payrolls only: same model with that indicator's z in place of E.

- Implementation: H1a runs on all non-ZLB primary release days. H1b runs on non-ZLB Core CPI release days, H1c on non-ZLB payroll release days.

### H2 Asymmetry (soft data stops buying relief)
Split E into E+ (hawkish, E > 0) and E- (dovish, E < 0). Estimate gamma+ and gamma- separately inside POST and outside POST. **Claim:** (gamma+ minus gamma-) in POST is larger than in normal times, i.e. dovish surprises are discounted more after commitment. One-sided difference-in-differences.

- Implementation: d2y = a + gp E+ + gm E- + dp (E+ x POST) + dm (E- x POST), with E+ = max(E, 0) and E- = min(E, 0). The test statistic is dp - dm (HAC Wald, one-sided, claim > 0).

### H3 Speakers vs data (run only if data is reachable)
Get the dates of speeches and testimony by the Chair, Vice Chair and Governors from federalreserve.gov (newsevents/speeches and testimony). If blocked, log H3 as NOT TESTED (it does not count as a trial) and move on.
**Claim:** in POST, mean |d2y| on speech days with no primary release, divided by mean |d2y| on primary-release days, is higher than the same ratio outside POST. Bootstrap the ratio difference (block bootstrap by month).

- **Data reachable: yes** (section 3), so H3 runs and counts as a trial.
- Implementation: non-ZLB business days, 2008-03 to 2026-12-10. Block bootstrap by calendar month, 5,000 draws, seed 7. One-sided p = share of bootstrap draws of (ratio POST minus ratio non-POST) at or below 0.

### H4 Where we are now (descriptive, no verdict)
- Rolling sensitivity: g estimated over the trailing 24 primary-release days, plotted 2008 to now, with today's percentile.
- Residuals d2y minus g E for 4 Dec 2026 (payrolls) and 10 Dec 2026 (CPI): were they unusual (percentile of the absolute residual)?

- Implementation: rolling g = slope of d2y on E (b_i from Step A) over the trailing 24 non-ZLB primary release days. The residual uses the full-sample H1a g, plus a; the percentile is within all non-ZLB primary release days.

## 5. Inference

- OLS with Newey-West HAC (lag 4) and the tail-audit Student-t EM fit (helpers in `2026-12-hike-and-equities/run/common.py`) on every H1 and H2 regression. Report whether sign or significance flips.
- Report POST release days by cycle; flag any cycle with fewer than 10 (hawk-2019 and hawk-2024 already do).
- **Leave-one-cycle-out:** re-estimate H1a and H2, dropping each cycle label in turn (the dropped cycle's POST days are removed from the sample). Report the sign each time. b_i are held at the Step A values.
- **Small samples (H2):** count POST dovish surprises (E < -0.5 x sd of E, sd over all non-ZLB primary release days) where d2y fell by less than half of g E (that is, d2y > 0.5 g E, using the H1a g), vs the same count outside POST. Beta(1,1) posteriors per small-sample-truth, with P(POST rate > normal rate) by Monte Carlo (seed 7).
- **Robustness (logged in the ledger, not in the BH family):**
  - DGS10 instead of DGS2;
  - vol-scaled d2y;
  - POST windows of 21 and 63 days;
  - ZLB days included, with E x ZLB and E x POST terms;
  - headline CPI, retail sales and PPI in place of core (Step A re-estimated).
- **BH family (q = 0.10): 5 tests.** H1a, H1b, H1c, H2 and H3 (H3 is reachable).

## 6. Verdict rules

- **HOLDS:** right sign, one-sided p < 0.05, survives BH, same sign under the t-fit, and same sign in every leave-one-cycle-out run.
- **WEAK:** right sign but fails one of those.
- **KILLED:** wrong sign under OLS, or sign flips under the t-fit.
- **INCONCLUSIVE:** fewer than 30 POST release days in the test, or data gate failed.
- **Confidence** is capped at 75% for anything resting on fewer than three cycles.
- For H3 (no t-fit or leave-one-cycle-out), HOLDS needs the right sign, one-sided p < 0.05 and surviving BH.

## 7. Live test (formula and scoring fixed here; numbers filled by `run/analysis.py`)

**Releases**
- **Tue 15 Dec 2026, 08:30 ET:** PPI m/m (consensus **-0.2%**), core PPI m/m (consensus **0.2%**).
- **Wed 16 Dec 2026, 08:30 ET:** retail sales m/m (**0.0%**), core retail sales m/m (**-0.1%**).

**Scenario sizes (trailing-36 sd, in native units, fixed now)**

| Release | Consensus | 1 sd | Actual at -1 sd | Actual at 0 | Actual at +1 sd |
|---|---|---|---|---|---|
| Core PPI m/m (primary) | 0.2% | 0.32pp | -0.1% | 0.2% | 0.5% |
| PPI m/m (headline, robustness) | -0.2% | 0.37pp | -0.6% | -0.2% | 0.2% |
| Core retail sales m/m (primary) | -0.1% | 0.34pp | -0.4% | -0.1% | 0.2% |
| Retail sales m/m (headline, robustness) | 0.0% | 0.34pp | -0.3% | 0.0% | 0.3% |

Actuals are rounded to one decimal, as published. The z of the realised print will use the exact sd.

**Predictions:** for each day, E = b_i z (core PPI on 15 Dec, core retail sales on 16 Dec), using Step A b_i. Normal prediction = g E; POST prediction = (g + d) E, with g and d from H1a. Both days fall in POST (6 and 7 days after the 9 Dec hike). The headline rows use the headline robustness model. `run/analysis.py` writes the filled table at z = -1, 0, +1 to RESULT.md and `outputs/live_test_predictions.csv`. **That run will be committed before 08:30 ET on 15 Dec**, and the git timestamp is the proof.

**Scoring rule (fixed now)**
- After each release, the realised d2y is scored as closer to POST or to normal (absolute error).
- If the surprise is dovish (E < 0) and d2y falls by less than half of the normal-times prediction, count one point for H2.
- **Weak test, stated in advance:** core PPI and retail sales have small b_i in past work, so these two days are a weak test. They are scored, not used to change any verdict.
- Daily closes include all other news on the day (on 16 Dec, other releases may also print). A score is recorded as "contaminated" if another primary release lands the same day.

`RESULT.md` will carry a `## Live test scored` placeholder. Scoring happens only after FRED publishes DGS2 for 15 and 16 Dec.

## 8. Pre-registered limitations

- **Investing.com consensus is not the Bloomberg median.**
- **Daily closes include other news on the day,** which biases sensitivities toward zero in both regimes.
- **Only three hiking cycles outside the ZLB** (2015-18, 2022-23, 2026), plus short hawkish-day episodes.
- **POST windows overlap** with FOMC meetings and Fed speeches, so POST also proxies "more Fed communication", which is part of the mechanism, not separable here except through H3.
- **The FOMC panel's hawkish-day threshold uses the same 2y series** as the outcome; POST days are always after, never on, the event day.
