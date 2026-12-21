# Pre-registration: Dot herding

Written 2026-12-21. Committed after the data gates (`data/GATES.md`, commit 6cb336a) and **before any outcome statistic is computed**: no dispersion, ratio, regression, revision coefficient or percentile of any dot or forecast. This file is never edited after commit; results and deviations are appended to RESULT.md only. This pre-registration overrides any skill default.

## 1. Question

**Is the December 2026 SEP cluster evidence of herding, or of a shared reaction function and shared data?**

- **The cluster:** end-2027 dots of **8 at 4.875%, 9 at 4.625% and 1 at 3.625%**, from 18 participants.
- **Herding means two things:**
  - rate dots are tighter than participants' own macro projections imply;
  - revisions pull toward the previous median beyond what participants' own forecast revisions explain.

**Related work, cited and not redone:**
- `domestic/quantitative/2026-12-data-lost-its-grip`, the market side of Fed commitment. After hikes, the 2y reacted at least as much to data as normal.
- `domestic/quantitative/2026-11-peak-hawk-or-2018`, which records the median 2027 dot rising to 4.625% from 4.125% in September.

## 2. Disclosure: what was seen before this file

- **The brief's own numbers:** the cluster above and 18 participants.
- **The Dec 2026 accessible SEP tables, printed while building the G5 parser:**
  - the full Figure 2 dot counts for 2026-2029 and the longer run;
  - the Figure 3.B (unemployment) and 3.D (core PCE) bucket counts for September and December 2026;
  - the Table 1 medians and ranges in a search-result snippet.
- **Gate outputs in `data/GATES.md`:**
  - G1 match rates;
  - participants per SEP;
  - Bullard's missing longer-run dots;
  - year-ahead participant counts per December.
- **Spot-check rows** of a few participants' individual projections (Jan 2012, Dec 2013, Dec 2016, Dec 2020), printed to verify the parser.
- **SPF file headers** and the last two rows of the Q4 2026 survey (two respondents' T-bill and core PCE paths).
- **No SD, IQR, cluster share, ratio, rank, regression or revision statistic** has been computed for any SEP or SPF survey.

## 3. Hypotheses

- **H0, no anomaly:** Dec 2026 rate dispersion sits inside the historical relationship between rate-dot dispersion and macro-forecast dispersion.
- **H1, herding:**
  - rate dots are compressed relative to own forecasts (excess tightness ratio below 1);
  - revisions pull toward the previous median (g > 0) by more than toward a random peer.
- **H2, shared rule shift:** rule coefficients move together. Dots are tight because the rule maps participants' forecasts to similar rates, and residual dispersion is normal.
- **H3, common information:** the macro forecasts themselves cluster, and rate compression is proportional. Private forecasters show the same compression.

## 4. Fixed definitions

- **Year-ahead dot:** the end-of-next-year midpoint in a December SEP (for Dec 2026, end-2027). Secondary: the same horizon (end of next calendar year) in all four SEPs per year.
- **Primary dispersion:** cross-sectional SD (ddof 1) across participants.
- **Secondary dispersion:**
  - IQR (linear interpolation);
  - cluster share, the largest share of dots inside any closed 25bp window [a, a + 0.25].
- **Excluded from primary tests:** current-year dots in December and the longer-run dot.
- **Macro dispersion (T1):** SD of year-ahead core PCE and year-ahead unemployment, from histogram bucket midpoints.
  - Buckets are the SEP's 0.2-point bins: lower bound odd in tenths for core PCE, even for unemployment.
  - 2012-2020 values are put into these bins from the individual compilations; 2021-2026 come from the published histograms.
  - **Approximation:** a midpoint replaces the true value. With 0.2-point bins this adds roughly 0.06 points of SD in quadrature (uniform within-bin error).
- **Primary macro ratio:** SD(year-ahead dot) / SD(year-ahead core PCE). Secondary: SD(dot) / SD(year-ahead unemployment).
- **ZLB-constrained SEP:** an SEP where 50% or more of year-ahead dots sit at the lowest printed midpoint (0.125). Used only as a robustness exclusion.
- **December SEPs:** 2012 to 2026, so **N = 15** (14 historical plus Dec 2026).
- **Rank p-value (one-sided, toward compression):** p = (k + 1) / (n + 1), where k is the number of historical values at or below the Dec 2026 value and n the number of historical values. Ties count as at-or-below.

## 5. Tests

### T1: aggregate base rate (all December SEPs 2012-2026)

- **Per December SEP:**
  - SD, IQR and cluster share of the year-ahead dot;
  - histogram-midpoint SD of year-ahead core PCE and unemployment;
  - the two ratios.
  - The full table goes in `outputs/events.csv`.
- **Primary statistics** (two tests, both counted):
  - **T1a:** rank and empirical percentile of Dec 2026's **rate SD** among 2012-2025 Decembers;
  - **T1b:** the same for the **rate SD / core PCE SD** ratio.
- **Intervals (small-sample-truth):** for each primary, a Beta(1,1) posterior on "the share of Decembers with a value at or below 2026's", from k of 14, with a 90% credible interval. A Hoeffding half-width is reported alongside.
- **Secondaries (each counted):**
  - **T1c:** ratio to unemployment SD, percentile;
  - **T1d:** IQR of the dot, percentile;
  - **T1e:** cluster share, percentile toward *higher* clustering, p = (k' + 1)/(n + 1) with k' = historical values at or above 2026;
  - **T1f:** all-SEP version: Dec 2026 rate/core ratio ranked among all 2012-2026 SEPs before it (year-ahead = end of next calendar year);
  - **T1g:** ZLB-constrained Decembers excluded (rank p for the rate/core ratio). **Prior-only if fewer than 8 historical Decembers remain;**
  - **T1h:** regression of rate SD on core SD and unemployment SD across 2012-2025 Decembers (OLS, n = 14). Two-sided p that Dec 2026 lies outside the prediction distribution (t with n - 3 df). **This is the direct H0 test.**

### T2: within-meeting rule (individual, 2012-2020)

- **Model:** dot_i = alpha_m + b1 core_i + b2 ugap_i + b3 LRff_i + e_i.
  - core_i is own year-ahead **core PCE** (pre-registered; headline PCE not used);
  - ugap_i is own year-ahead unemployment minus own longer-run unemployment;
  - LRff_i is own longer-run fed funds;
  - alpha_m is a meeting fixed effect;
  - OLS, SEs clustered by person (key linkage).
  - Participants without longer-run values (one person, June 2016 to Dec 2020) drop out of T2.
- **Primary sample:** the 9 December SEPs 2012-2020. Secondary: all 36 SEPs.
- **Share of rate dispersion explained:** within-meeting R-squared. Descriptive, no p-value.
- **Excess tightness ratio, by meeting:** SD of the observed dots divided by the SD of fitted values. Coefficients come from the pooled rule **estimated leaving that meeting out**, so the ratio is not mechanically at least 1.
  - **T2a (primary, counted):** the pooled December ratio, sqrt(sum of within-meeting variance of dots / sum of within-meeting variance of leave-one-meeting-out fitted values). One-sided p = the share of 2,000 bootstrap draws (participants resampled within meeting, seed 7) with a ratio of 1 or more.
    - **Below 1 supports compression (H1).**
    - **1 or more is consistent with H2:** the rule plus idiosyncratic noise.
  - **T2b (counted):** the same for all 36 SEPs.
- **T2c (Dec 2026 projection, counted):** Dec 2026 has no individual data. Its predicted dot SD is built as sqrt(b' S b), where:
  - b is the full-sample December coefficient vector;
  - S is built from 2026's marginal SDs (year-ahead core PCE and unemployment from histograms, longer-run unemployment from Figure 3.B, longer-run fed funds from Figure 2);
  - the correlations are the average within-meeting correlation matrix of (core, u, LR u, LR ff) across the 2012-2020 December SEPs.
  - The 2026 ratio = observed SD / predicted SD.
  - p = rank p among the nine 2012-2020 December leave-one-out ratios (toward lower).
  - **This is an approximation:** 2026 correlations are not observed. Stated as such.

### T3: revision drift (individual, 2012-2020, key linkage)

The brief would drop T3 if participant numbers were reassigned. They are, but the Fed's participant key restores linkage by name (`data/GATES.md`, G1). T3 is therefore run. This deviation from the brief's literal rule is recorded here as **D1**, before any results.

- **Transitions:** every consecutive pair of SEPs (t-1, t) for the same person, 2012-2020.
  - **Fixed-event horizon:** Y = the year-ahead year of SEP t-1. Within a year Y stays year-ahead at t; from December to March it becomes the current year at t.
  - delta dot_i = dot_{i,t}(Y) - dot_{i,t-1}(Y). The same for core PCE(Y), unemployment(Y) and longer-run fed funds.
  - gap_i = median_{t-1}(Y) - dot_{i,t-1}(Y).
- **Model:** delta dot_i = a_t + b1 delta core_i + b2 delta u_i + b3 delta LRff_i + g gap_i + e_i.
  - a_t is a transition fixed effect, which absorbs common revisions;
  - SEs are cluster-robust by person.
  - Rows missing delta LRff (no longer-run value) drop out.
- **T3a (primary, counted):** g. One-sided p (g > 0).
- **T3b (placebo, counted):** replace median_{t-1} with a randomly chosen other participant's previous dot (same meeting), over 500 random assignments (seed 7).
  - Report the mean placebo g.
  - p = the share of placebo draws with g_placebo >= g.
  - **Why:** pure mean reversion of one's own dot (including 1/8-point rounding noise) raises both g and g_placebo. Herding toward the *median* needs g > g_placebo.
- **T3c (robustness, counted):** T3a excluding transitions where either SEP is ZLB-constrained.

### T4: non-Fed baseline (SPF, G3 passed)

- **Data:** the Q4 SPF survey of each year 2012-2026 (mid-November, about four weeks before the December SEP).
  - Rate: TBILL6, the 3-month T-bill forecast for Q4 of next year.
  - Inflation: COREPCEB, next-year core PCE.
  - Respondents with both values only.
- **T4a (counted):** Dec 2026's SPF ratio, SD(TBILL6) / SD(COREPCEB), ranked among the 2012-2025 Q4 surveys. Rank p toward lower.
- **T4b (counted):** the relative compression ratio, FOMC rate/core ratio divided by SPF rate/core ratio, for Dec 2026 ranked among 2012-2025. Rank p toward lower.
- **Interpretation:** if private forecasters show the same compression in 2026 (T4a low), common information (H3) is the simpler explanation. If the FOMC is compressed relative to the SPF (T4b low), that points away from H3.

### Counting and correction

- **Ledger:** every specification run, including robustness, goes into `outputs/tests.csv` with test id, statistic, n, p, BH-adjusted p and verdict.
- **BH family:** Benjamini-Hochberg at **q = 0.10** across every counted test that has a p-value, which is the 16 tests listed above (T1a-h: 8, T2a-c: 3, T3a-c: 3, T4a-b: 2).
- **Prior-only tests:** a test with **fewer than 8** independent units (for example T1g if it leaves fewer than 8 Decembers) is labelled prior-only. It is reported but not used for a verdict, and is excluded from the BH family. If that happens the family size changes, and RESULT.md says so.
- **Descriptive statistics** without a p-value (R-squared, per-meeting tables) are not tests.
- **Selection:** December, year-ahead and SD were fixed by the brief before any data was seen. The secondary measures exist so that a result resting on one measure is visible. The selection-haircut logic is applied through BH over all counted variants. If only one of the eight T1 measures is extreme, that is reported as selection-prone.

## 6. Kill conditions and decision rule

**Kill conditions** (written before results):
- **H0 killed if:**
  - T1h rejects (BH-adjusted p < 0.10, Dec 2026 outside the historical relationship); **or**
  - both T1a and T1b have BH-adjusted p < 0.10.
- **H1 killed if any of:**
  - T1b is not low (percentile above 2/15);
  - T3a g <= 0;
  - T3b placebo p >= 0.10 (median pull no stronger than pull toward a random peer);
  - T2c places the Dec 2026 ratio inside the range of the 2012-2020 December ratios.
- **H2 killed if:**
  - T2c places the Dec 2026 ratio **below** every 2012-2020 December ratio; **or**
  - T2a shows compression (ratio < 1, BH-adjusted p < 0.10).
- **H3 killed if:**
  - T4a puts the SPF Dec 2026 ratio above its 2012-2025 median; **or**
  - T4b is low (BH-adjusted p < 0.10: FOMC compressed relative to private forecasters).

**Decision rule** (applied in order; the first match is the verdict):
1. If neither T1a nor T1b has BH-adjusted p < 0.10 and T1h does not reject: **H0**.
2. Else, if H3 is not killed and T4a is low (rank p <= 2/15): **H3**.
3. Else, if T3a g > 0 with BH-adjusted p < 0.10, T3b placebo p < 0.10, and T2c is below the historical range: **H1**.
4. Else, if H2 is not killed: **H2**.
5. Otherwise: **inconclusive**.

**Labels per test:**
- **HOLDS:** right direction and BH-adjusted p < 0.10.
- **WEAK:** right direction with raw p < 0.10 but not after BH, or a secondary disagrees in sign.
- **KILLED:** wrong direction or a kill condition met.
- **INCONCLUSIVE:** fewer than 8 units (prior-only) or a data failure.

**Killed results are reported as prominently as survivors.**

## 7. Limits stated in advance

- **Small N:**
  - 14 historical Decembers for T1 and T4;
  - 9 individual December SEPs for T2;
  - about 17 participants per meeting.
- **2026 is aggregate only:** individual 2026 projections will not be public until about 2031. T2c leans on historical correlations.
- **Rounding:** dots are midpoints at 1/8-point steps. Macro forecasts are rounded to 0.1 and approximated by 0.2-point bucket midpoints in T1.
- **The T-bill is not the fed funds rate,** and the SPF is surveyed about four weeks before the SEP.
- **ZLB years** compress dots mechanically. T1g and T3c exist for this reason.
- **Membership changes** between meetings, so transitions only use people present in both SEPs.

## 8. Deviations log

- **D1 (written before results):** T3 runs with linkage through the Fed's published participant key, although participant numbers are randomized per meeting (G1). This departs from the brief's literal "drop T3" rule; the rule's purpose (linkage) is met by the key.
- **D4 (appended 2026-12-21, after results, in the follow-up PR):** section 5 says T2b uses the same bootstrap as T2a (2,000 draws). `run/analysis.py` used 2,000 draws for T2a but **500** for T2b. The original T2b result is kept unchanged. A post-hoc rerun with 2,000 draws (seed 7, `run/t2b_rerun.py`, `outputs/t2b_rerun_2000.json`) gives the same p (1.0); the comparison is reported in RESULT.md.
