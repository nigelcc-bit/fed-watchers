# Does the hike hurt stocks? Results

Run 2026-12-01. Pre-registration: `PREREGISTRATION.md`, commit **7470295**, made before any H5-H8 outcome was computed. This is a follow-on to `domestic/quantitative/2026-11-peak-hawk-or-2018/`. Status: **interim**; the 9 Dec read-out and the 4- and 8-week checks are pending.

**The debate, as relayed in the brief and unverified:**
- **"It will hurt":** one camp says the risk is a "hawkish hike" with tough guidance.
- **"Not as bad":** another camp says strong earnings will offset it. The figure relayed for this camp is S&P earnings +21% y/y. FactSet's latest issue (20 Nov 2026) shows Q3 2026 blended growth of **32.9%**, so the +21% does not match that measure and is left unverified.

## H5 Surprise, not hike

```
VERDICT: WEAK | confidence 55%
Claim: on FOMC days the S&P reacts to the path surprise (2y move), and the hike itself adds nothing
Method: fomc-reaction framing; OLS-HAC r_SPX = a + b d2y + c Hike + d Hike x d2y; tail-audit (t-fit)
Data: 262 scheduled FOMC decision days 1994-02-04 to 2026-10-28 (51 hikes), FRED DGS2, Yahoo ^GSPC, run 2026-12-01 | Trials counted: 27 (ledger)
```

| Coefficient | OLS-HAC (p) | t-fit (p) | BH p | Tail-audit |
|---|---|---|---|---|
| b, d2y (% S&P per bp) | **-0.0164** (0.46) | **-0.0339** (<0.001) | 0.68 | WEAK |
| c, Hike dummy (%) | -0.054 (0.79) | -0.103 (0.37) | 0.79 | WEAK |
| d, Hike x d2y | -0.035 (0.28) | -0.033 (0.03) | 0.56 | WEAK |

- **Conclusion:** the hike itself adds nothing measurable. The Hike dummy is about **-0.05%** and far from significant in both fits. The surprise slope is negative in both fits but significant only once fat tails are modelled (nu = **2.9**, so tails are very heavy). On the pre-registered rule that is WEAK, not HOLDS.
- **Sizing number for 9 Dec:**
  - **About -0.16% of S&P per +10bp of 2y surprise** (OLS; 90% interval -0.53% to +0.20%), or **-0.34%** in the t-fit.
  - On hike days the slope is steeper: about **-0.52%** per +10bp (OLS) and **-0.67%** (t-fit). The interaction is not significant after BH, so this is descriptive.
- **Lowest-weight (most influential) days:** 2008-03-18, 2008-12-16, 2011-08-09, 2007-12-11, 2009-01-28, 2023-03-22.
- **Would change if:** a Kuttner-style futures surprise (not available historically here) gives a different slope. It is checked on **9 Dec 2026**, when the realised S&P move is compared with the -0.16% to -0.34% per 10bp band.
- **Rival explanation:** the 2y move also carries non-Fed news on FOMC days (end-of-day data). Part of the slope may reflect growth news rather than the policy path.
- **Next:** score read (b) on 9 Dec with this slope.

## H6 Channel: real yields vs breakevens

```
VERDICT: HOLDS | confidence 65%
Claim: FOMC-day equity reactions are more negative when the 10y move is carried by real yields than by breakevens
Method: fomc-reaction 10y split; OLS-HAC r_SPX = a + bR dDFII10 + bB dT10YIE; Wald test bR - bB; tail-audit
Data: 190 scheduled FOMC days 2003-01-29 to 2026-10-28, FRED DFII10 and T10YIE, run 2026-12-01 | Trials counted: 27 (ledger)
```

| | OLS-HAC | t-fit |
|---|---|---|
| bR, real yield (% S&P per bp) | **-0.019** (p 0.20) | -0.024 (p 0.002) |
| bB, breakeven (% S&P per bp) | **+0.064** (p 0.11) | +0.043 (p 0.03) |
| **bR - bB** | **-0.083** (p **0.012**, BH **0.075**) | **-0.067** (p **0.0003**) |

- **Conclusion:** the channel matters more than the size.
  - **+10bp of real yield** goes with about **-0.19%** on the S&P.
  - **+10bp of breakeven** goes with about **+0.64%**: inflation-compensation moves read as growth.
  - The gap is significant after BH and survives the fat-tailed fit; the coefficient moves 19%, under the 25% bar.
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
VERDICT: WEAK | confidence 55%
Claim: hawkish FOMC surprises widen HY credit spreads over the following 20 sessions
Method: OLS-HAC dHY OAS(t, t+20] on FOMC-day d2y; CCC-BB secondary; tail-audit
Data: 238 scheduled FOMC days 1997-02-05 to 2026-10-28, ICE BofA OAS rebuilt (pack), run 2026-12-01 | Trials counted: 27 (ledger)
```

| | OLS-HAC (p, BH) | t-fit (p) | Tail-audit |
|---|---|---|---|
| HY OAS, bp per bp of d2y | **+1.62** (0.12, BH 0.36) | **+0.86** (0.004) | WEAK |
| CCC minus BB, bp per bp | +0.83 (0.57, BH 0.69) | -0.15 (0.74) | **KILLED** (sign flips) |
| FOMC-day credit-to-equity beta, bp HY per +1% S&P | **-1.42** (0.10) | -0.85 (0.013) | WEAK |

- **Conclusion:** a +10bp hawkish surprise has gone with roughly **+9bp to +16bp** of HY widening over the next 20 sessions. It is significant only in the fat-tailed fit, and the tails are extreme (nu about 2.1; the lowest-weight days are 2008-09 crisis meetings). The quality spread (CCC minus BB) shows nothing. On the day itself, a 1% S&P fall has gone with about **1 to 1.4bp** of HY widening.
- **Would change if:** HY OAS widens by **15bp or more** by 16 Dec 2026 (read (c)), or over the 20 sessions to about **8 Jan 2027**, after a hawkish 9 Dec.
- **Rival explanation:** 2008-09 drives the OLS slope. Outside crises, FOMC surprises barely move credit.
- **Next:** read (c) on 9 Dec plus 5 sessions.

**False-discovery check:** Benjamini-Hochberg at q = 0.10 across the six H5-H8 p-values. Only **H6's difference survives** (BH 0.075). Every other BH p is above 0.36.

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

**The risk is a hawkish surprise carried by real yields.**
- Stocks lose about **0.2% to 0.3% per +10bp** of 2y surprise (more on hike days, about 0.5% to 0.7%).
- A real-yield move is clearly worse than a breakeven move (**-0.19% vs +0.64%** per 10bp of 10y). That is the only result that survives the false-discovery check.
- **Credit amplification is weak and crisis-driven.** The earnings-offset argument cannot be tested on this history (N = 17, with 7 in one group).

**For 9 Dec:**
- **Mostly priced:** a +25bp with in-line guidance is about 94% priced, and should be noise.
- **Guidance shock:** a hawkish dot or guidance shift worth +10bp on the 2y, mostly through real yields, maps to roughly **-0.2% to -0.7%** on the S&P.
- **Not 2018-scale:** that is not a 2018-style hit on its own.

## Ledger and deviations

`outputs/ledger.csv`: 27 rows. These are the H5-H8 tests and tail-audits, the superseded first H7 run, the nine release tests, the two joint fits and the beta. Killed: CCC-BB transmission (sign flip in the t-fit), "payrolls matter more now", "core CPI y/y matters more now".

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
| bR - bB, t-fit | -0.067 (p 0.0003) | **-0.075** (p **0.0001**) |
| Tail label | HOLDS | **HOLDS** |

- **The real-vs-breakeven gap holds without the crisis.** It shrinks by **8%** under OLS and grows under the t-fit.
  - Per 10bp: real **-0.27%**, breakeven **+0.49%**.
- **The crisis was not driving H6.** The H6 verdict (HOLDS) stands.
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

**Updated scoreboard:** (a) MISS, (b) MISS, **(c) HIT**, (e) MISS; falsifier not triggered.

**Caveats (the score stands as pre-registered):**
- **Most of the widening came after the FOMC day.** On 9 Dec itself HY moved only +5bp. The rest came from 10 Dec (CPI day) onward, so other news is mixed into the window. The rule cannot separate Fed-driven widening from the rest.
- **This sits uneasily with the reviewer note's "priced in" reading** of the day itself. The two can both be true: rates and stocks barely moved on 9 Dec, while credit softened over the following week.
- **H8's "Would change if" is not triggered.** It asked for 15bp of widening "after a hawkish 9 Dec", but 9 Dec was not hawkish (d2y -5bp). The H8 verdict (WEAK) is unchanged. The 20-session window to about 8 Jan 2027 remains open.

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
