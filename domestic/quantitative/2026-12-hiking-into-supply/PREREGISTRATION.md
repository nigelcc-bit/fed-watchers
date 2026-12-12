# Pre-registration: Hiking into supply?

Written 2026-12-12 and committed **before** any H1-H5 outcome is computed. The Fed raised the target range 25bp to **4.00-4.25%** on 9 Dec 2026 (DFEDTARU shows 4.25 from 10 Dec). This study is a sister of `domestic/quantitative/2026-12-hike-and-equities/` and reuses its event panel and helpers.

**Question.** Is the Fed hiking into a supply shock, and does history say that raises financial-stress risk? The X "supply-shock mirage" argument says demand-driven core PCE is about 1.3pp of core inflation, so the inflation is not mainly supply. Shapiro (SF Fed Working Paper 2023-38) reports that financial stress flares after tightening when inflation is supply-driven.

## 0. Disclosure: what was seen before this file

- **The pack README** (`data/raw/pce_supply_demand_wages/README.md`), in full. It quotes the latest values: Oct 2026 core PCE y/y **3.26**, with contributions demand **1.27**, supply **1.08**, ambiguous **0.91**; Atlanta Fed Nov 2026 overall **3.9** (3ma), switchers **4.4**, stayers **3.5** (12ma).
- **Rows printed while checking the file:** demand-driven core y/y for 2025-09 (0.92), 2025-10 (0.93), 2025-11 (0.92), 2026-07 (1.15) and 2026-10 (1.27), and total core y/y for the same months (2.80, 2.70, 2.72, 2.99, 3.26).
- **Coverage checks only:** first and last dates of each FRED series, the ICE HY OAS file (1996-12-31 to 2026-11-27), and the dates of target-range increases in 2024+ (2026-09-17 and 2026-12-10).
- **Not computed:** no median of the supply share, no percentile, no target-band average, no H2 count, no regression, no NFCI or OAS change after any hike, no wage correlation.

## 1. Data

### 1.1 Sources

- **SF Fed supply- and demand-driven PCE** (Shapiro method), from the user's pack, committed unzipped to `data/raw/pce_supply_demand_wages/`. Primary file: `1_sf_fed_supply_demand_pce/sf_fed_supply_demand_pce_tidy_1969_present.csv`, Jan 1969 to Oct 2026 (y/y from Dec 1969). Date strings are stripped of leading spaces.
- **Atlanta Fed Wage Growth Tracker**, same pack: `2_atlanta_fed_wage_growth_tracker/atlanta_fed_wage_growth_tracker_overall_and_subgroups.csv`, 1997 to Nov 2026, Oct 2026 blank.
- **FRED** (latest vintage, `data/raw/fred/`): PCEPILFE, PCEPI, MEDCPIM094SFRBCLE, PCETRIM12M159SFRBDAL, PCETRIM1M158SFRBDAL, MICH, T5YIFR, DFII10, T10YIE, DGS2, NFCI, BAMLH0A0HYM2, DFEDTAR, DFEDTARU.
- **ICE BofA HY OAS long history:** FRED now serves only about 3 years of BAMLH0A0HYM2 (from 2023-11-27 here). The local licensed pack `data/raw/factset_consensus_ice_crwv/3_ice_bofa_spreads/ice_bofa_oas_daily_1996_now.csv` **is present** (1996-12-31 to 2026-11-27) and is used for H4. It is gitignored and is not committed; only derived per-event changes are written to `outputs/`.
- **Event panel:** `data/processed/hikeeq_fomc_event_panel.parquet` (262 scheduled FOMC decision days, 1994-02-04 to 2026-10-28; columns r_spx, d2y, d10y, dreal, dbe, hike, cut). **The 9 Dec 2026 meeting is not in it.**

### 1.2 Binding data rules

- **Point in time (m-2 lag).** At an FOMC meeting or hike in calendar month M, only SF Fed data through month **M-2** was published. Every FOMC-day or hike-day conditioning variable uses month M-2. Example: the 9 Dec 2026 meeting sees Oct 2026.
- **Look-ahead from revisions.** The SF Fed file is the latest vintage. PCE is revised for years, and the supply/demand split is re-estimated on revised data, so the historical shares are not what was known at the time. ALFRED vintages of the split do not exist. Every H2-H4 result carries this flag.
- **Oct 2025 shutdown gap.** Federal data collection was disrupted in Oct 2025. The SF Fed file has a value for every month (no gap); the Atlanta Fed tracker is blank for Oct 2026 because the Oct 2025 CPS was not collected. Any y/y or 12-month change that spans Oct 2025 is flagged wherever it is shown. For median CPI, the Cleveland Fed series has an Oct 2025 value; whether that value is imputed is not verified here and is flagged.
- **Shutdown handling:** no imputation by this study. Atlanta Fed months that are blank stay blank.

### 1.3 Definitions

- **Contributions** (pp of core PCE y/y): D = "Demand-driven Inflation (core, y/y)", S = "Supply-driven Inflation (core, y/y)", A = "Ambiguous (core, y/y)", T = "Total (core, y/y)".
- **Supply share** s = S / T. Its **median** is the full-sample median over Dec 1969 to Oct 2026 (one number, used by H2, H3 split charts and H4). A full-sample median has mild look-ahead; this is labelled. "Supply regime" = s above the median; "demand regime" = s at or below it.
- **3-month annualised core** = "Total (core, 3m avg of annualized m/m)".
- **Tightening periods** (chart shading only): months in which the fed funds target (DFEDTAR to 2008-12-15, DFEDTARU after) is above its level 12 months earlier and no cut has occurred in the last 6 months. Before Sep 1982 the effective rate (FEDFUNDS) 12-month change > +1pp is used.

## 2. Skills and routes

All three skills are installed in this environment and were invoked through the Skill tool in this session:
- `small-sample-truth`: H2 and every conditional count under 30 (including H4 regime counts);
- `tail-audit`: every regression in H3 and H4;
- `chart-pack`: the six exhibits.

## 3. Differential (what each reading predicts)

- **(a) Supply-driven and fading:** D below its target-consistent level and falling; H2 conditional fall rate above base.
- **(b) Persistent demand:** D at or above the target-consistent level, or rising for 3 months.
- **(c) Benign normalisation:** total near 2% with D near its target-band average; neither (a) nor (b).
- **(d) Measurement artefact:** the large ambiguous bucket (A), PCE revisions, rounding of published contributions to 2 decimals, and the Oct 2025 gap. Checked by reporting A's level and percentile alongside D and S, and by the H2 robustness measures that do not use the SF Fed split for the outcome.
- **(e) AI-category demand:** **not testable here.** The SF Fed file carries no category detail. Testing it would need BEA NIPA tables 2.4.4U and 2.4.3U. Stated as untested.

## 4. Hypotheses

**Common settings**
- **HAC errors:** Newey-West, lag = max(1, floor(4 (n/100)^(2/9))).
- **Significant** = two-sided p < 0.05.
- **Benjamini-Hochberg at q = 0.10** over the family of 9 primary p-values listed below (H2: 2; H3: 2; H4: 5). "Significant after BH" means BH-adjusted p < 0.10.
- **BH family (primary p-values):**
  1. H2-A: conditional fall rate vs unconditional (exact two-sided binomial on the thinned sample);
  2. H2-B: same, with D rising;
  3. H3-a: the d2y x s interaction;
  4. H3-b: the dDFII10 x s interaction;
  5. H4-hike-NFCI4: supply-regime dummy, NFCI 4-week change after hikes;
  6. H4-hike-NFCI8: same, 8 weeks;
  7. H4-hike-HY20: same, HY OAS 20 sessions;
  8. H4-hawk-NFCI8: supply-regime dummy, NFCI 8-week change after hawkish surprises;
  9. H4-hawk-HY20: same, HY OAS 20 sessions.
  The family is **9 tests**. Everything else (robustness, the H4 hawkish 4-week NFCI, the dT10YIE interaction) is reported and logged but is not in the family.
- **tail-audit** on every regression (helpers in `../2026-12-hike-and-equities/run/common.py`): OLS-HAC vs a Student-t fit by EM; Hill index at k = 5% and 10% of n; the 10 lowest-weight dates; LR boundary test (critical value 2.71). Labels: **HOLDS** same sign and significance in both fits; **WEAK** same sign but significance changes, or the coefficient moves more than 25%; **KILLED** the sign flips, or significance exists in one fit only.
- **small-sample-truth** labels: **HOLDS** 90% interval excludes the base rate; **WEAK** P(> base) in [0.75, 0.95] (or [0.05, 0.25] for a claim that the rate is below base); **KILLED** the interval straddles the base rate and the raw rate is the main evidence; **INCONCLUSIVE** n < 5 or an unclear definition.
- **Confidence %** on each verdict card is a judgement, anchored as: HOLDS after BH 70-85%; WEAK 50-65%; KILLED is stated as confidence in the kill; INCONCLUSIVE 50%. Look-ahead from revisions caps confidence at 80% for anything that uses the SF Fed split.

### H1 Where we are (descriptive, no p-value)

- **Level:** D in Oct 2026 (latest), its 3-month change (Oct vs Jul) and 6-month change (Oct vs Apr).
- **Percentiles** of the latest D: over Dec 1969 to Oct 2026 and over Jan 1994 to Oct 2026. Same for S, A and s, for context.
- **Target-consistent level:** the mean of D over all months with 1.75 <= T <= 2.25. The 10th-90th percentile range of D in those months is the "target-consistent band" in chart 2.
- **Reading (in this order):**
  - **(b) persistent demand** if D >= the target-band mean, **or** D rose in each of the last 3 months (Aug, Sep, Oct each above the prior month);
  - **(a) supply-driven and fading** if D < the target-band mean **and** the 3-month change in D is negative;
  - **mixed** otherwise.
- The Oct 2025 gap flag applies (Oct 2026 y/y spans it).

### H2 Momentum (monthly, Dec 1969 to Apr 2026 start months)

- **Outcome at month t:** core y/y falls by at least 0.3pp within 6 months: min(T(t+1), ..., T(t+6)) <= T(t) - 0.3. Start months run to Apr 2026, the last with 6 months of outcome.
- **Condition A:** s(t) above its median **and** 3-month annualised core(t) < T(t).
- **Condition B (today's state):** condition A **and** D(t) - D(t-3) > 0.
- **Base rate:** the unconditional fall rate over all start months.
- **Effective N:** outcome windows overlap. Qualifying months are thinned greedily: take the first qualifying month, skip any qualifying month within the next 5 months, repeat. **Effective N** = the number of kept months. The base rate is computed on the full sample (a point estimate); its thinned version is also reported.
- **Posterior:** Beta(1,1) on the thinned counts. Report the posterior mean, the 90% interval, P(rate > base), the Hoeffding half-width at delta = 0.10, and events to settle. Check: a skeptical prior Beta(10 p0, 10 (1 - p0)) centred on the base rate p0.
- **p-value for BH:** exact two-sided binomial test of the thinned counts against p0.
- **Verdict (claim: the condition raises the chance of a fall):** small-sample-truth labels on the thinned posterior, plus BH. HOLDS needs both the 90% interval above p0 and BH-adjusted p < 0.10.
- **Robustness (logged, not in BH):**
  - outcome and 3-month condition from **median CPI** (y/y and 3-month annualised from the MEDCPIM094SFRBCLE index, 1983+);
  - outcome from **trimmed-mean PCE** (PCETRIM12M159SFRBDAL), with the 3-month condition from the 3-month mean of PCETRIM1M158SFRBDAL (1977+);
  - the supply-share condition still comes from the SF Fed file;
  - the full unthinned counts with N scaled to effective N.
- Is today in condition A or B? Reported from Oct 2026 values.

### H3 Shapiro on markets (scheduled FOMC days 1994+)

- **H3-a model:** r_SPX = a + b d2y + c s_c + d (d2y x s_c), OLS-HAC, where s_c = s(M-2) minus its panel mean (so b is the slope at an average share).
- **Supports Shapiro** if d < 0: a hawkish 2y surprise hurts stocks more when inflation is supply-driven.
- **Verdict:** HOLDS if d < 0, significant after BH, and tail-audit HOLDS on d; WEAK if d < 0 and significant in one fit only, or tail-audit WEAK; KILLED if d >= 0 or not significant in either fit.
- **Sizing:** 10 x (b + d x s_c) at the supply-regime and demand-regime mean shares, i.e. the % S&P move per +10bp of 2y surprise by regime (chart 4). The interaction CI is reported as a 90% HAC interval.
- **H3-b model (2003+, links to H6 of hike-and-equities):** r_SPX = a + bR dreal + bB dbe + c s_c + dR (dreal x s_c) + dB (dbe x s_c). The BH test is dR (supports Shapiro if dR < 0). dB is logged only. Same verdict rule on dR.

### H4 Financial stress after tightening

- **Hikes:** every increase in the fed funds target, 1994-02-04 to 2026-09-17 (DFEDTAR to 2008-12-15, DFEDTARU after), including intermeeting hikes. The 2026-12-10 hike is excluded: its outcome is not yet observed. A secondary sample of 1983-2026 increases (NFCI only) is logged, not in BH.
- **Hawkish surprises:** scheduled FOMC days in the event panel with d2y >= +5bp, 1994+.
- **Regime:** s in month M-2 of the event, above vs at-or-below the full-sample median.
- **Outcomes:**
  - NFCI change from the last weekly reading dated on or before the event to the reading 4 weeks and 8 weeks later;
  - ICE HY OAS change from the close on the last session before the event day to the 20th session after (1997+), in bp.
- **Model:** outcome = a + g SupplyRegime, OLS-HAC on events in date order. g is the regime difference (supply minus demand). Tail-audit on every one.
- **Supports Shapiro** if g > 0 (stress rises more in supply regimes). Verdict as H3: HOLDS if g > 0, significant after BH and tail-audit HOLDS; WEAK if one fit only or tail-audit WEAK; KILLED if g <= 0 or significant in neither fit.
- **Clustering:** hikes come in cycles and windows overlap. Effective N per regime is the number of events after greedy thinning at 8 weeks (NFCI) or 20 sessions (HY). Where a regime has fewer than 30 events, small-sample-truth is also run on P(stress rises) by regime, Beta(1,1) on thinned counts; a WEAK or KILLED label there caps the H4 verdict at WEAK.
- **Chart 5:** mean NFCI path in weeks 0-12 after hikes, by regime.

### H5 Wages (descriptive, no verdict, not in BH)

- **Series (1997+):** Atlanta Fed Overall (3ma); the **job-switcher premium** = Job Switcher (12ma) minus Job Stayer (12ma).
- **Correlations** of each with D at lags 0 to 12 months, wages leading: corr(W(t-k), D(t)). Pearson on levels and on 12-month changes. Blank months are dropped pairwise.
- **Current percentiles:** the latest overall (Nov 2026) and premium within their 1997+ history.

## 5. Live test (pre-registered, scored later in a dated section of RESULT.md)

- **Release:** Nov 2026 core PCE on 23 Dec 2026, then the SF Fed update a few days later.
- **Rule on demand-driven core y/y for Nov 2026:**
  - **>= 1.35 and rising for a 4th straight month** (Nov above Oct, Oct above Sep, Sep above Aug, Aug above Jul): **the hawks' case strengthens**;
  - **<= 1.20: the mirage case strengthens**;
  - **anything in between: no change.**
- The pack's Oct figures may be revised in the same update; the rule uses the newly published Nov value and the newly published Oct value.

## 6. Ledger

Every test, variant and count goes in `outputs/ledger.csv` (test_id, hypothesis, statistic, n, p_or_posterior, bh_p, family, timestamp). Killed results are reported as prominently as survivors.

## 7. Pre-registered limitations

- **Latest-vintage split:** look-ahead from revisions (see 1.2).
- **End-of-day market data,** so other news on FOMC days is mixed in; d2y is a path-surprise proxy, not a Kuttner surprise.
- **One supply-share median** for the whole sample; regimes are relative to 1969-2026, not to what was known at the time.
- **Hikes cluster in a few cycles** (1994, 1999-2000, 2004-06, 2015-18, 2022-23, 2026), so effective N in H4 is small whatever the raw count.
- **(e) AI-category demand is untested.**
