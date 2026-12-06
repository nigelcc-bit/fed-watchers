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
