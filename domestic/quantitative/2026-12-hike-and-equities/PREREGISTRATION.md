# Pre-registration: Does the hike hurt stocks?

Written 2026-12-01 and committed **before** any H5-H8 outcome is computed, before the data-surprise regressions run, and before the 8-9 Dec 2026 FOMC. This is a follow-on to `domestic/quantitative/2026-11-peak-hawk-or-2018/`.

## 0. Disclosure: what was seen before this file

- **The peak-hawk RESULT.md.** In particular H3 (N = 13): a bounce after hikes into a >= 10% drawdown in 4/5 cases when the Fed later reversed, 1/8 when it did not. Also the Dec scenario table (+25bp priced ~99% on 25 Nov) and the 2026 2y-10y beta of 0.74.
- **The pack README** (`data/raw/factset_consensus_ice_crwv/README.md`), in full.
- **File headers, and a few rows** of the pack's consensus table, including JOLTS actuals for May to Nov 2026 (printed while checking columns).
- **The FOMC calendar parse** (dates and labels only).
- **The Blue Tsunami 23-name list,** with its 5 Nov 2026 returns, from useless-data.
- **The FactSet parse spot-check** (20 values, 20 matched; see 1.3).
- **Not computed:** no FOMC-day equity, yield or spread reaction, no release-day 2y move, and no H5-H8 statistic.

## 1. Data

### 1.1 Sources

- **User pack** (gitignored): `data/raw/factset_consensus_ice_crwv/`. Its README caveats are binding:
  - consensus figures are Investing.com's own, not the Bloomberg median;
  - "actual" is the first print;
  - ICE spread history is rebuilt from Wayback captures of FRED, with an exact match where they overlap;
  - CRWV data is press-quoted points only.
- **Fetched here:**
  - FRED (latest vintage): DGS2, DGS10, DFII10 (2003+), T10YIE, DTB3. ALFRED is unreachable from this environment, so revisions are not tracked. These are market series, so revisions are negligible.
  - Yahoo daily closes: ^GSPC and RSP.
  - FOMC meeting dates 1994-2026 from federalreserve.gov (`run/Z_parse_fomc_calendar.py`), and the fed funds target (DFEDTAR 1994-2008, DFEDTARU 2008+).
  - A ZQ futures snapshot via IBKR: a baseline today and a fresh one on 8 Dec.

### 1.2 FOMC events

- **Decision day** = the last day of each meeting listed on the Fed's calendar pages.
- **Scheduled** = a "Meeting" with no "(unscheduled)" or "(cancelled)" tag.
- **Excluded from H5-H8:** conference calls, unscheduled meetings and the 2003-09-15 special session (no policy statement). They are listed separately in `outputs/unscheduled_meetings.csv`.
- **Sample:** scheduled decision days from 1994-02-04 to 2026-10-28. The 2026-12-09 meeting is the out-of-sample event.
- **Hike** = 1 if the fed funds target (upper bound from 2008-12-16) on the next business day exceeds its value on the previous business day.

### 1.3 FactSet earnings momentum (not Wilson's revision ratio)

- **Series:** `fwd_12m_eps` from `factset_earnings_insight_metrics_weekly.csv`. It is called **"FactSet earnings momentum"** everywhere, never "revision ratio".
- **It is computed, not parsed:** `fwd_12m_eps` = S&P close / parsed forward P/E, matching that ratio within 0.8%. P/E is printed to one decimal, so each weekly EPS value carries about ±0.3% rounding noise.
- **Momentum** = the 13-week % change in `fwd_12m_eps`: the issue on or before date t, against the issue on or before t - 91 days.
- **Point in time:** only issues dated on or before the event date are used.
- **Parse check (done):** 20 random (issue, field) pairs, seed 7, across `fwd_pe`, the guidance counts, `bottom_up_qtr_change_pct` and `eps_growth_pct`. **20 of 20 match the source sentence**, an error rate of 0%; the one-sided 95% upper bound is about 14% for n = 20. File: `outputs/factset_parse_spotcheck_20.csv`. No PDFs were downloaded.

## 2. Skills and routes

All five skills are installed in this environment. Their SKILL.md files were read in this session, and their rules are applied below:
- `fomc-reaction`: H5, H6 and the 9 Dec scoring;
- `data-surprise-map`: section 4;
- `tail-audit`: every regression in H5, H6 and H8;
- `small-sample-truth`: H7 and any event count under 30;
- `statement-delta`: the December vs October statement on 9 Dec.

## 3. Hypotheses

**Common settings**
- **Returns:** r_SPX is the ^GSPC close-to-close log return on the decision day, in %.
- **Yield moves:** d2y = DGS2(decision day) - DGS2(previous business day), in bp; the same for DGS10, DFII10 and T10YIE.
- **HAC errors:** Newey-West with lag = floor(4 (n/100)^(2/9)), at least 1.
- **Significant** = two-sided p < 0.05 under OLS-HAC.
- **Benjamini-Hochberg at q = 0.10** over this family of 6 primary p-values: H5 b, c and d; the H6 difference; the H8 HY slope; the H8 CCC-BB slope. "Significant after BH" means BH-adjusted p < 0.10. H7 is Bayesian and has no p-value in the family.
- **tail-audit** on every regression: OLS-HAC vs a multivariate-t fit by EM (weights (nu + p)/(nu - 2 + delta), nu by 1-D likelihood); Hill index on residuals at k = 5% and 10% of n; the 10 lowest-weight dates; the LR boundary test (5% critical value 2.71).
  - **Tail-audit labels:** HOLDS (same sign and significance in both fits), WEAK (same sign but significance changes, or the coefficient moves more than 25%), KILLED (sign flips, or significance exists in one fit only).

### H5 Surprise, not hike (scheduled FOMC days 1994+)

- **Model:** r_SPX = a + b d2y + c Hike + d Hike x d2y, OLS-HAC.
- **Verdict**
  - **HOLDS:** b < 0, significant after BH, and tail-audit HOLDS on b. Also c and d **not** significant after BH.
  - **WEAK:** b < 0 and significant but tail-audit WEAK, or d significant after BH (the hike changes the slope).
  - **KILLED:** c < 0 and significant after BH with b in the model (the prompt's kill), or b not significantly negative in either fit.
  - **INCONCLUSIVE:** not used (n is large).
- **Sizing number:** 10 x b = the % S&P move per +10bp of 2y path surprise, with a 90% HAC interval and the t-fit value.

### H6 Channel (scheduled FOMC days 2003+)

- **Model:** r_SPX = a + bR dDFII10 + bB dT10YIE, OLS-HAC.
- **Test:** H0: bR - bB = 0 (Wald, HAC).
- **HOLDS:** bR < bB with the difference significant after BH, and tail-audit HOLDS on the difference. **WEAK:** the difference is significant in only one fit, or tail-audit WEAK. **KILLED:** bR >= bB, or the difference is not significant in either fit.

### H7 Earnings offset (hawkish FOMC surprises 2011+)

- **Events:** scheduled decision days from 2011-04-21 (the first FactSet issue) to 2026-08-31 (so 63 sessions of outcome exist), with d2y >= +5bp. Events within 21 sessions of the previous kept event are clustered, keeping the first. **Effective N** = the number of clusters.
- **Groups:** FactSet earnings momentum at the event above vs at-or-below its **expanding median**, computed over all weekly values from the first issue to the event date (point in time).
- **Outcome:** 63-session S&P price return > 0.
- **Posteriors:** Beta(1,1) for each group. Report the posterior means, 90% intervals, P(above > below) by Monte Carlo (seed 7, 200,000 draws), and the 90% interval of the difference.
- **Verdict**
  - **INCONCLUSIVE by rule** if effective N in either group is < 8. Results are then reported descriptively, with full event lists (N < 10).
  - Otherwise, small-sample-truth: **HOLDS** if the 90% interval of the difference excludes 0 (above > below); **WEAK** if P(above > below) is in [0.75, 0.95]; **KILLED** otherwise.
- **Robustness**
  - (i) `guidance_breadth` instead of momentum (same expanding-median split, the latest issue on or before the event);
  - (ii) a full-sample median split instead of the expanding one (this has look-ahead and is labelled so).

### H8 Credit transmission (scheduled FOMC days 1997+)

- **Outcome:** the change in ICE BofA HY OAS over (t, t+20] = HY(t+20) - HY(t), in bp. Secondary: CCC minus BB OAS over the same window. Sessions are trading days of the OAS series.
- **Model:** outcome = a + s d2y(t), OLS-HAC.
- **HOLDS:** s > 0 for HY, significant after BH, and tail-audit HOLDS. **WEAK:** the significance holds in one fit only, or only for CCC-BB. **KILLED:** s <= 0, or not significant in either fit.
- **Also reported (descriptive, not in the BH family):** the FOMC-day credit-to-equity beta, the same-day change in HY OAS (bp) regressed on r_SPX (%), i.e. bp per 1% of S&P. Tail-audit is run on it as well.

### Ledger

Every regression, variant and count goes in `outputs/ledger.csv` (test_id, hypothesis, statistic, n, p_or_posterior, BH p, timestamp). Killed results are reported as prominently as survivors.

## 4. Data-surprise map (run now; rerun after each release this week)

- **Releases** (pack `2_consensus_vs_actual`): ISM Manufacturing, ISM Services, nonfarm payrolls, unemployment rate, JOLTS, CPI MoM, core CPI MoM, CPI YoY, core CPI YoY.
- **Event:** a release day (ET) with a consensus. The response is the DGS2 change on that day vs the previous business day (bp; end-of-day data, so other news on the same day is mixed in).
- **Model:** per release, d2y = a + b z, where z = `surprise_z_rolling36`, with HAC errors.
  - **Windows:** current = the 36 months to 2026-11-30; prior = the 36 months before that; also the full sample.
  - **Tail-robust:** a t-fit of the same model, plus the model without the largest-|z| event.
  - **Same-day releases:**
    - NFP and unemployment share a day: they are also fitted jointly, as d2y on both z.
    - CPI MoM, core MoM, YoY and core YoY share a day: core MoM and headline MoM are also fitted jointly.
- **Output:** a ranking of releases by current b with 90% intervals, the rank change vs the prior window, the expected 2y move for a 1-sigma surprise (= b, in bp), and the implied 10y move (b x the 2y-10y beta, re-estimated on 2026 daily data).
- **Verdict per release** (claim: "release X matters more now"):
  - **HOLDS:** current b significantly above prior b (difference z > 1.96);
  - **WEAK:** higher, but not significantly;
  - **KILLED:** current b <= prior b;
  - **INCONCLUSIVE:** fewer than 12 events in the current window.

  These p-values form their own BH family (q = 0.10), separate from H5-H8.
- **This week's releases** (US dates per the pack): JOLTS and ISM Manufacturing on 1 Dec, ISM Services on 3 Dec, NFP on 4 Dec. After each one, `run/append_release.py` appends the actual, the surprise z (scaled by the trailing 36-release SD) and the actual 2y move to `outputs/surprise_log.csv`. The 9 Dec priced path is then re-read from a fresh ZQ snapshot.

## 5. 9 Dec FOMC: pre-registered reads (scored on the day with `fomc-reaction`)

**Inputs** (`run/score_dec9.py`), all 9 Dec close vs 8 Dec close unless stated:
- d2y, d10y, dDFII10 and dT10YIE (FRED);
- S&P 500 and RSP returns (Yahoo);
- the AI cohort return: the equal-weight mean of the 16 supplier-side names from the Blue Tsunami 23-name list (`data/ai_cohort_blue_tsunami_23.csv`). All 20 AI-chain names are used as robustness;
- HY OAS from 8 Dec to t+5 sessions (FRED / ICE);
- the 2s10s change;
- the December SEP median 2027 dot, against September's 4.125 (entered by hand from the SEP).

**Reads**
- **(a) Priced in:** |d2y| < 5bp **and** the median 2027 dot is unchanged at 4.125. Any S&P fall beyond -1% is then read as noise or (e).
- **(b) Guidance shock:** d2y >= +5bp, with >= 60% of d10y carried by dDFII10 (d10y > 0). Expected S&P move = the H5 slope x d2y. Scored as **hit** if the actual S&P move is the same sign and within +/- 1 percentage point of that.
- **(c) Growth scare:** dT10YIE < 0 on the day, **and** HY OAS widens by >= 15bp within 5 sessions, **and** the 2s10s flattens on the day.
- **(e) Misattribution:** the AI cohort minus RSP is < -2pp on the day, while |RSP| <= 0.5%.
- **Falsifier:** |d2y| < 5bp **and** S&P < -2% **and** RSP < -1.5%. This kills both (a) and (e) as explanations.

**Also on 9 Dec**
- `statement-delta`: the December statement vs October (redline, net score), scored relative to pricing.
- The Kuttner surprise from the December ZQ contract (d = 9, N = 31), using the 8 Dec snapshot as the pre-meeting price.

**At 4 and 8 weeks** (issues around 8 Jan and 5 Feb 2027, downloaded with the pack's downloader)
- **(c) vs (d):** (d) earnings offset is supported if the FactSet 13-week earnings momentum is >= 0 at both 4 and 8 weeks; (c) growth scare is supported if it is < 0 at 8 weeks; otherwise unresolved.
- **Reversal check:** record whether the Fed signals a pause or reversal by the 27 Jan 2027 statement (the peak-hawk H3 split). The text is checked from federalreserve.gov.

## 6. Pre-registered limitations

- **End-of-day data,** so other news on the same day is mixed into every FOMC-day and release-day response.
- **The 2y move is a path-surprise proxy,** not a Kuttner surprise. Futures history is not available here.
- **FactSet momentum** is a derived EPS series with rounding noise, and only covers 2011+.
- **The consensus is Investing.com's,** not Bloomberg's.
- **CRWV credit** is context only; no inference is drawn from it.
