Version: v4, 2026-12-25

# Result: Hiking into supply?

Run 2026-12-12. Pre-registration: [PREREGISTRATION.md](PREREGISTRATION.md) (committed before any outcome was computed). Charts: [CHARTS.md](CHARTS.md). Every test: [outputs/ledger.csv](outputs/ledger.csv). Code: `run/analysis.py`, `run/charts.py`.

**What v4 changes** (v3 is frozen at [versions/v3/RESULT.md](versions/v3/RESULT.md); reasons in [REVISIONS.md](REVISIONS.md)):
- **H3: KILLED -> INCONCLUSIVE.** The plain fit rules out stocks being hurt twice as much. The fat-tail fit does not. No number changed.
- **H4 stays KILLED.** Both fits rule out +0.05 on the NFCI.

**What v3 changed** (v2 is frozen at [versions/v2/RESULT.md](versions/v2/RESULT.md); reasons in [REVISIONS.md](REVISIONS.md)):
- **H3 stayed KILLED in v3, with confidence cut from 70% to 60%.** The fat-tail p-values and ranges are fixed. The pre-registered test still rules out a doubling, narrowly. The fat-tail fit no longer does.
- **H4 is unchanged.** Its fat-tail p-values are updated and its kill holds.

**What v2 changed** (v1 is frozen at [versions/v1/RESULT.md](versions/v1/RESULT.md); reasons in [REVISIONS.md](REVISIONS.md)):
- **H1: supported -> prior-only.** Every number stands. The reading rule could only give one answer with core inflation this high, and the "double its on-target average" comparison was not like for like. See [the H1 recheck](#h1-recheck-what-the-reading-rule-can-say-added-25-dec-2026-post-hoc).
- **H3 and H4 stayed KILLED in v2, with narrower claims.** H3 ruled out stocks being hurt twice as much, not a smaller difference. H4 rests on the NFCI and on 7 hiking cycles; its credit-spread half is not settled. See [the kill recheck](#what-the-h3-and-h4-kills-rule-out-added-25-dec-2026-post-hoc).

## Conclusion

**No, on the SF Fed split the Fed is not hiking into a supply shock, and in this sample history does not show stress flaring more after hikes in supply-driven regimes.**

- **Today's mix is demand-heavy.** Demand-driven core is **1.27pp** of **3.26%** core PCE (Oct 2026), about double its **0.62pp** average in months when core was on target. (v2: total core is also 1.64 times its own average, so part of that is just high inflation. Demand is **52%** of the overshoot.) The supply share is **33%**, the **13th percentile** since 1969. Reading **(b) persistent demand**.
- **The "supply-shock mirage" argument is right on its own numbers:** demand alone, at 1.27pp, is above what is consistent with 2% inflation.
- **Shapiro's stress channel did not show up here at a size that would matter on the NFCI** (v2 wording; a smaller effect on stocks, and any effect on credit spreads, are not ruled out; v4: nor is a doubling of the effect on stocks, once fat tails are allowed for). After 52 hikes since 1994, NFCI tightened *less* in supply regimes (**-0.029** at 8 weeks, p 0.13), and FOMC-day equity reactions show no clear link to the supply share (interaction **+0.041**, 90% CI **-0.084 to +0.165**). Nothing survives the false-discovery check (9 tests, BH q = 0.10).
- **Strongest rival: (d) measurement.** The ambiguous bucket is **0.91pp** (83rd percentile). If it were all supply, supply plus ambiguous would be **61%** of core, which is above the 49% supply-only median used here (not a like-for-like comparison). Revisions also rewrite the split. So "not a supply shock" depends on the SF Fed classification.
- **(e) AI-category demand is untested.** The SF Fed file has no category detail; BEA NIPA tables 2.4.4U and 2.4.3U would be needed.

**Would change if:**
- **23 Dec 2026:** the Nov core PCE and the SF Fed update that follows. Demand-driven core **>= 1.35** and rising for a 4th month strengthens the hawks' case; **<= 1.20** strengthens the mirage case (see live test below).
- **The next stress test:** a repeat of H4 on a different stress measure (for example the ANFCI or CCC-BB spread), or on Shapiro's own event set, finding g > 0.

**Next step:** score the live test after the SF Fed's December update; pull BEA 2.4.4U/2.4.3U to test (e).

**Data flags (binding on every number below):**
- **Look-ahead:** the SF Fed split is the latest vintage, so historical shares are not what was known at the time. Every FOMC-day and hike-day share is lagged 2 months (m-2), which removes publication look-ahead but not revision look-ahead.
- **Oct 2025 shutdown:** the latest y/y (Oct 2026) spans Oct 2025. The SF Fed file has no gap; the Atlanta Fed tracker is blank for Oct 2026. Whether median CPI's Oct 2025 value is imputed was not verified.
- **ICE long history:** the licensed ICE BofA HY OAS file **was available** locally (1996-12-31 to 2026-11-27) and was used for H4; it is not committed. FRED's BAMLH0A0HYM2 only goes back to 2023-11-27.
- **The 9 Dec 2026 hike is not in any test:** the event panel ends 2026-10-28 and its outcomes are not yet observed.

## H1 Where we are (descriptive)

```
VERDICT: (b) PERSISTENT DEMAND, prior-only (v2, 25 Dec 2026; v1 recorded it as supported, confidence 70%)
Claim: Demand-driven core PCE is at or above its target-consistent level, or rising for 3 months.
Method: SF Fed Shapiro split; target band = months with core PCE 1.75-2.25%.
Data: SF Fed core contributions Dec 1969 to Oct 2026 | Trials counted: 0 (descriptive)
```

| Measure | Oct 2026 | 3m change | 6m change | Percentile 1969+ | Percentile 1994+ |
|---|---|---|---|---|---|
| Demand-driven (pp) | **1.27** | **+0.12** | **+0.20** | **68th** | **92nd** |
| Supply-driven (pp) | 1.08 | | | 43rd | |
| Ambiguous (pp) | 0.91 | | | 83rd | |
| Supply share of core | **33%** | | | **13th** | |

- **Target-consistent level:** **0.62pp** mean (n = 123 months; 10th-90th percentile **0.25 to 0.93**). Today is above the top of that band.
- **Path:** 1.15 (Jul), 1.20 (Aug), 1.26 (Sep), 1.27 (Oct): **rising 3 months in a row**. Both (b) triggers fire.
- **Confidence 70% (v1):** the reading is mechanical, but the split is a model estimate on revised data (cap 80%) and the ambiguous bucket is large.

## H2 Momentum

```
VERDICT: WEAK | confidence 55%
Claim: When the supply share is above its median and 3-month core is running below y/y, core y/y is more likely to fall >= 0.3pp within 6 months.
Method: monthly 1969-2026, greedy thinning to non-overlapping 6-month windows, Beta(1,1) posterior, exact binomial vs the base rate, BH.
Data: SF Fed core PCE; robustness on median CPI and trimmed-mean PCE | Trials counted: 2 in BH family, 4 robustness
```

| Claim | Raw c/n (thinned) | Posterior mean | 90% interval | P(> base) | Events to settle | Label |
|---|---|---|---|---|---|---|
| Base rate (all 677 months) | 32.6% | | | | | |
| A: share high and 3m < y/y | **22/50** | **44.2%** | **33.1% to 55.6%** | 0.957 | about 66 more | WEAK (fails BH: p 0.097, BH p 0.39) |
| B: A and demand rising | **10/25** | 40.7% | 25.8% to 56.4% | 0.80 | about 252 more | WEAK (BH p 0.72) |

- **Effective N:** **50** for A and **25** for B, after thinning 173 and 55 overlapping qualifying months.
- **A skeptical prior** centred on the base rate (10 virtual observations) gives 42.1% for A (WEAK) and 37.9% for B (KILLED).
- **Robustness:** trimmed-mean PCE, A: 13/38, posterior 35.0% vs base 20.7%, p 0.046 (HOLDS on its own, not in BH); median CPI, A: 10/28, 36.7% vs 24.4% (WEAK).
- **Today is in neither A nor B.** The supply share (33%) is below the median (49%), and 3-month core (3.61%) is above y/y (3.26%). So even a true H2 effect would not predict near-term disinflation now.

## H3 Shapiro on markets

```
VERDICT: INCONCLUSIVE (v4, 25 Dec 2026; v1 to v3 said KILLED, confidence 70% then 60%)
Claim: Hawkish 2y surprises hurt stocks more on FOMC days when inflation is supply-driven (d2y x supply share < 0).
Method: r_SPX on d2y, lagged supply share, d2y x share; OLS-HAC (NW lag 4) and Student-t EM fit (tail-audit).
Data: 262 scheduled FOMC days 1994-02-04 to 2026-10-28 | Trials counted: 2 in BH family, 1 logged
```

| Coef | OLS (t-stat) | t-fit (t-stat as published) | **t-fit p (v3)** | Change | nu | Hill alpha |
|---|---|---|---|---|---|---|
| d2y (at mean share) | -0.027 (-1.54) | -0.044 (-6.39) | 0.003 | significance changes: WEAK | 2.9 | 3.0 to 3.8 |
| **d2y x share** | **+0.041 (0.54)** | **-0.010 (-0.21)** | **0.92** | sign flips: KILLED | 2.9 | 3.0 to 3.8 |
| H3-b: dDFII10 x share (2003+, n 190) | +0.040 (0.47) | -0.039 (-0.66) | 0.69 | sign flips: KILLED | 2.8 | 2.6 to 4.5 |

- **Interaction: +0.041, 90% CI -0.084 to +0.165** (% S&P per bp of 2y per unit of share; p 0.59, BH p 0.72). Wrong sign for Shapiro under OLS, tiny and insignificant under the t-fit.
- **The published t-stats were too large (v3).** The p column comes from the random-sign test in `../2026-12-hike-and-equities/run/common.py`. The real-yield slope in H3-b, a control, goes from p 0.001 to 0.060.
- **By regime, per +10bp of 2y surprise:** supply regime **-0.21%** (90% CI -0.61% to +0.19%), demand regime **-0.30%** (90% CI -0.55% to -0.05%). If anything stocks reacted less in supply regimes.
- **Tails:** nu about 2.9 and the LR test (35.8) rejects normality. Lowest-weight dates are 2008-03-18, 2008-12-16, 2011-08-09, 2007-12-11, 2009-01-28: crisis days, as expected.
- **H3-b (link to hike-and-equities H6):** the real-yield channel does not depend on the supply share either (BH p 0.72). The breakeven interaction is also insignificant (logged only).

## H4 Financial stress after tightening

```
VERDICT: KILLED, narrowed in v2 to the NFCI (credit spreads not settled) | confidence 70%
Claim: Financial stress rises more after tightening when inflation is supply-driven (supply minus demand regime > 0).
Method: NFCI change at 4 and 8 weeks, ICE HY OAS change over 20 sessions; regressed on a supply-regime dummy (share at m-2 above its 1969-2026 median), OLS-HAC and t-fit; beta-binomial on thinned counts.
Data: 52 target hikes 1994-2026 (25 supply, 27 demand); 41 hawkish FOMC days (d2y >= +5bp; 15 supply, 26 demand) | Trials counted: 5 in BH family, 5 logged
```

| Treatment | Outcome | Supply mean | Demand mean | **g (supply minus demand)** | p (OLS) | t-fit g | Tail-audit |
|---|---|---|---|---|---|---|---|
| Hikes | NFCI 4 weeks | +0.006 | +0.021 | **-0.015** | 0.13 | -0.023 | WEAK |
| Hikes | NFCI 8 weeks | +0.008 | +0.037 | **-0.029** (90% CI -0.060 to +0.002) | 0.13 | -0.029 | HOLDS |
| Hikes | HY OAS 20 sessions | -0.7bp | +4.8bp | **-5.5bp** | 0.57 | -7.9bp | WEAK |
| Hawkish surprise | NFCI 8 weeks | +0.036 | +0.034 | +0.003 | 0.97 | -0.014 | KILLED |
| Hawkish surprise | HY OAS 20 sessions | +18.0bp | -2.9bp | +20.9bp | 0.43 | -12.0bp | KILLED |

- **Every hike outcome has the wrong sign for Shapiro.** Stress rose less after hikes in supply regimes. None is significant after BH (smallest BH p 0.39).
- **Fat-tail p-values (v3):** NFCI at 4 weeks 0.10 (was 0.013), NFCI at 8 weeks 0.17 (was 0.18), HY spread 0.49 (was 0.37). No hike outcome is now significant in either fit.
- **Hawkish surprises:** the HY point estimate (+20.9bp) is in Shapiro's direction but flips sign under the t-fit (nu at the 2.05 floor; the lowest-weight events are 2008-09-16, 2007-10-31 and 2008-03-18). KILLED.
- **Small-sample check (NFCI 4 weeks, thinned):** stress rose after **6 of 16** supply-regime hikes vs **14 of 20** demand-regime hikes; P(supply rate > demand rate) = **0.03**. The opposite of Shapiro's prediction, though hikes come from only six cycles. (v2: the full list of 52 hikes covers 7 cycles.)
- **Secondary 1983+ hikes (94, NFCI only):** g -0.031 (4 weeks) and -0.033 (8 weeks), insignificant.
- **Caveat on the replication:** this uses the prompt's summary of Shapiro (2023) and public stress measures; it is not his exact specification, which was not checked here.

## H5 Wages (descriptive, no verdict)

```
VERDICT: DESCRIPTIVE | confidence n/a
Claim: none (context for H1).
Method: Pearson correlations of wages with demand-driven core at lags 0-12 (wages leading); percentiles since 1997.
Data: Atlanta Fed Wage Growth Tracker 1997 to Nov 2026 (Oct 2026 blank) | Trials counted: 0
```

- **Overall wage growth:** **3.9%** (Nov 2026, 3ma), **58th percentile** since 1997.
- **Job-switcher premium:** **0.9pp** (switchers 4.4% vs stayers 3.5%, 12ma), **64th percentile**.
- **Levels:** the correlation with demand-driven core is **0.39** at lag 0 and fades to 0.13 at 12 months. The premium: 0.34 falling to 0.10.
- **12-month changes:** 0.19 at lag 0, turning negative beyond 3 months (-0.21 at 12). Wages do not lead demand-driven inflation in this data.
- **Read:** wages are mid-range, not running hot, while demand-driven inflation is high. That argues against a wage-led demand story but says nothing about other demand sources such as (e).

## False-discovery check (BH, q = 0.10, 9 tests)

| Test | p | BH p |
|---|---|---|
| H2 A | 0.097 | 0.39 |
| H2 B | 0.52 | 0.72 |
| H3 a (d2y x share) | 0.59 | 0.72 |
| H3 b (dDFII10 x share) | 0.64 | 0.72 |
| H4 hikes NFCI 4w | 0.13 | 0.39 |
| H4 hikes NFCI 8w | 0.13 | 0.39 |
| H4 hikes HY 20d | 0.57 | 0.72 |
| H4 hawkish NFCI 8w | 0.97 | 0.97 |
| H4 hawkish HY 20d | 0.43 | 0.72 |

**None survives.** The ledger has 28 rows in all (primary, t-fit, robustness and descriptive).

## Live test (pre-registered; to be scored)

- **Release:** Nov 2026 core PCE on 23 Dec 2026, then the SF Fed update a few days later.
- **Rule on demand-driven core y/y for Nov:** **>= 1.35 and rising for a 4th month**: hawks' case strengthens. **<= 1.20**: mirage case strengthens. **In between:** no change.
- **Starting point:** Oct **1.27**, after 1.15, 1.20, 1.26. Score in a dated section below once the SF Fed publishes.

## Live test scored (2026-12-24)

**Outcome: the hawks' case strengthens.** Demand-driven core PCE y/y for Nov 2026 is **1.45pp**, above the **1.35** threshold, and it rose for a 4th straight month on the newly published path.

| Core PCE y/y contribution (pp) | Jul | Aug | Sep | Oct | **Nov** |
|---|---|---|---|---|---|
| Demand-driven, 12 Dec vintage | 1.15 | 1.20 | 1.26 | 1.27 | |
| **Demand-driven, 23 Dec vintage** | 1.18 | 1.21 | 1.26 | **1.33** | **1.45** |
| Supply-driven, 23 Dec vintage | 0.99 | 1.04 | 1.06 | 1.12 | **1.15** |
| Ambiguous, 23 Dec vintage | 0.83 | 0.80 | 0.85 | 0.86 | **0.80** |
| Sum (core PCE y/y), 23 Dec vintage | 3.00 | 3.05 | 3.17 | 3.31 | **3.40** |
| Supply share of core, 23 Dec vintage | 33.0% | 34.1% | 33.4% | 33.8% | **33.8%** |

- **Rule check (PREREGISTRATION section 5):** Nov **1.45 >= 1.35**; Nov 1.45 > Oct 1.33 > Sep 1.26 > Aug 1.21 > Jul 1.18, so rising for a 4th straight month. Both conditions hold: **hawks' case strengthens**. The rule uses the newly published Oct value, as pre-registered.
- **Oct was revised:** demand-driven core **1.27 to 1.33**; Jul 1.15 to 1.18 and Aug 1.20 to 1.21; Sep unchanged at 1.26. In the core columns only Jul to Oct changed versus the 12 Dec vintage (no change above 0.005 in any earlier month). The revision alone would have put Oct close to the 1.35 line.
- **Supply share stays low:** **33.8%** in Nov, against the 49% full-sample median used for regimes. H1's reading (b) persistent demand is reinforced, not changed.
- **BEA first print (Nov 2026, released 23 Dec 2026):** core PCE price index (PCEPILFE) **131.710**, m/m **+0.25%** (the data catch rounds to 0.2), y/y **3.41%** (vs 127.363 in Nov 2025). Oct index revised from 131.312 to 131.387. No consensus row for PCEPILFE is entered in `catch/consensus/consensus.csv`, so no surprise is computed. The SF Fed Nov total (3.40) matches the BEA y/y to rounding.
- **Source:** SF Fed, Supply- and Demand-Driven PCE Inflation (page marked "Updated 12/23/2026"), `supply-demand-pce-inflation.xlsx` and `supply-demand-pce-core-yoy-chart-4.csv`, fetched 2026-12-24 and committed as `data/raw/pce_supply_demand_wages/1_sf_fed_supply_demand_pce/*_2026-12-23.*`. BEA numbers from the data-catch run of 2026-12-24 (ALFRED/FRED first-print vintage, PR #30).
- **What this does not change:** H2 to H4 are unaffected (they are historical tests). The 12 Dec run used the earlier vintage; it is not re-run here. The look-ahead caveat applies with more force now, since a single update moved Oct by 0.06pp.

## H1 recheck: what the reading rule can say (added 25 Dec 2026; post-hoc)

**H1 moves from supported to prior-only.** Every number was reproduced first. Scripts: `run/check_h1_demand_level_base_rate.py` (12 Dec vintage) and `run/check_h1_november_vintage.py` (23 Dec vintage).

**1. With inflation this high, the rule could not have said anything else.** It returns "persistent demand" when demand-driven core is at or above its on-target average, or has risen for 3 months. Applied to every month in the file:

| Months | n | Rule returns (b) persistent demand |
|---|---|---|
| Core PCE at 2.75% or more | 339 | **100%** (339 of 339) |
| 2021 and 2022, when supply problems were widely blamed | 24 | **100%** (24 of 24) |
| All months | 680 | 76% |
| Since 1994 | 394 | 58% |
| Core on target (1.75% to 2.25%) | 123 | 61% |
| Core below 1.75% | 175 | 36% |

**2. Like for like, demand is about half of the overshoot.** Each part is measured against its own average in the 123 on-target months. "Overshoot" is today's value minus that average.

| Part of core PCE | Oct 2026 (pp) | On-target average (pp) | Ratio | Share of the 1.27pp overshoot |
|---|---|---|---|---|
| Demand-driven | 1.27 | 0.62 | 2.06 | **52%** |
| Ambiguous | 0.91 | 0.42 | 2.19 | **39%** |
| Supply-driven | 1.08 | 0.96 | 1.13 | **10%** |
| Total | 3.26 | 1.99 | 1.64 | 100% |

- **What holds up:** supply is the smallest part of the overshoot by a wide margin. That is the like-for-like evidence against a supply shock.
- **What does not:** "demand is double its on-target level" on its own. The ambiguous part has more than doubled too, and the SF Fed cannot say what it is.
- **The third month of the rise was one rounding step:** September to October is +0.01 on the 12 Dec vintage. The 23 Dec vintage revised it to +0.07.
- Shares add to 101% because of rounding.

**3. November strengthens the demand reading.** The SF Fed file was updated on 23 Dec, and the study's own live test was scored on it above: demand-driven core **1.45pp**, at or above 1.35 and rising for 4 months. I rescored it from the committed file with the same result. On that vintage demand is **59%** of the 1.41pp overshoot, ambiguous **27%** and supply **13%**.
- **Why this does not restore "supported":** the live test only separates a rising demand part from a falling one. The rule for H1 itself still cannot return another answer at this level of core inflation.
- **Next check:** the SF Fed update after the December PCE release on **28 Jan 2027** (BEA schedule, read on 25 Dec 2026).

## What the H3 and H4 kills rule out (added 25 Dec 2026; post-hoc)

**H4 stays KILLED. H3 moves to INCONCLUSIVE in v4.** Each rules out less than v1 said. The numbers come from `run/check_h3_h4_kill_basis.py` (output `outputs/posthoc_h3_h4_kill_basis.json`), which reads the study's own files. The v3 fat-tail numbers come from `../2026-12-hike-and-equities/run/check_tfit_fixed.py` and `check_h5_h8_kill_basis.py` (output `outputs/posthoc_h3_fat_tail.json`). The smallest effects that matter were chosen after the results were known.

**H3, stocks hurt more in supply-driven periods.** "Twice as much" means an interaction of **-0.113**: the average reaction doubles between a typical demand month and a typical supply month.

| Version of the test | Estimate | 90% range | Doubling | Ruled out? | Chance of finding it |
|---|---|---|---|---|---|
| As pre-registered | +0.041 | -0.084 to +0.165 | -0.113 | **Yes** | 44% |
| Fat-tail fit, as published | -0.010 | -0.086 to +0.066 | -0.113 | Yes | |
| Fat-tail fit, factor put back (v2) | -0.010 | -0.103 to +0.084 | -0.113 | Yes in v2, but this range is not reliable | |
| **Fat-tail fit, random-sign test (v3)** | -0.010 | **-0.127 to +0.124** | -0.113 | **No** (p 0.16) | 29% (simulated; the OLS test scores 34% on the same basis) |
| Two groups of days, per +10bp | -0.015% | -0.49% to +0.46% | -0.27% | **No** | 23% |

- **Why it is INCONCLUSIVE (v4):** the two fits disagree on the one thing a kill needs. The plain fit rules out a doubling (lower end **-0.084** against **-0.113**). The fat-tail fit does not (**-0.127**), and the data are clearly fat-tailed (nu 2.9). v3 kept the kill because the pre-registered fit is the plain one.
- **Without 2008-09** (246 days) the plain fit barely rules it out: -0.111 to +0.123. The fat-tail fit gives -0.148 to +0.097. Source: `../2026-12-hike-and-equities/run/check_sign_blocks.py`, output `outputs/posthoc_sign_blocks.json` in that study.
- **What this does not say:** there is still no evidence that supply-driven inflation makes stocks react more. The best estimates are +0.041 and -0.010.
- **Not ruled out:** a reaction half as large again in supply periods (an interaction of -0.057).

**H4, stress rises more after hikes in supply-driven periods.** The mark is +0.05 on the NFCI and +15bp on high-yield spreads.

| Outcome | Hikes and cycles | Estimate | 90% range, hike by hike | 90% range, grouped by hiking cycle | Ruled out? |
|---|---|---|---|---|---|
| NFCI, 8 weeks | 52 hikes, **7 cycles** | -0.029 | -0.060 to +0.002 | -0.082 to +0.024 | **Yes**, both ways |
| HY spread, 20 sessions | 45 hikes, 6 cycles | -5.5bp | -21.4bp to +10.4bp | **-31.3bp to +20.3bp** | **Not once hikes are grouped by cycle** |

- **Why group by cycle:** hikes in the same cycle share the same economy, so 52 hikes are closer to 7 pieces of evidence than to 52.
- **Chance of finding the NFCI effect:** **83%** counting each hike, but only about 45% grouped by cycle. The kill rests on the range, which excludes +0.05 either way. The fat-tail range agrees (v3: -0.068 to +0.007).

Kill basis: fw-2026-12-hiking-into-supply-h3-markets | smallest effect that matters -0.113 (stocks hurt twice as much) | 90% range -0.084 to +0.165 (plain fit), -0.127 to +0.124 (fat-tail fit) | chance of finding it 44%

The line above does not support a kill, which is why the verdict is inconclusive.

Kill basis: fw-2026-12-hiking-into-supply-h4-stress-after-hikes | smallest effect that matters +0.05 on the NFCI at 8 weeks | 90% range -0.060 to +0.002 | chance of finding it 83%

## Skills and routes

All three skills are installed in this environment and were run through the Skill tool: `small-sample-truth` (H2 and the H4 regime counts), `tail-audit` (every H3 and H4 regression, using the hike-and-equities helpers), and `chart-pack` (the six exhibits, rendered with the house_charts library vendored in `catch/catchlib/`).
