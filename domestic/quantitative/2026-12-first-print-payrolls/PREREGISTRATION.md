# Pre-registration: How much is a first payroll print worth?

Written 2026-12-06 and committed **before** any P1-P7 outcome is computed, three days before the 9 Dec 2026 FOMC. Related study: `domestic/quantitative/2026-12-hike-and-equities/` (its consensus pack, surprise map and `surprise_log.csv` are inputs).

## 0. Disclosure: what was seen before this file

- **The prompt's description of the November report (4 Dec 2026):** payrolls -6k vs ~90k expected, unemployment 4.0% vs 4.1%, labour force -178k, participation 61.8%, Sep+Oct revised down 78k, wages 3.0% y/y.
- **The last row of each FRED series fetched on 6 Dec** (printed while checking the fetch): UNRATE 4.0, CE16OV 163,637, CLF16OV 170,505, CIVPART 61.8, PAYEMS 159,209, CES0500000003 38.10, ICSA 181,000 (28 Nov), and the November flows LNS17900000 (unemployed to not in labour force) 1,607, LNS17100000 (unemployed to employed) 1,484, LNS17400000 (employed to unemployed) 1,170. Also that UNRATE and CE16OV are missing for Oct 2025 (shutdown).
- **The hike-and-equities results,** including the current-window joint fit of the 2y move on payroll and unemployment z (n = 35, b_nfp +3.99bp, b_ur -5.92bp) and the full data-surprise map.
- **Not seen:** the user pack `payroll_revisions_q5_pack.zip`. It was not in the session uploads on 6 Dec, so no CES revision, birth-death, collection-rate, Philly vintage or Dallas Fed file has been opened. Its numbers quoted in the prompt (BLS post-2003 means 7 / 0 / 7, mean absolute 33 / 34 / 51, Dallas Fed -3k and ~30k, benchmark -861k, birth-death over-forecast 117k) are known only from the prompt.
- **Not computed:** no revision statistic, no release-day 2y move for P5, no breakeven regression, no episode count for P7.

Choice made with knowledge of November: the P7 "household employment flat or down" threshold is **<= +50k**. November (+22k per the prompt) qualifies under it and would not under <= 0. The <= 0 version is run as a pre-registered sensitivity and reported alongside.

## 1. Data and binding caveats

- **User pack** (gitignored, `data/raw/payroll_revisions_q5/`). Its README caveats are binding:
  - CES revisions 1979+: exclude NA rows (2003 redesign); flag A/B months (2025 shutdown) and exclude them from primary tests, include them in a sensitivity. "3rd" excludes the annual benchmark.
  - **Gate:** summary statistics must reproduce BLS post-2003 means of the 2nd-minus-1st, 3rd-minus-2nd and 3rd-minus-1st revisions (7 / 0 / 7) and mean absolute values (33 / 34 / 51) within 1k. If not, P1-P3 stop and the mismatch is reported.
  - Birth-death is NSA: compare only with NSA changes. Method breaks: 1999-2003, Mar 2020-Sep 2021, Apr-Oct 2024, Jan 2026 onward (2026 reported separately).
  - Collection rate is not response rate. Shutdown flags Sep-Nov 2025.
  - Philly RTDSM vintages read with `engine='calamine'`; mid-month vintages, so the 4 Dec 2026 report is only in the next vintage.
  - Dallas Fed breakeven: about -3k/month (Aug-Dec 2025), ~30k at constant participation (31 Mar 2026); no update since.
- **FRED (latest vintage):** UNRATE, CE16OV, CLF16OV, CIVPART, UNEMPLOY, ICSA, CES0500000003, DGS2, PAYEMS, USREC (NBER recession months), and the household flows LNS17900000, LNS17100000, LNS17400000. Household series are not point-in-time; revisions are small outside January population controls, which are excluded where levels are differenced.
- **Consensus:** hike-and-equities pack, payrolls and unemployment 2008+, Investing.com consensus vs first print, `surprise_z_rolling36`.

## 2. Verdict rules (all hypotheses)

- Labels: **HOLDS / WEAK / KILLED / INCONCLUSIVE**, per the rules below.
- **Tail-audit** (every regression in P1, P5, P6): OLS with Newey-West errors (lag floor(4(n/100)^(2/9))) vs a Student-t EM fit. A KILLED tail label on the key coefficient means the hypothesis cannot be HOLDS (becomes WEAK). A WEAK tail label downgrades HOLDS to WEAK.
- **Small-sample-truth** (P2, P3, P7): Beta(1,1) priors, 90% equal-tailed intervals, Monte Carlo P(rate A > rate B) with 200,000 draws, seed 7. Any group with N < 8 is INCONCLUSIVE.
- **Multiple testing:** every test goes in `outputs/ledger.csv`. Benjamini-Hochberg at q = 0.10 across all P1-P7 tests. For Bayesian comparisons the p-equivalent is 1 - P(A > B). A test with BH q > 0.10 cannot support HOLDS (downgrade to WEAK).
- **Confidence** on each card is a judgement, stated as a percentage, that the verdict would survive the next data point named in "Would change if".

## 3. Hypotheses and thresholds

### P1 Revisions are worse and biased down now (Q5)

- **(a) Bias.** Revision = 3rd minus 1st estimate, SA, thousands. Regress revision on a 2023-2026 dummy, sample 2004-01 to 2019-12 plus 2023-01 to latest; HAC errors.
  - HOLDS: 2023-26 mean < 0 and dummy p < 0.05.
  - WEAK: 2023-26 mean < 0, p >= 0.05.
  - KILLED: 2023-26 mean >= 0.
- **(a') Size.** Same regression on the absolute revision. Supports "worse" if dummy > 0 with p < 0.05.
- **(b) Persistence.** Sample 2004 to latest. Lag-1 coefficient of revision on its own lag (HAC), plus share of same-sign consecutive months vs chance (p+^2 + p-^2).
  - Supports if coefficient > 0, p < 0.05 and same-sign share exceeds chance by >= 5pp. Contradicts if coefficient <= 0.
- **(c) Collection.** Absolute revision on the 1st-closing collection rate, a linear trend and the NBER dummy, 1981+.
  - Supports if collection-rate coefficient < 0, p < 0.05, tail label HOLDS. Contradicts if >= 0.
- **P1 overall:** HOLDS if (a) HOLDS and (a') supports; KILLED if (a) KILLED; otherwise WEAK. (b) and (c) are reported and enter the ledger.

### P2 Negative first prints get revised up (Q5)

- **Events:** months with SA first print <= 0 and USREC = 0, 1979+ excluding NA and A/B. Outcome: 3rd estimate > 1st.
- **Comparison:** all non-recession months in the same sample.
- **Second test:** first print with `surprise_z_rolling36 <= -1` (2008+), vs all 2008+ months with a consensus.
- **Rules (each test):**
  - HOLDS: P(rate_event > rate_all) >= 0.90 and posterior mean difference >= 10pp.
  - KILLED: P <= 0.50.
  - WEAK: otherwise.
  - INCONCLUSIVE: N < 8.
- **P2 overall:** the first test decides; the second is reported. Every event is listed in `outputs/p2_events.csv`.

### P3 Birth-death manufactures negatives (Q5)

- **Sample:** months with SA first print <= 0 ("negative-print months"), outside the method-break windows and before 2026.
- **Event:** in that month, NSA preliminary net birth-death is < 0, or is below its own same-calendar-month mean of the prior three years by more than one SD of those deviations.
- **Comparison:** the same event in all other months.
- **Rules:**
  - HOLDS: P(event rate in negative-print months > other months) >= 0.90 and posterior mean event rate >= 0.5.
  - KILLED: P <= 0.50.
  - WEAK: otherwise.
  - INCONCLUSIVE: N < 8.
- **2026:** descriptive only (method break). The pack's prior evidence (cumulative birth-death +1,102k vs a -861k benchmark, i.e. over-forecasting) is stated as pointing the other way.

### P4 The first print is the weaker slack signal (Q1/Q5)

- **Forecast origin:** the release of month t.
- **Targets:**
  - (i) the 3rd-estimate average change of months t-2..t (nowcast of the true pace);
  - (ii) UNRATE(t+6) - UNRATE(t). **Target (ii) is the one the verdict rests on**, since (i) mechanically favours the first print.
- **Predictors, one at a time, each at lags 0, 1, 2:**
  - first-print payroll change (Philly first-release values);
  - household employment change (CE16OV);
  - UNRATE change;
  - 3-month change in the 4-week average of initial claims, taken at the week containing the 12th.
- **Benchmark:** trailing 3-month average of first prints.
- **Method:** univariate OLS with intercept, expanding window. Out-of-sample from 2000-01. Squared-error Diebold-Mariano test vs the benchmark with HAC variance (horizon-consistent lag). Holm correction across the 4 predictors x 3 lags within each target. 2023-26 reported separately.
- **Rules:**
  - HOLDS: on target (ii), at least one non-payroll predictor beats the benchmark (Holm-adjusted DM p < 0.10), the first-print predictor does not, and the first print's best-lag OOS RMSE is not the lowest of the four.
  - KILLED: the first-print predictor has the lowest OOS RMSE of the four on target (ii).
  - WEAK: otherwise.

### P5 Markets discount the first print (Q5)

- **Sample:** jobs-report days 2008+ with both payroll and unemployment `surprise_z_rolling36`.
- **2y change windows (DGS2, bp):** [t] = close(t) - close(t-1); [t, t+1] = close(t+1) - close(t-1); [t, t+3] = close(t+3) - close(t-1), trading days.
- **Model:** each window regressed on z_payroll and z_unemployment jointly (OLS-HAC, tail-audit).
- **Fade ratio:** r_k = b_k[t,t+3] / b_k[t] for each indicator k.
- **Bootstrap:** 2,000 event resamples (seed 7) for P(r_payroll >= r_unemployment).
- **Rules:**
  - INCONCLUSIVE: either b_k[t] has p >= 0.10 (ratio not meaningful).
  - HOLDS: r_payroll < r_unemployment, r_payroll < 0.75, bootstrap P < 0.10, and the [t, t+3] payroll tail label is not KILLED.
  - KILLED: r_payroll >= r_unemployment.
  - WEAK: otherwise.
- **Also reported:** the 2023-26 window, and excluding 2020.

### P6 Breakeven near zero (Q1)

- **Model:** rolling 24-month OLS of the monthly UNRATE change (pp) on the payroll change (thousands). Breakeven = -intercept / slope.
- **Input series:** the **3rd estimate** from the pack is primary. Until the pack is available, the current-vintage PAYEMS change is a declared substitute, and any verdict from it is labelled interim.
- **Exclusions:** months in Mar 2020-Dec 2021 and months with a missing UNRATE change (Oct-Nov 2025).
- **Latest window:** ends Nov 2026.
- **Bootstrap interval:** moving blocks of 3 months, 2,000 replicates (seed 7), 90% percentile interval. A replicate with slope >= 0 has an undefined breakeven; if more than 10% are undefined, the interval is reported as unbounded.
- **Tail-audit** on the latest window.
- **Rules:**
  - INCONCLUSIVE: slope p >= 0.10, or more than 10% undefined.
  - HOLDS: the interval contains -3k and its upper end is < 50k.
  - KILLED: the lower end is > 50k.
  - WEAK: otherwise.
- **Restatement:** the November surprise against breakeven = -6k minus the breakeven.
- **Also reported:** a 36-month window.

### P7 Exits, not hiring (Q2)

- **Decomposition of November:** the change in unemployed into labour-force and employment parts, from CLF16OV, CE16OV and UNEMPLOY.
- **Episodes:** months m from 1948 to May 2026 with:
  - UNRATE change <= -0.1pp (published rounding);
  - CLF16OV change < 0;
  - CE16OV change <= +50k.
- **Excluded months:** January (population controls), Mar 2020-Dec 2021, and Oct-Nov 2025.
- **Comparison:** all other included months with UNRATE change <= -0.1pp.
- **Outcome A (decides):** reversal, UNRATE(m+6) >= UNRATE(m-1).
- **Outcome B (reported):** 6-month annualised AHE growth over m..m+6 below that over m-6..m. Sample 2006+.
- **Rules (outcome A):**
  - HOLDS: P(reversal rate, exit episodes > others) >= 0.90 and posterior mean difference >= 10pp.
  - KILLED: P <= 0.50.
  - WEAK: otherwise.
  - INCONCLUSIVE: N_exit < 8.
- **Sensitivity:** CE16OV change <= 0.
- **Flows (descriptive):** November unemployed-to-not-in-labour-force flow minus its trailing 12-month average, as a share of the November fall in unemployment.

## 4. Deviations

Any departure from this file is logged in RESULT.md under "Deviations", with the reason, and the pre-registered version is also reported.
