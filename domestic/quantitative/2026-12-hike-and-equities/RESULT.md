Version: v4, 2026-12-25

# Does the hike hurt stocks? Results

Run 2026-12-01. Pre-registration: `PREREGISTRATION.md`, commit **7470295**, made before any H5-H8 outcome was computed. This is a follow-on to `domestic/quantitative/2026-11-peak-hawk-or-2018/`. Status: **interim**; the 9 Dec read-out and the 4- and 8-week checks are pending.

**What v4 changes** (v3 is frozen at [versions/v3/RESULT.md](versions/v3/RESULT.md); reasons in [REVISIONS.md](REVISIONS.md) and [the last section](#related-meetings-and-the-payrolls-kill-added-25-dec-2026-post-hoc)):
- **H5: WEAK -> INCONCLUSIVE.** Its one significant p-value, 0.040, assumed that Fed meetings are unrelated to each other. Letting neighbours be related gives 0.05 to 0.12.
- **"Payrolls matter more now" stays KILLED.** Both fits rule out a rise of 3bp, checked with the corrected test.

**What v3 changed** (v2 is frozen at [versions/v2/RESULT.md](versions/v2/RESULT.md); reasons in [REVISIONS.md](REVISIONS.md) and [the fat-tail section](#the-fat-tail-fit-fixed-added-25-dec-2026-post-hoc)):
- **The fat-tail p-values are fixed.** Putting the missing factor back was not enough, which corrects v2's reading. Every t-fit p below now comes from a random-sign test; the old value is shown beside it.
- **H8: WEAK -> INCONCLUSIVE.** Its WEAK needed one significant fit, and now neither is (0.12 and 0.064).
- **H5 stayed WEAK in v3.** Its slope was still significant in the fat-tailed fit, but at 0.040, not below 0.001.

**What v2 changed** (v1 is frozen at [versions/v1/RESULT.md](versions/v1/RESULT.md); reasons in [REVISIONS.md](REVISIONS.md)):
- **H6: HOLDS -> WEAK.** The gap between real yields and breakevens is not a Fed-day effect, and its pass does not survive a calibrated p.
- **9 Dec reads: supported -> prior-only.** Read (c) is still a HIT. One hit on one day, from a rule with a known base rate, is not support, and the study's own deciding check is due around 5 Feb 2027.
- No pre-registered number was recomputed or replaced. The new evidence is in the dated post-hoc sections at the end.

**The debate, as relayed in the brief and unverified:**
- **"It will hurt":** one camp says the risk is a "hawkish hike" with tough guidance.
- **"Not as bad":** another camp says strong earnings will offset it. The figure relayed for this camp is S&P earnings +21% y/y. FactSet's latest issue (20 Nov 2026) shows Q3 2026 blended growth of **32.9%**, so the +21% does not match that measure and is left unverified.

## H5 Surprise, not hike

```
VERDICT: INCONCLUSIVE (v4, 25 Dec 2026; v1 to v3 said WEAK, confidence 55%)
Claim: on FOMC days the S&P reacts to the path surprise (2y move), and the hike itself adds nothing
Method: fomc-reaction framing; OLS-HAC r_SPX = a + b d2y + c Hike + d Hike x d2y; tail-audit (t-fit)
Data: 262 scheduled FOMC decision days 1994-02-04 to 2026-10-28 (51 hikes), FRED DGS2, Yahoo ^GSPC, run 2026-12-01 | Trials counted: 27 (ledger)
```

| Coefficient | OLS-HAC (p) | t-fit (p; v1 and v2 value) | BH p | Tail-audit |
|---|---|---|---|---|
| b, d2y (% S&P per bp) | **-0.0164** (0.46) | **-0.0339** (**0.040**; was <0.001) | 0.68 | WEAK |
| c, Hike dummy (%) | -0.054 (0.79) | -0.103 (0.41; was 0.37) | 0.79 | WEAK |
| d, Hike x d2y | -0.035 (0.28) | -0.033 (0.074; was 0.03) | 0.56 | WEAK; v3: no effect found in either fit |

- **Conclusion:** the hike itself adds nothing measurable. The Hike dummy is about **-0.05%** and far from significant in both fits. The surprise slope is negative in both fits but significant only once fat tails are modelled (nu = **2.9**, so tails are very heavy), and then only just (p **0.040** in v3). On the pre-registered rule that was WEAK, not HOLDS. **v4: INCONCLUSIVE.** With related meetings allowed for, neither fit is significant ([details](#related-meetings-and-the-payrolls-kill-added-25-dec-2026-post-hoc)).
- **Sizing number for 9 Dec:**
  - **About -0.16% of S&P per +10bp of 2y surprise** (OLS; 90% interval -0.53% to +0.20%), or **-0.34%** in the t-fit.
  - On hike days the slope is steeper: about **-0.52%** per +10bp (OLS) and **-0.67%** (t-fit). The interaction is not significant after BH, so this is descriptive.
- **Lowest-weight (most influential) days:** 2008-03-18, 2008-12-16, 2011-08-09, 2007-12-11, 2009-01-28, 2023-03-22.
- **Would change if:** a Kuttner-style futures surprise (not available historically here) gives a different slope. It is checked on **9 Dec 2026**, when the realised S&P move is compared with the -0.16% to -0.34% per 10bp band.
- **Rival explanation:** the 2y move also carries non-Fed news on FOMC days (end-of-day data). Part of the slope may reflect growth news rather than the policy path.
- **Next:** score read (b) on 9 Dec with this slope.

## H6 Channel: real yields vs breakevens

```
VERDICT: WEAK (v2, 25 Dec 2026; v1 said HOLDS, confidence 65%)
Claim: FOMC-day equity reactions are more negative when the 10y move is carried by real yields than by breakevens
Method: fomc-reaction 10y split; OLS-HAC r_SPX = a + bR dDFII10 + bB dT10YIE; Wald test bR - bB; tail-audit
Data: 190 scheduled FOMC days 2003-01-29 to 2026-10-28, FRED DFII10 and T10YIE, run 2026-12-01 | Trials counted: 27 (ledger)
```

| | OLS-HAC | t-fit |
|---|---|---|
| bR, real yield (% S&P per bp) | **-0.019** (p 0.20) | -0.024 (p 0.072; was 0.002) |
| bB, breakeven (% S&P per bp) | **+0.064** (p 0.11) | +0.043 (p 0.21; was 0.03) |
| **bR - bB** | **-0.083** (p **0.012**, BH **0.075**) | **-0.067** (p **0.023**; was 0.0003) |

- **Conclusion (v2):** the gap has the claimed sign, but it is not a Fed-day effect.
  - **Ordinary days show it too:** the gap is **-0.068** on 5,738 non-FOMC days, against **-0.083** on FOMC days. The extra gap on FOMC days is **-0.015** (p **0.69**).
  - **The pass was narrow.** H6 needed a raw p of 0.0167 or less to clear BH. The published p is 0.0125, but the test rejects too often on data with no gap. The calibrated p is **0.019 to 0.026**, which misses.
  - **Neither slope is significant alone** in the main fit, per +10bp: real yield **-0.19%** (90% range -0.43% to +0.06%), breakeven **+0.64%** (90% range -0.02% to +1.30%).
  - Details: [the H6 recheck](#h6-recheck-calibrated-p-and-ordinary-days-added-25-dec-2026-post-hoc).
- **Would change if:** on **9 Dec** a move with at least 60% of the 10y in real yields comes with S&P **up** more than 1%.
- **Rival explanation:** breakevens rise on growth news, so the breakeven coefficient may be capturing good-news days rather than an inflation channel.
- **Next:** read (b) on 9 Dec uses the real-yield share of d10y.

## H7 Earnings offset

```
VERDICT: INCONCLUSIVE | confidence 50%
Claim: after hawkish FOMC surprises (d2y >= +5bp), 63-session S&P returns are higher when FactSet earnings momentum is above its median
Method: small-sample-truth; beta-binomial (uniform prior), clusters within 21 sessions, expanding-median split
Data: FactSet Earnings Insight weekly (2011-04 to 2026-11, forward EPS rebuilt), 17 events 2014-03-19 to 2026-06-17, run 2026-12-01 | Trials counted: 27 (ledger)
```

**Effective N = 17** (no events fell within 21 sessions of each other): **10** above-median, **7** below. 7 is under 8, so the result is **INCONCLUSIVE by rule**.

Descriptive only:

| Split | Above median: S&P up 63 sessions later | Below median | P(above > below) | 90% interval of difference |
|---|---|---|---|---|
| FactSet earnings momentum (primary) | **8/10** (posterior 0.75) | **5/7** (0.67) | 0.66 | -0.23 to +0.40 |
| guidance_breadth (robustness) | 10/14 | 3/3 | 0.26 | -0.40 to +0.25 |
| Momentum, full-sample median (look-ahead) | 8/10 | 5/7 | 0.67 | -0.23 to +0.41 |

Every event is listed in `outputs/h7_events.csv`.

- **Conclusion:** too few hawkish surprises to test the earnings-offset view. Descriptively, stocks rose afterwards in most cases either way (13 of 17).
- **Would change if:** the pre-registered 4- and 8-week reads (issues around **8 Jan** and **5 Feb 2027**) show the FactSet momentum staying positive after 9 Dec. That is one more event, not a test.
- **Rival explanation:** the market rose after most 2014-2026 hawkish surprises regardless of earnings, so any split mostly measures the bull market.
- **Next:** score (c) vs (d) at 4 and 8 weeks after 9 Dec.

## H8 Credit transmission

```
VERDICT: INCONCLUSIVE (v3, 25 Dec 2026; v1 and v2 said WEAK, confidence 55%)
Claim: hawkish FOMC surprises widen HY credit spreads over the following 20 sessions
Method: OLS-HAC dHY OAS(t, t+20] on FOMC-day d2y; CCC-BB secondary; tail-audit
Data: 238 scheduled FOMC days 1997-02-05 to 2026-10-28, ICE BofA OAS rebuilt (pack), run 2026-12-01 | Trials counted: 27 (ledger)
```

| | OLS-HAC (p, BH) | t-fit (p; v1 and v2 value) | Tail-audit |
|---|---|---|---|
| HY OAS, bp per bp of d2y | **+1.62** (0.12, BH 0.36) | **+0.86** (**0.064**; was 0.004) | WEAK |
| CCC minus BB, bp per bp | +0.83 (0.57, BH 0.69) | -0.15 (0.80; was 0.74) | **KILLED** (sign flips) |
| FOMC-day credit-to-equity beta, bp HY per +1% S&P | **-1.42** (0.10) | -0.85 (0.14; was 0.013) | WEAK |

- **Conclusion:** a +10bp hawkish surprise has gone with roughly **+9bp to +16bp** of HY widening over the next 20 sessions. It is significant in neither fit (v3: p 0.12 and 0.064), and the tails are extreme (nu about 2.1; the lowest-weight days are 2008-09 crisis meetings). The quality spread (CCC minus BB) shows nothing. On the day itself, a 1% S&P fall has gone with about **1 to 1.4bp** of HY widening, also significant in neither fit.
- **Why not KILLED (v3):** both 90% ranges still contain the smallest effect that matters, +15bp per +10bp, and the pre-registered OLS test would have found it only about **41%** of the time. Details: [H8 in the last section](#the-fat-tail-fit-fixed-added-25-dec-2026-post-hoc).
- **The WEAK in the tail-audit column** is the pre-registered label. It now comes only from the slope changing size between the fits.
- **Would change if:** HY OAS widens by **15bp or more** by 16 Dec 2026 (read (c)), or over the 20 sessions to about **8 Jan 2027**, after a hawkish 9 Dec.
- **Rival explanation:** 2008-09 drives the OLS slope. Outside crises, FOMC surprises barely move credit.
- **Next:** read (c) on 9 Dec plus 5 sessions.

**False-discovery check:** Benjamini-Hochberg at q = 0.10 across the six H5-H8 p-values. As pre-registered, H6's difference passed (BH 0.075) and every other BH p was above 0.36. **With a calibrated p for H6 (BH 0.12 to 0.15), no test in the H5 to H8 family survives** (v2, post-hoc). v3 does not change this: the check uses the OLS p-values, not the t-fit ones.

## Data-surprise map (section 4; run 2026-12-01, before this week's releases)

2y move per 1-sigma surprise (`surprise_z_rolling36`), on release days, with HAC errors:

| Release | Last 36 months (bp) | 90% interval | Prior 36 months | Rank now (prior) | "Matters more now"? |
|---|---|---|---|---|---|
| Unemployment rate | **-6.8** | -10.9 to -2.7 | -4.1 | **1** (2) | WEAK |
| Nonfarm payrolls | **+5.0** | +1.8 to +8.2 | **+14.9** | 2 (1) | **KILLED** (smaller now) |
| Core CPI m/m | **+4.4** | +2.5 to +6.2 | +3.1 | 3 (5) | WEAK |
| CPI m/m | +4.3 | +2.0 to +6.6 | +3.2 | 4 (3) | WEAK |
| ISM manufacturing | +3.3 | +1.2 to +5.4 | +2.1 | 5 (8) | WEAK |
| ISM services | +3.2 | +1.0 to +5.3 | +3.1 | 6 (4) | WEAK |
| JOLTS openings | +3.1 | +2.1 to +4.2 | +0.6 | 7 (9) | HOLDS on the raw test (p 0.019), **not after BH (0.17)** |
| CPI y/y | +3.1 | +1.2 to +5.1 | +2.9 | 8 (6) | WEAK |
| Core CPI y/y | +2.8 | +0.6 to +5.0 | +2.9 | 9 (7) | KILLED |

![Data-surprise map](outputs/data_surprise_map.png)

**What moves the 2y now:** the jobs report, led by the **unemployment rate** (-6.8bp per 1-sigma; 1 sigma is about 0.10pp), then core CPI. Payrolls matter about a third as much as in 2020-23. Fitted together on the same day, unemployment keeps -5.9bp (p 0.009) while payrolls fall to +4.0bp (p 0.055). Robustness: t-fit and drop-largest slopes are within about 1.6bp of OLS for every release (`outputs/data_surprise_map.csv`).

**Expected moves this week** (consensus from the pack; 10y = 0.74 x 2y, the 2026 daily beta):

| Release (US date) | Consensus | 1 sigma | 2y per 1-sigma beat | 10y |
|---|---|---|---|---|
| JOLTS (1 Dec, 10:00 ET) | 7.49M | about 331k | **+3.1bp** | +2.3bp |
| ISM manufacturing (1 Dec, 10:00 ET) | 55.2 | about 1.2 pts | **+3.3bp** | +2.5bp |
| ISM services (3 Dec, 10:00 ET) | 54.5 | about 1.7 pts | **+3.2bp** | +2.4bp |
| Nonfarm payrolls (4 Dec, 08:30 ET) | 92k | about 73k | **+5.0bp** | +3.7bp |
| Unemployment rate (4 Dec, 08:30 ET) | 4.1% | about 0.10pp | **-6.8bp** (if higher) | -5.1bp |

Actuals are appended to `outputs/surprise_log.csv` after each release with `run/append_release.py`. **None has been appended yet.**

## Release log (added 6 Dec 2026)

Appended with `run/append_release.py` to `outputs/surprise_log.csv`.
- **Units checked against the pack:** payrolls and JOLTS are in jobs (for example "92.00K" is stored as 92000), the unemployment rate in percent, and ISM in index points.
- **z scaling:** z = surprise / SD of the trailing 36 surprises, as in the pack.
- **Predictions** use the current-window fits.

| Release (4 Dec 2026, 08:30 ET) | Actual | Consensus | z | Predicted 2y move | Actual 2y move |
|---|---|---|---|---|---|
| Nonfarm payrolls (Nov) | **-6,000** | 92,000 | **-1.34** | **-5.6bp** | pending (DGS2 not yet published) |
| Unemployment rate (Nov) | **4.0%** | 4.1% | **-0.96** | **+8.0bp** | pending (DGS2 not yet published) |

Source for both actuals: provided by the user as verified (BLS via CNBC, Fox and Stock Analysis). They were not independently fetched in this session.

**Same-day comparison** (`run/joint_check.py`, `outputs/joint_check_2026-12-04.json`)
- **Payrolls and unemployment came out together,** so there is one 2y move for both.
- **Sum of the two per-indicator predictions:** **+2.4bp**. Each includes its own intercept, so the sum counts an intercept twice.
- **Joint fit** (unemployment -5.9bp, payrolls +4.0bp per 1-sigma; intercept +0.9bp; n = 35): predicts **+1.2bp**, or +0.3bp without the intercept. The dovish payrolls miss and the hawkish drop in unemployment roughly cancel.
- **Actual 4 Dec DGS2 change:** pending. FRED has DGS2 only through 3 Dec (4.86%). Rerun `run/joint_check.py` and `run/append_release.py` to fill it.
- **Not in the model:** the revisions (-78k to September plus October) and wages (+3.0% y/y), both as provided by the user. A model that only sees the headline surprises cannot pick these up, so the actual move may differ from both predictions for these reasons.

**Not appended: JOLTS (Oct), ISM manufacturing (Nov), ISM services (Nov).** None could be confirmed from a primary source in this session:
- **BLS:** the October JOLTS release returned HTTP 403 to this environment.
- **ISM:** the report pages redirect to a member login.

Secondary reports put the figures at 7.739M, 55.4 and 55.8. They are recorded here as **unconfirmed** and are not in the log.

## Data-surprise map: December FOMC refresh (added 9 Dec 2026)

```
VERDICT: WEAK | confidence 40%
Claim: the unemployment rate matters more for the 2y now than in Dec 2020 - Nov 2023 (and payrolls less)
Method: per-release event regression, d2y on 1-sigma surprise, current vs prior 36 months; same-day joint fit; one out-of-sample jobs day (data-surprise-map | tail-audit | small-sample-truth)
Data: fits from the 1 Dec run (pack consensus, Investing.com); FRED DGS2/DGS10 to 2026-12-08, pulled 2026-12-09 22:28 UTC | Trials counted: 29 (ledger)
```

| | Unemployment rate | Nonfarm payrolls | 4 Dec jobs day |
|---|---|---|---|
| 2y per 1-sigma, last 36m (prior) | **-6.8bp** (-4.1) | +5.0bp (**+14.9**) | joint call **+1.2bp** |
| Verdict "matters more now" | WEAK (p 0.69) | **KILLED** | actual **-7.0bp** |

![Data-surprise map, December refresh](outputs/data_surprise_map_dec.png)

**Not refit.** The release regressions need the consensus history in the user's pack, which is not attached in this session, so the 1 Dec fits stand unchanged. This refresh adds only FRED-based pieces (`run/surprise_map_dec_refresh.py`).

**Out-of-sample: 4 Dec jobs report** (one event, not a test)
- Surprises: payrolls z **-1.34** (dovish), unemployment z **-0.96** (4.0% vs 4.1%, hawkish).
- Predictions logged before the 2y printed: payrolls-only **-5.6bp**, unemployment-only **+8.0bp**, joint **+1.2bp**.
- **Actual: 2y -7.0bp, 10y -7.0bp.** Only the payrolls-only call got the sign; the joint model missed by **8.2bp**; the unemployment-only call missed by **15.0bp**.
- So the market traded the payrolls miss (and, plausibly, the -78k revisions the model cannot see), not the unemployment drop. That cuts against the map's headline ranking. Confidence in "unemployment matters most" is lowered from the 1 Dec read; one day cannot overturn 35 events.

**Usage line** (2y per 1-sigma beat, current window; 10y = **0.75** x 2y, 2026 daily beta to 8 Dec, se 0.035, was 0.74):

| Rank | Release | 2y per 1-sigma | 90% interval | t-fit | Drop largest | Implied 10y |
|---|---|---|---|---|---|---|
| 1 | Unemployment rate (higher) | **-6.8bp** | -10.9 to -2.7 | -5.9 | -6.9 | -5.1bp |
| 2 | Nonfarm payrolls | **+5.0bp** | +1.8 to +8.2 | +4.1 | +6.3 | +3.7bp |
| 3 | Core CPI m/m | **+4.4bp** | +2.5 to +6.2 | +4.1 | +4.4 | +3.3bp |
| 4 | CPI m/m | +4.3bp | +2.0 to +6.6 | +4.1 | +5.2 | +3.2bp |
| 5 | ISM manufacturing | +3.3bp | +1.2 to +5.4 | +3.3 | +4.8 | +2.5bp |
| 6 | ISM services | +3.2bp | +1.0 to +5.3 | +2.5 | +3.4 | +2.4bp |
| 7 | JOLTS openings | +3.1bp | +2.1 to +4.2 | +3.1 | +3.7 | +2.4bp |

Full table, including CPI y/y and core CPI y/y,: `outputs/surprise_map_dec_refresh.csv`.

**For the 27 Jan 2027 meeting:** the releases in between (November CPI, the December jobs report, ISM, JOLTS) are the ones above. Their dates and consensus were not verified in this session; take them from the BLS, BEA and ISM schedules. The December SEP added +50bp to the 2027 median dot, so sensitivities fitted on Dec 2023 - Nov 2026 may not carry into a hiking regime.

- **Would change if:** the December jobs report again moves the 2y with the payrolls surprise against the unemployment surprise (two of two would justify re-opening the ranking); or a refit with the pack, once attached, moves the unemployment slope inside -4bp.
- **Rival explanation:** revisions, not the headline payrolls number, drove 4 Dec; a model with a revisions term might still rank unemployment first.
- **Next:** attach the pack and rerun `run/surprise_map.py` with the window extended to Dec 2026; add a revisions surprise when the payroll-revisions pack arrives.

## 9 Dec priced path and read-out

**Priced path,** ZQ mid quotes, delayed, 1 Dec 2026 07:20 UTC (before this week's data); EFFR 3.88:

| Meeting | P(hold) | P(+25) | P(+50) | Implied rate | Cumulative |
|---|---|---|---|---|---|
| 9 Dec 2026 | 0% | **94%** | **6%** | 4.146 | +26.6bp |
| 27 Jan 2027 | 33% | 67% | 0% | 4.313 | +43.3bp |
| 17 Mar 2027 | 29% | 71% | 0% | 4.490 | +61.0bp |
| 28 Apr 2027 | 73% | 27% | 0% | 4.558 | +67.8bp |

End-2027 implied: 4.600 (4.465 on 25 Nov). Pricing has drifted hawkish since the peak-hawk study.

**Read-out: PENDING.** `run/score_dec9.py` scores the pre-registered reads after the 9 Dec close: (a) priced in, (b) guidance shock, (c) growth scare, (e) misattribution, and the falsifier. Read (c)'s HY leg completes 5 sessions later. A fresh ZQ snapshot on 8 Dec is also pending, as is the December vs October `statement-delta`.

## Bottom line: does the hike hurt stocks, and through which channel?

**The 25bp itself does not.** Since 1994 the hike dummy adds nothing, and a fully priced hike should leave stocks to other news.

**The risk is a hawkish surprise. That real yields carry it on Fed days in particular is not shown (v2).**
- Stocks lose about **0.2% to 0.3% per +10bp** of 2y surprise (more on hike days, about 0.5% to 0.7%).
- A real-yield move goes with worse stock returns than a breakeven move, but the same gap shows on ordinary days, so it says nothing special about the Fed. **With a calibrated p, no test in the H5 to H8 family survives the false-discovery check.**
- **Credit amplification is not settled (v3).** The slope points to wider spreads, but neither fit is significant. The earnings-offset argument cannot be tested on this history (N = 17, with 7 in one group).

**For 9 Dec:**
- **Mostly priced:** a +25bp with in-line guidance is about 94% priced, and should be noise.
- **Guidance shock:** a hawkish dot or guidance shift worth +10bp on the 2y, mostly through real yields, maps to roughly **-0.2% to -0.7%** on the S&P.
- **Not 2018-scale:** that is not a 2018-style hit on its own.

## Ledger and deviations

`outputs/ledger.csv`: 27 rows at the 1 Dec run (v2 adds 11 post-hoc rows, v3 adds 14, v4 adds 8). These are the H5-H8 tests and tail-audits, the superseded first H7 run, the nine release tests, the two joint fits and the beta. Killed: CCC-BB transmission (sign flip in the t-fit), "payrolls matter more now", "core CPI y/y matters more now".

**Deviations from PREREGISTRATION.md**
1. **H7 input rebuilt.** The pack's `fwd_12m_eps` is **0% filled from 2018 to 2023**. The first H7 run used it as provided, which gave momentum of exactly 0 for 12 of 17 events and a false +99% jump. That run is invalid; it is kept in the ledger as superseded (it was INCONCLUSIVE with groups 2 / 15).
   - **Rebuild:** forward EPS was rebuilt the way FactSet defines it, as the previous session's S&P 500 close / parsed forward P/E. The previous-session close matches `spx_close_used` exactly in 90% of 222 issues; rebuilt vs pack values differ by a median 0.15% (max 2.6%).
   - **Effect:** the verdict (INCONCLUSIVE) is the same before and after.
2. **"Matters more now" is sign-adjusted.** Each release's slope is multiplied by the sign of its full-sample slope, so a more negative unemployment slope counts as "more". The pre-registered text said only "current b above prior b".
3. **JOLTS** passes the pre-registered z rule but not BH within the release family. Both are reported.
4. **FOMC calendar parsing:**
   - cross-month meetings ("Jan/Feb 31-1") are dated on their second day;
   - the 2003-09-15 special session (no statement) is excluded;
   - 40 unscheduled meetings and conference calls are listed in `outputs/unscheduled_meetings.csv`.
5. **Shared caches.** The FRED and Yahoo files under `data/raw/` were refreshed to 30 Nov, append-only (verified: no historical value changed). The S&P cache keeps 1950+ for the peak-hawk study.

## Data stamp and limitations

**Data stamp**
- FRED (DGS2, DGS10, DFII10, T10YIE, DTB3, DFF) to 30 Nov 2026; Yahoo ^GSPC to 30 Nov 2026.
- The pack: FactSet to 20 Nov 2026, ICE OAS to 27 Nov 2026, consensus to 1 Dec 2026.
- ZQ quotes: 1 Dec 2026, 07:20 UTC.

**FactSet parse check:** 20 random values, **20 matched** the source text (0% error; upper bound about 14%). No PDFs were downloaded.

**Limitations**
- End-of-day data mixes other news into every event.
- The 2y move is a proxy for the path surprise.
- The consensus is Investing.com's.
- CRWV credit is context only and not used.
- ALFRED vintages were not available.

## 9 Dec scoring (added 9 Dec 2026, after the close; pre-registered rules unchanged)

**Status: partial.**

- **Scored now:** the decision, statement and dots (federalreserve.gov), plus the equity legs (Yahoo closes cross-checked against Interactive Brokers for RSP).
- **Pending (official):** FRED has not yet published DGS2, DGS10, DFII10 or T10YIE for 8 or 9 Dec.
- **No verified 2y intraday source was reachable:**
  - the CBOT 2-year yield index: no market-data permission;
  - the micro 2-year yield future: one trade all day, before 2 pm;
  - the Treasury's daily yield curve page: blocked by this environment's network policy.
- So **d2y is left pending.** The 10y move below is labelled provisional.

### What the Fed did (verified from federalreserve.gov)

- **Decision:** **+25bp to 4.00-4.25%** ("4 to 4-1/4 percent"). Interest on reserves goes to **4.15%** from 10 Dec.
- **Vote:** **12-0, no dissents.** In October the vote was 10-2, with Cook and Hammack dissenting in favour of a hike.
- **SEP median fed funds rate** (Table 1; the midpoints are the 1/8-point dot values consistent with the rounded medians):

| End of | December SEP | September SEP | Change |
|---|---|---|---|
| 2026 | **4.1** (4.125) | 4.1 (4.125) | 0 |
| 2027 | **4.6** (4.625) | 4.1 (4.125) | **+50bp** |
| 2028 | **4.1** (4.125) | 3.9 (3.875) | **+25bp** |
| 2029 | 3.6 (3.625) | 3.6 (3.625) | 0 |
| Longer run | **3.4** | 3.2 | +0.2 |

- **Other medians, December vs September:**
  - core PCE inflation 2027: **2.7** vs 2.5;
  - GDP growth 2026: **2.9** vs 2.3;
  - unemployment 2027: 4.2 vs 4.1.
- **Sources:** `data/raw/fomc_statements/` (statement, implementation note and SEP Table 1 text extracts, 28 Oct, 16 Sep and 9 Dec).

### Statement-delta (December vs October)

| Section | October | December | Score | Why it matters |
|---|---|---|---|---|
| Decision | "maintain ... at 3-3/4 to 4 percent" | "raise ... by 1/4 percentage point to 4 to 4-1/4 percent" | +2 | Hike; but about 94% priced on 1 Dec, and the December ZQ barely moved (below) |
| Economy | "expanding at a strong pace ... Job gains have kept pace with the workforce" | unchanged, word for word | 0 | No change despite the -6k payrolls print |
| Inflation and guidance | "The accumulation of more information will help the Committee determine the policy stance appropriate to ensure a timely return..." | "Today's policy action will help support a timely return..." | -1 | Drops the wait-and-see sentence, and adds no further-firming language. Read alone, a hike with no signal of more |
| Vote | 10-2 (two hawkish dissents) | 12-0 | 0 | The dissenters got their hike; mechanical |

- **Net statement score:** +1, mostly the priced hike. **IN LINE** on the statement.
- **The hawkish news was in the SEP,** not the statement: the 2027 median dot went up 50bp.
- **Historical analogues:** the repo has no dataset of statement wording changes, so none are quoted.

### Fed funds futures (Kuttner surprise)

- **Deviation:** the 8 Dec ZQ snapshot was not taken. Instead this uses the last trades in the hourly bars from Interactive Brokers (delayed): the 18:00 UTC bar close (pre-release) vs the 20:00 UTC bar close (post-release).
- **December contract:** 95.9300 to 95.9325, i.e. **-0.25bp**, or **-0.35bp** after scaling by 31/22. The +25bp was fully priced.
- **February contract** (reads the 27 Jan meeting): 95.685 to 95.675, so **+1.0bp**. A small hawkish move in the near path.

### Market reaction (9 Dec close vs 8 Dec close)

| Leg | Move | Source |
|---|---|---|
| d2y | **pending** | FRED DGS2 (no verified intraday source) |
| d10y | **about -6.7bp, provisional** (5.004 to 4.937) | CBOE 10-year yield index via Yahoo (^TNX), last 14:59 ET; FRED DGS10 pending |
| dDFII10 / dT10YIE | **pending** | FRED |
| S&P 500 | **+0.01%** (7257.08 to 7258.06) | Yahoo ^GSPC |
| RSP | **+0.23%** (217.78 to 218.28) | Yahoo; IBKR daily bars agree |
| AI suppliers (16, equal weight) | **+3.97%** | Yahoo; `outputs/dec9_cross_section.csv` |
| AI suppliers minus RSP | **+3.74pp** | |
| All 20 AI-chain names minus RSP | **+2.60pp** | robustness |
| Hyperscalers (MSFT, META, AMZN, GOOGL) | **-1.71%** (MSFT -3.98%) | |
| HY OAS, 5 sessions | **pending** to 16 Dec | FRED / ICE |

**Cohort split:**
- **Leaders:** MU **+11.1%**, the neoclouds +6.6% (NBIS +8.2%, IREN +7.0%, CRWV +4.6%).
- **Optics:** +2.8%. **Compute semis:** +2.8% (NVDA +2.3%).
- **Hyperscalers:** -1.7%.
- **Confounders:** name-specific news (earnings, guidance, deals) was not checked. A split this wide on a quiet index day is more likely company news than the Fed.

### Pre-registered reads

| Read | Rule | Result |
|---|---|---|
| (a) Priced in | abs(d2y) < 5bp **and** 2027 dot unchanged at 4.125 | **MISS.** The dot moved to 4.625, which fails the rule whatever d2y turns out to be |
| (b) Guidance shock | d2y >= +5bp, with >= 60% of d10y from real yields (d10y > 0) | **Provisional MISS.** The 10y fell (about -6.7bp, provisional), so the d10y > 0 condition fails. Confirm with FRED DGS2, DGS10 and DFII10 |
| (c) Growth scare | dT10YIE < 0 **and** HY OAS +15bp within 5 sessions **and** 2s10s flattens | **PENDING** (FRED breakeven and 2y; the HY leg completes 16 Dec) |
| (e) Misattribution | AI cohort minus RSP < -2pp **and** abs(RSP) <= 0.5% | **MISS.** The AI suppliers *outperformed* RSP by +3.74pp |
| Falsifier | abs(d2y) < 5bp **and** S&P < -2% **and** RSP < -1.5% | **Not triggered.** S&P +0.01%, RSP +0.23% |

- **No read hit.** The hawkish news (+50bp on the 2027 dot) did not show up as a hawkish market reaction:
  - stocks were flat;
  - the 10y fell, provisionally;
  - the Feb fed funds contract priced only about +1bp more.
- That pattern is closest to "the dots are discounted". It is not one of the pre-registered reads.

### Expected vs actual S&P (H5 slope x d2y)

- **H5 slope:** **-0.016% per bp** (OLS) and **-0.034% per bp** (Student-t fit). The tail-audit label is WEAK.
- **Expected move:** pending d2y. For any d2y between -10bp and +10bp, the expected S&P move lies between **-0.34% and +0.34%**.
- **Actual:** **+0.01%.** So the actual is inside the expected range unless the 2y moved by more than about 10bp, which the flat Feb contract makes unlikely.
- **Scoring:** this will be scored exactly once DGS2 for 9 Dec is on FRED (`run/score_dec9.py --dot2027 4.625`).

### 4 Dec jobs day, filled (supersedes the 6 Dec rows)

- **DGS2:** 4.86% (3 Dec) to **4.79%** (4 Dec), so the 2y moved **-7bp**.
- **Logging:** two new rows were appended to `outputs/surprise_log.csv` with `run/supersede_release.py`, marked "supersedes 2026-12-06 row". The old rows are untouched.

| | Predicted | Actual |
|---|---|---|
| Payrolls alone | -5.55bp | -7bp |
| Unemployment alone | +7.98bp | -7bp |
| Sum of both | +2.43bp | -7bp |
| Joint fit | **+1.2bp** | **-7bp** |

- **The joint fit missed by about 8bp, and in sign.** On the day the market traded the payrolls miss (and the -78k revisions, which the model does not see), not the drop in unemployment.
- That fits the first-print study's P5 result: in 2023-26 the payroll effect has not faded.

### Housekeeping in this update

- **Scorer cache:** `run/score_dec9.py` now caches its short Yahoo refresh in `data/raw/yahoo_dec9/`. The earlier code overwrote the long shared caches (S&P from 1950, RSP, CRWV) with October-onward data; those were restored from git.
- **FRED caches:** `common.fred()` now merges a refresh into the existing cache. Some FRED series (the ICE OAS) serve only a rolling 3-year window, and a plain refresh dropped the oldest rows.
- **Joint check:** `run/joint_check.py` now reads the latest row per indicator (`keep="last"`), so it uses the superseding rows.

### Still to do

- When FRED publishes 9 Dec, rerun `run/score_dec9.py --dot2027 4.625` for d2y, real vs breakeven and the 2s10s, plus reads (a)-(c) formally.
- On 16 Dec: the HY 5-session leg of (c).
- On 8 Jan and 5 Feb 2027: the (c) vs (d) FactSet reads.
- By 27 Jan 2027: the reversal check.

## 9 Dec scoring, completed with FRED (added 11 Dec 2026; rules unchanged, earlier section not edited)

`run/score_dec9.py --dot2027 4.625` was rerun on 11 Dec after FRED published 9 Dec (`outputs/dec9_scoring.json`).

| Leg (9 Dec vs 8 Dec close) | Move | Source |
|---|---|---|
| d2y | **-5bp** (4.83 to 4.78) | FRED DGS2 |
| d10y | **-9bp** (5.01 to 4.92) | FRED DGS10 |
| Real 10y (DFII10) | **-7bp** (2.88 to 2.81): **78%** of the 10y fall | FRED |
| 10y breakeven (T10YIE) | **-2bp** (2.13 to 2.11) | FRED |
| 2s10s | **-4bp** (flattened) | derived |
| S&P 500 / RSP | +0.01% / +0.22% | Yahoo |
| HY OAS | +5bp so far (3.60 on 8 Dec to 3.65 on 9 Dec); the 5-session window ends 16 Dec | FRED / ICE |

The provisional 10y in the 9 Dec section (-6.7bp, CBOE ^TNX) understated the FRED move (-9bp).

| Read | Formal score |
|---|---|
| (a) Priced in | **MISS.** The 2027 dot was 4.625, not 4.125. Separately, d2y was exactly -5bp (4.83 to 4.78), which fails the strict "abs(d2y) < 5bp" test. In floating point the scorer computes -4.99999, so the d2y leg alone would wrongly read as met; the dot leg decides the miss either way |
| (b) Guidance shock | **MISS.** d2y was negative, not >= +5bp, and the 10y fell. Real yields did carry the move (78%), but downward |
| (c) Growth scare | **2 of 3 legs met:** breakeven down (-2bp) and the curve flattened (-4bp). The HY leg (+15bp within 5 sessions) is **pending until 16 Dec**; +5bp so far |
| (e) Misattribution | **MISS.** AI suppliers minus RSP was **+3.75pp** (the all-20 robustness: +2.62pp) |
| Falsifier | **Not triggered.** S&P +0.01% |

- **Expected vs actual S&P (H5 slope x d2y):** OLS **+0.08%** (t-fit +0.17%) vs actual **+0.01%**.
  - Same sign, and within the +/-1pp band that read (b) would have used.
  - The H5 sizing was right about the scale: rates fell a little and stocks barely moved.

## Reviewer note (added 11 Dec 2026, post-results; pre-registered scores unchanged)

- **What the rule compared:** read (a) compared the December 2027 dot with the **September SEP** (4.125).
- **What the market had priced:** about **4.60** for end-2027 before the meeting. That is the ZQ-implied end-2027 rate from the 1 Dec snapshot in the "9 Dec priced path" section; no 8 Dec snapshot was taken.
- So the **4.625 dot matched pricing**. The +50bp dot shift was news relative to September, but not relative to the market.
- **Substantively, 9 Dec was closest to (a):**
  - the hike was fully priced (Kuttner -0.35bp);
  - the dot matched pricing;
  - the 2y moved -5bp, right at the threshold, and **down**;
  - the S&P was flat.
- **The scores stay as pre-registered:** (a) MISS. This note records that the rule anchored on the wrong comparison, the September SEP instead of market pricing. A future read of this type should compare the dot with the pre-meeting priced path.

## 10 Dec CPI: not appended (added 11 Dec 2026)

- **Pack:** its rows for the 10 Dec release (CPI m/m, core CPI m/m, CPI y/y, core CPI y/y; reference month November) carry **no consensus and no actual**, because the pack was built on 1 Dec.
- **BLS:** the website and the BLS public API are both blocked by this session's network settings (HTTP 403 at the proxy).
- **Result:** following the rule "actuals from BLS or the pack only, consensus per pack", nothing was appended to `outputs/surprise_log.csv`, and **no predicted vs actual 2y move** can be reported.
- **To do:** rerun `run/append_release.py --indicator CPI_MoM --actual <x> --date 2026-12-10` (and the same for Core_CPI_MoM, CPI_YoY, Core_CPI_YoY) once the pack is refreshed with the 10 Dec consensus and actuals.

## H6 robustness: excluding 2008-09 (added 11 Dec 2026; logged deviation, not pre-registered)

- **Run:** `run/h6_ex_crisis.py` on the frozen 1 Dec event panel, dropping the **16** FOMC days in 2008-2009 (n = **174**, vs 190).
- **Ledger:** one row, family "H6-robustness", outside the pre-registered BH family.

| | Full sample (reproduced) | Ex 2008-09 |
|---|---|---|
| bR, real (% S&P per bp) | -0.019 (p 0.20) | **-0.027** (p 0.14) |
| bB, breakeven | +0.064 (p 0.11) | **+0.049** (p 0.16) |
| **bR - bB**, OLS-HAC | -0.083 (p 0.012) | **-0.076** (p **0.015**) |
| bR - bB, t-fit (v3 p; was) | -0.067 (p 0.023; 0.0003) | **-0.075** (p **0.007**; 0.0001) |
| Tail label | HOLDS | **HOLDS** |

- **The real-vs-breakeven gap holds without the crisis.** It shrinks by **8%** under OLS and grows under the t-fit.
  - Per 10bp: real **-0.27%**, breakeven **+0.49%**.
- **The crisis was not driving H6.** This check did not change the verdict at the time (HOLDS); v2 changes it to WEAK for other reasons.
- **9 Dec fits the sign:** real yields carried 78% of a 9bp fall in the 10y, and stocks did not fall.

## Cohort split on 9 Dec: company-specific (added 11 Dec 2026)

The two biggest movers had their own news that day, so the 9 Dec cohort split was mostly company-specific, not a Fed reaction:
- **MU +11.1%:** the CHIPS Act restriction on share buybacks expired on 9 Dec, freeing its expanded buyback authorization of more than \$35 billion ([CNBC](https://www.cnbc.com/2026/12/09/stocks-moving-the-most-today-live-updates.html), [Motley Fool](https://www.fool.com/coverage/stock-market-today/2026/12/09/stock-market-today-dec-9-micron-jumps-as-chips-act-buyback-restriction-expires/)).
- **MSFT -4.0%:** fell with a software selloff. Reports cite AI-related cyber concerns and an EU cloud gatekeeper rule ([Forbes](https://www.forbes.com/sites/zacharyfolk/2026/12/09/microsoft-falls-4-as-software-stocks-sink/)).
- **Without MU,** the 15 other suppliers average about **+3.5%**, so the supplier lead survives MU. But name-specific news for the neoclouds (NBIS, IREN, CRWV) was not checked.

Read (e) was a MISS either way.

## Read (c) scored: HY leg (added 17 Dec 2026; pre-registered rule unchanged)

**Read (c) growth scare: HIT, all 3 legs met.** HY OAS widened **+31bp** from the 8 Dec close by 15 Dec. It first crossed +15bp on 10 Dec (**+16bp**).

- **Rule (PREREGISTRATION.md section 5, applied as written):** dT10YIE < 0 on the day, **and** HY OAS widens by >= 15bp within 5 sessions, **and** the 2s10s flattens on the day. All legs are measured against the 8 Dec close.
- **Scored on 15 Dec, not 16 Dec.** FRED had not published the 16 Dec close when fetched, so this uses 4 of the 5 sessions.
  - The verdict is final anyway: the rule counts the widest point in the window, and +31bp is already past +15bp. A 16 Dec close cannot undo it.
- **Source:** FRED `fredgraph.csv` (BAMLH0A0HYM2, T10YIE, DGS2, DGS10), fetched **2026-12-17 13:10 UTC**. The script is `run/score_read_c.py` and its output is `outputs/dec9_read_c.json`.

| Session | HY OAS (%) | Change vs 8 Dec close |
|---|---|---|
| 8 Dec (base) | 3.60 | |
| 9 Dec (t) | 3.65 | +5bp |
| 10 Dec (t+1) | 3.76 | **+16bp** (first at or above +15bp) |
| 11 Dec (t+2) | 3.80 | +20bp |
| 14 Dec (t+3) | 3.85 | +25bp |
| 15 Dec (t+4) | 3.91 | **+31bp** |
| 16 Dec (t+5) | not yet published | |

| Leg | Value | Met? |
|---|---|---|
| 10y breakeven (T10YIE), 9 Dec vs 8 Dec | **-2bp** (2.13 to 2.11) | Yes |
| HY OAS, widest point within 5 sessions vs 8 Dec | **+31bp** (threshold +15bp) | Yes |
| 2s10s, 9 Dec vs 8 Dec | **-4bp** (flattened) | Yes |

**Updated scoreboard:** (a) MISS, (b) MISS, **(c) HIT**, (e) MISS; falsifier not triggered. (v2: the HIT stands, but it is prior-only evidence. See [the base rate](#read-c-base-rate-added-25-dec-2026-post-hoc).)

**Caveats (the score stands as pre-registered):**
- **Most of the widening came after the FOMC day.** On 9 Dec itself HY moved only +5bp. The rest came from 10 Dec (CPI day) onward, so other news is mixed into the window. The rule cannot separate Fed-driven widening from the rest.
- **This sits uneasily with the reviewer note's "priced in" reading** of the day itself. The two can both be true: rates and stocks barely moved on 9 Dec, while credit softened over the following week.
- **H8's "Would change if" is not triggered.** It asked for 15bp of widening "after a hawkish 9 Dec", but 9 Dec was not hawkish (d2y -5bp). The H8 verdict (WEAK) is unchanged. (v3: now INCONCLUSIVE, for a reason unrelated to this day.) The 20-session window to about 8 Jan 2027 remains open.

## 10 Dec CPI: descriptive context (added 19 Dec 2026; no pre-registered rule covers it)

**No pre-registered rule scores this release, so it is recorded as context only. No verdict changes.**
- Section 4's per-release logging rule names only the 1-4 Dec releases (JOLTS, the two ISM reports, payrolls).
- Section 4's verdicts compare current and prior 36-month windows; they do not score a single print.
- This section closes the "10 Dec CPI: not appended" to-do above.

**Surprise.** Both prints matched consensus exactly.

| Release (Nov 2026) | Print (first print, m/m) | Consensus | Surprise | z |
|---|---|---|---|---|
| CPI m/m (CPIAUCSL) | **-0.1%** | -0.1% | **0.0** | **0.00** |
| Core CPI m/m (CPILFESL) | **0.2%** | 0.2% | **0.0** | **0.00** |

**Reaction, 10 Dec close vs 9 Dec close** (`data/catch/reactions.parquet`, latest row per release and series, recorded 2026-12-18T14:37:39Z):

| 2y | 10y | Real 10y | 10y breakeven | S&P 500 |
|---|---|---|---|---|
| **0bp** | **+1bp** | **-1bp** | **+2bp** | **-2.91%** |

**Read.**
- **The rates reaction fits a zero surprise.** The 2y was unchanged and the 10y barely moved.
- **The S&P fall of 2.91% came on a day with no data surprise and no rate move.** CPI cannot explain it, and neither can H5's rate-path channel: the H5 slope times a 0bp move predicts about 0%. Something other than CPI or the Fed drove the equity move that day. It was not investigated here.
- **Claims (ICSA)** printed the same day. Its reaction row is identical because it is the same close-to-close window.

**Sources.**
- **Consensus:** the 14 Dec Investing.com pack (gitignored), backfilled to `catch/consensus/consensus.csv` on 19 Dec.
- **Prints:** the ALFRED first-print vintage in `data/catch/first_prints.parquet`.
- **Surprises:** appended to `data/catch/surprises.parquet` by the collector's own `update_surprises` step. The sd comes from `catch/derived/surprise_sd.csv` (as of 2026-11-10).

## H6 recheck: calibrated p and ordinary days (added 25 Dec 2026; post-hoc)

**H6 moves from HOLDS to WEAK.** The research desk raised it, and every number was rerun here before the label changed. None of this was pre-registered: both checks are logged as deviations in [REVISIONS.md](REVISIONS.md) and as ledger rows in the family "posthoc-2026-12-25". Scripts: `run/check_h6_real_vs_breakeven.py` and `run/check_h6_addons.py`; outputs `outputs/posthoc_h6_*.json`.

**1. The pass does not survive a calibrated p.** The published result reproduces: gap **-0.0829**, p **0.0125**, BH p 0.0749, n 190. The same test was then run on made-up data with no gap, 20,000 times for each design:

| How the no-gap data were made | Rejects at a nominal 5% | Rejects at H6's own bar (p 0.0167) | Calibrated p of the published result |
|---|---|---|---|
| Real residuals with random signs | 8.0% | 3.3% | **0.026** |
| Real returns, shuffled | 7.2% | 2.8% | **0.022** |
| Fat-tailed noise, t(3) | 6.4% | 2.5% | **0.019** |
| Normal noise | 6.6% | 2.8% | **0.022** |

- **The bar:** H6 is the smallest of six p-values, so BH at q = 0.10 needs a raw p of 0.10 / 6 = **0.0167** or less. Every calibrated p is above it. BH p becomes 0.12 to 0.15.
- **A stricter standard error agrees:** HC3 gives p 0.022. One day, 2009-03-18, carries 0.30 of the leverage (the average day carries 0.016).
- **It is not one day's result:** dropping any single day leaves every p below 0.05 (largest 0.040).
- **Chance of finding it:** a true gap of this size would clear the bar about **55%** of the time.

**2. Ordinary days show the same gap.** The same regression on the **5,738** business days from 2003-01-02 to 2026-10-28 that were not FOMC days:

| Sample | Real yield slope | Breakeven slope | Gap |
|---|---|---|---|
| FOMC days (n 190) | -0.019 | +0.064 | **-0.083** (p 0.012) |
| Ordinary days (n 5,738) | +0.040 | +0.109 | **-0.068** (z -7.4) |
| Extra gap on FOMC days | | | **-0.015** (se 0.037, p 0.69, 90% range -0.076 to +0.047) |

- **Random sets of ordinary days pass as well.** Of 5,000 sets of 190 ordinary days matched by year, **30%** clear H6's own bar with the claimed sign, and **36%** show a gap at least as negative.
- **Reading:** stocks do worse when a yield rise comes from real yields, on any day. H6 does not show that the Fed adds to it.

**No replacement test was run.** The desk noticed, after looking, that the 10-year slope is lower on FOMC days than on ordinary days. That would need its own pre-registration on data not yet seen. None is written here.

## The fat-tail fit gives p-values that are too small (added 25 Dec 2026; post-hoc)

**Fixed in v3: see [the last section](#the-fat-tail-fit-fixed-added-25-dec-2026-post-hoc).** What follows is v2's account of the fault. Its "factor put back" columns are not safe p-values: they still reject far too often on FOMC-day data.

**The covariance formula in `t_fit` (`run/common.py`) was wrong, and the model is also misspecified for FOMC-day returns.** v2 changed no verdict because of this and left the code as it was.

- **The formula.** `t_fit` reports the covariance the EM algorithm would have if it knew the weights. For fat-tailed errors with nu degrees of freedom that is too small by a factor of (nu + 3) / (nu + 1): at nu = 3 the variance should be 1.5 times larger and the standard error 1.22 times larger.
- **The evidence.** On clean t(3) errors with ordinary regressors, where nothing else can go wrong, the fit rejects a true "no effect" **12.0%** of the time at a nominal 5%. Putting the factor back brings that to **5.8%**.

| No-effect data | Runs | Rejects at 5%, as reported | Rejects at 5%, factor put back |
|---|---|---|---|
| t(3) errors, ordinary regressors, n 190 | 600 | **12.0%** | 5.8% |
| t(3) errors, ordinary regressors, n 1,000 | 300 | 10.3% | 5.0% |
| t(3) errors, H6's regressors | 600 | 14.7% | 6.7% |
| t(5) errors, H6's regressors | 400 | 9.0% | 6.2% |
| H6's returns, shuffled | 600 | 9.5% | 5.2% |
| H6's residuals with random signs | 600 | **22.0%** | **13.7%** |

- **The misspecification.** In the last row the big misses stay on the days with big rate moves, as in the real data. The fit assumes every day has the same spread, so it still rejects 13.7% after the fix. On that design no t-fit p should be read at face value.
- **The desk's numbers reproduce:** on H6's design the fit rejects 12.3% (shuffled) to 24.6% (random signs) of 1,000 runs. With clean errors on H6's regressors it rejects 11.7% (t(3)) and 6.0% (normal).
- **One desk case was mislabelled.** The 5.7% "t(3) noise with normal regressors" case drew normal noise, so it did not show that the fit is sound on ordinary regressors. With real t(3) noise the figure is 12.0%. The fault is therefore general, not specific to this design.
- **H6's own t-fit p** goes from 0.0003 to 0.0025 with the factor put back.

**Results that are significant in the t-fit only, for review** (`run/list_tfit_dependence.py`, full list in `outputs/posthoc_tfit_dependence.csv`; the last column fixes the formula only):

| Study | Test | OLS p | t-fit p as published | t-fit p, factor put back | Rests on it |
|---|---|---|---|---|---|
| hike-and-equities | H5, 2y surprise slope | 0.46 | <0.001 | <0.001 | **The H5 verdict:** WEAK, not KILLED (v4: INCONCLUSIVE) |
| hike-and-equities | H5, hike x surprise | 0.28 | 0.031 | **0.080** | Its WEAK label only; it would read HOLDS as "no effect in either fit" |
| hike-and-equities | H6, real yield slope | 0.20 | 0.002 | 0.012 | Its WEAK label |
| hike-and-equities | H6, breakeven slope | 0.11 | 0.035 | **0.083** | Its WEAK label; it stays WEAK because the slope moves more than 25% |
| hike-and-equities | H8, HY spread | 0.12 | 0.004 | 0.023 | **The H8 verdict:** WEAK, not KILLED |
| hike-and-equities | H8, credit-equity beta | 0.10 | 0.013 | 0.048 | Its WEAK label |
| hiking-into-supply | H3, 2y surprise slope | 0.12 | <0.001 | <0.001 | A control, not a finding |
| hiking-into-supply | H3-b, real yield slope | 0.29 | 0.001 | 0.008 | A control, not a finding |
| hiking-into-supply | H4, NFCI 4 weeks after hikes | 0.13 | 0.013 | 0.036 | Its WEAK label; the H4 verdict does not use it |

- **Findings to review:** `fw-2026-12-hike-and-equities-h5-surprise-not-hike` and `fw-2026-12-hike-and-equities-h8-credit`. H6 also needed a t-fit p below 0.05 for its old HOLDS. No finding in hiking-into-supply depends on a t-fit p; its H3 uses the sign of the t-fit slope, not its p.
- **Also uses `t_fit`, not reviewed here:** 2026-12-data-lost-its-grip and 2026-12-first-print-payrolls.
- **Test:** `tests/test_tfit_size.py` measured the false-positive rate and marked it as a known fault. v3 replaces it with tests that must pass.

## Read (c) base rate (added 25 Dec 2026; post-hoc)

**Read (c) stays a HIT. The finding moves from supported to prior-only.** The rule fires on ordinary days too, and the pre-registration's own test of the growth scare has not come due.

- **All three legs reproduce:** breakeven -2bp, 2s10s -4bp, HY OAS +31bp by 15 Dec. HY had already widened **12bp** in the three sessions before.

| How often the rule fires | 2023-11-28 to 2026-12-08 (FRED) | 2003-01-03 to 2026-12-08 (licensed ICE file) |
|---|---|---|
| All days | **34 of 756 (4.5%)** | **506 of 5,978 (8.5%)** |
| After HY had widened 10bp or more in the prior three sessions | **10 of 108 (9.3%)** | **174 of 1,265 (13.8%)** |
| Scheduled FOMC days | 1 of 24 (4.2%) | 19 of 190 (10.0%) |

- **The longer history gives the higher rate.** The brief asked for 1997 on. The breakeven series starts in 2003, so the three-leg rule cannot go back further. The credit leg alone can: it fires on **28.2%** of 7,814 days since 1997-01-07, and on **45.9%** of days after a 10bp widening.
- **What decides it:** `PREREGISTRATION.md` section 5 says the growth scare is supported if FactSet earnings momentum is below zero at 8 weeks, and unresolved otherwise. That needs the issue around **5 Feb 2027**.
- **Not pre-registered.** Scripts: `run/check_dec9_read_c_base_rate.py` and `run/check_dec9_read_c_full_history.py`. Only counts are written to `outputs/`; no licensed spread value is.

## The fat-tail fit, fixed (added 25 Dec 2026; post-hoc)

**Putting the missing factor back was not enough.** v2 found the formula fault and showed "factor put back" p-values. Where the big misses sit on the days with big rate moves, as they do in the real data, those still raise false alarms 15% to 31% of the time in the table below, against a nominal 5%. v3 replaces them with a random-sign test, which stays between 3.3% and 7.0% on every design of 100 or more events.

**Two faults**
- **The formula** left out (nu + 3) / (nu + 1). `t_fit` now includes it. `cov="em"` keeps the old formula so old numbers can be reproduced.
- **The assumption** was that every Fed day is equally noisy. Real misses are bigger on days with big rate moves, so no single standard error from this model is safe here.

**False alarms at a nominal 5%** (10,000 simulated samples per row, `run/check_tfit_false_alarms.py`, `outputs/posthoc_tfit_false_alarms.json`):

| No-effect data | Published | Factor back | Random-sign test |
|---|---|---|---|
| t(3) noise, ordinary regressors, n 190 | 11.6% | 5.9% | 5.5% |
| t(3) noise on H6's days | 12.1% | 5.9% | 5.2% |
| H6 returns shuffled | 11.2% | 5.6% | 5.1% |
| H6 real misses, random signs | 23.5% | **15.3%** | 4.9% |
| H5 real misses, random signs | 32.8% | **23.7%** | 5.3% |
| H8 real misses, random signs | 28.5% | **16.4%** | 4.6% |
| H6 days, noise grows with the rate move | 36.6% | **24.8%** | **7.0%** (worst case) |
| H5 days, noise grows with the rate move | 41.7% | **29.9%** | 4.8% |
| H8 days, noise grows with the rate move | 43.2% | **31.2%** | 5.3% |

- **How the test works:** fit the line with the tested slope held at zero, keep the size of each day's contribution, and give it a random sign. The p-value is the share of sign patterns at least as extreme as the real one. No standard error is used.
- **How it was chosen:** the desk set the rule before these runs: the simplest method with 7.5% or less on every design with n of 100 or more. Second derivatives (worst 21.9%), a sandwich error (10.5%) and a leverage-corrected one (9.8%) also fail.
- **Source of the idea:** Hemerik, Goeman and Finos (2020), JRSS B 82(3), 841-864, https://doi.org/10.1111/rssb.12369. Their paper covers generalized linear models. Using it on a Student-t regression is the desk's extension, so the evidence here is the simulations.
- **What it assumes:** a miss is about as likely up as down. With skewed noise the false-alarm rate was 3.3% to 5.4%.

**Every slope in this study** (`run/check_tfit_fixed.py`, `outputs/posthoc_tfit_fixed.csv`; no published output file was changed):

| Test | OLS p | t-fit p, published | Factor back | **t-fit p, v3** | v3 90% range |
|---|---|---|---|---|---|
| H5, 2y surprise slope | 0.46 | 0.00004 | 0.0008 | **0.040** | -0.050 to -0.009 |
| H5, hike dummy | 0.79 | 0.37 | 0.46 | **0.41** | -0.30 to +0.11 |
| H5, hike x surprise | 0.28 | 0.031 | 0.080 | **0.074** | -0.068 to -0.004 |
| H6, real slope | 0.20 | 0.002 | 0.012 | **0.072** | -0.041 to -0.003 |
| H6, breakeven slope | 0.11 | 0.035 | 0.083 | **0.21** | -0.012 to +0.103 |
| H6, gap | 0.012 | 0.0003 | 0.0025 | **0.023** | -0.114 to -0.020 |
| H6, gap without 2008-09 | 0.015 | 0.0001 | 0.0013 | **0.007** | -0.117 to -0.032 |
| H8, HY spread | 0.12 | 0.0035 | 0.023 | **0.064** | +0.13 to +1.56 |
| H8, CCC minus BB | 0.57 | 0.74 | 0.80 | **0.80** | -1.26 to +0.89 |
| H8, credit-equity beta | 0.10 | 0.013 | 0.048 | **0.14** | -2.04 to +0.09 |

- **Across the repo** 34 slopes were tested with this fit. **15** had a published t-fit p below 0.05. **6** still do.
- The random-sign p moves by about 0.002 to 0.003 from one set of random signs to the next.

**H8 is INCONCLUSIVE, not KILLED.** The study's own rule would now read KILLED, because neither fit is significant. That does not meet the repo's kill standard. The smallest effect that matters is +15bp on HY spreads per +10bp surprise, or 1.5 per bp.
- **Ranges:** OLS -0.09 to +3.33, fat-tail +0.13 to +1.56. Both contain 1.5.
- **Chance of finding it:** **41%** with OLS, the pre-registered test. With the fat-tail fit it is **89%**.
- **The 89% differs from the desk's 79%.** The desk measured the noise with the slope forced to zero, which counts part of any real effect as noise. Both are in `outputs/posthoc_h5_h8_kill_basis.json` (`run/check_h5_h8_kill_basis.py`).
- **So the two halves of the kill standard point different ways on the fat-tail fit.** It would usually have found +15bp and did not reach 5%, which leans to KILLED. Its range includes +15bp and excludes zero, which leans to WEAK. The pre-registered test settles neither. INCONCLUSIVE is the label that claims least. For Cora to review.
- **A second method agrees:** refitting on 20,000 random-sign samples gives p 0.080. Dropping any one meeting gives 0.026 to 0.103.
- **Honest limit:** a leverage-corrected error gives p 0.036, but that method failed the false-alarm rule.

**H5 stayed WEAK in v3** (v4 moves it to INCONCLUSIVE, see the next section). The smallest effect that matters is -0.20% on the S&P per +10bp, half the size in Bernanke and Kuttner (about 1% per 25bp; abstract at https://www.federalreserve.gov/pubs/feds/2004/200416/200416abs.html). Their surprise is in the fed funds rate and this one is in the 2-year, so the comparison is rough.
- **Ranges per +10bp:** OLS -0.53% to +0.20%, fat-tail -0.50% to -0.09%. Both contain -0.20%.
- **Chance of finding it:** 26% with OLS and 27% with the fat-tail fit (19% the desk's way). The study could not have killed it.
- **A second method agrees:** p 0.037. Dropping any one meeting gives 0.018 to 0.069, and 5% of drops push it above 0.05.

**Labels in the code.** `tail_label` returns HOLDS when a slope is insignificant in both fits. It is the pre-registered code, so it is unchanged. Where that happens the text says "no effect found in either fit".

**One more use of the fit, not on the desk's list:** `run/surprise_map.py` calls `t_fit` for the release-by-release slopes. It reports the slopes only, which are unchanged, and no p-value.

Kill basis: fw-2026-12-hike-and-equities-h8-credit | smallest effect that matters +1.5bp per bp of surprise | 90% range -0.09 to +3.33 (OLS, pre-registered) | chance of finding it 41%

The line above does not support a kill, which is why the verdict is inconclusive. The smallest effects that matter were chosen after the results were known.

## Related meetings and the payrolls kill (added 25 Dec 2026; post-hoc)

**H5 moves from WEAK to INCONCLUSIVE. "Payrolls matter more now" stays KILLED.** Cora, the critic bot, pointed out that the random-sign test treats every meeting as unrelated to the next. That was never tested.

**The check:** give 2, 4 or 8 meetings in a row the same random sign, instead of one sign each. A block can start at any meeting, so the table shows the average over every start (`run/check_sign_blocks.py`, `outputs/posthoc_sign_blocks.json`).

| Slope | 1 meeting (rerun; v3 published 0.040, 0.023, 0.007 and 0.064) | 2 | 4 | 8 |
|---|---|---|---|---|
| **H5, 2y surprise slope** | **0.039** | **0.051** | **0.083** | **0.116** |
| H6, gap | 0.022 | 0.043 | 0.046 | 0.053 |
| H6, gap without 2008-09 | 0.008 | 0.012 | 0.016 | 0.037 |
| H8, HY spread | 0.061 | 0.065 | 0.072 | 0.061 |

- **The start matters.** With the usual start, H5 gives 0.043, 0.064 and 0.078. Cora's 0.065 is the 4-meeting version of this.
- **How bad the problem can be:** with a neighbour correlation of about 0.1, the one-sign test gives false alarms **8% to 9%** of the time instead of 5%. At about 0.2 it is **16% to 18%**. Blocks of 4 bring these to about 6% and 9% to 10%, so blocks reduce the fault and do not remove it.
- **Is it there in H5?** Not shown. The neighbour correlation is **0.13** (p 0.16), and **0.08** (p 0.31) once the fitted slope is taken out. In H6 it is clearer: 0.25 (p 0.007).
- **Why H5 moves anyway:** its label rested on one p-value of 0.039. Every average over starts misses 0.05 (one single start, blocks of 2, gives 0.043), and the pre-registered plain fit is at 0.46. It is not a kill: both 90% ranges contain the -0.02 that matters.
- **H6 stays WEAK.** Its pre-registered p is 0.012 in the plain fit, which already allows for related neighbours. Its gap was never shown to be a Fed-day effect.
- **H8 stays INCONCLUSIVE.**

**Payrolls.** The claim is that payrolls move the 2-year more now than in the prior three years. The smallest rise that matters is **+3bp** per typical surprise.

| Version | Change | 90% range | p against +3bp |
|---|---|---|---|
| Plain fit | -10.0bp | -19.0 to -0.9 | 0.007 (calibrated with random signs) |
| Fat-tail fit | -8.4bp | top end -2.4 | 0.006 |
| Fat-tail fit, each window with its own noise | | top end about -0.3 | 0.024 |
| Largest surprise in each window dropped, plain fit | -17.7bp | -36.3 to +0.8 | 0.065 |
| The same, each window with its own noise | | top end about +2.5 | 0.090 |

- **Every version rules out +3bp,** and so do blocks of 2 and 4 releases (p 0.033 or less with all releases kept).
- **An earlier desk note was wrong here.** It put the fat-tail range at about -12 to +4bp, which would not rule out +3bp. It used the standard error from the old fat-tail formula.
- **Limits:** only 35 and 36 releases. The plain range is too narrow (it misses the truth 21% of the time, not 10%), which is why its p is calibrated. The random-sign range misses 13% of the time.

Kill basis: fw-2026-12-hike-and-equities-payrolls-matter-more | smallest effect that matters +3bp per typical surprise | 90% range -19.0 to -0.9 (plain fit), top end -2.4 (fat-tail fit) | chance of finding it 14%

The smallest effects that matter were chosen after the results were known.
