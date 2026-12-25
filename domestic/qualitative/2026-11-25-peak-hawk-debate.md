Version: v2, 2026-12-25

# Peak hawk or 2018 replay? The Waller 50bp debate - 2026-11-25

**Type:** qualitative | **Region:** US/Fed

## Summary
Each camp's claim was tested in `domestic/quantitative/2026-11-peak-hawk-or-2018/`. The evidence rejects "peak hawkishness". It does not settle the 2018 replay: v2 (25 Dec 2026) moves that camp's claim from KILLED to INCONCLUSIVE, because it rests on 13 cases. It fits the credit/overshoot camp best: the equity drop is pocketed in AI and low-grade credit, while aggregate financial conditions stay loose.

## Detail

The trigger: Governor Waller's 10 Nov 2026 speech said a 50bp hike "should be considered" in December if October core CPI came in around 0.3% or higher (it printed **+0.30% m/m**, FRED CPILFESL). A later CNBC interview (18 Nov) reportedly went further; this note could not verify that interview from a primary source.

| Camp | Claim (as summarised in the study brief) | Source | Tested by | Verdict |
|---|---|---|---|---|
| 2018 camp (e.g. Hugh Hendry) | This rhymes with the Dec 2018 hike into a falling tape, followed by a sharp low and a strong bounce once the Fed pivoted | Commentary as summarised in the brief; no primary link located or verified | H3, small-sample-truth: 13 events since 1954 of hikes into a >=10% drawdown | **INCONCLUSIVE** unconditionally (v1 said KILLED): 5/13 sharp low and bounce vs a 45% base rate, too few cases to rule out a modest edge. Conditional on a Fed reversal: 4/5 vs 1/8 without. Today's tape (-7.9%) is not yet in the event class. |
| Credit / overshoot camp (e.g. Quoth the Raven, Craig Shapiro) | Watch credit; inflation has overshot for years; the Fed should work through the wealth channel, not deliver an early put | Commentary as summarised in the brief; no primary link located or verified | H4, symptom-evaluation; H2, reaction-function | H4 **WEAK** for "credit confirms broad transmission": credit stress is in CCC (+139bp vs BB) and AI names, while Baa-10y sits at its 5th percentile since 2000 and NFCI is unchanged. That supports their "watch credit" and "conditions still loose" points. H2 **INCONCLUSIVE**. |
| Peak-hawk view | The minutes plus speaker comments are peak or near-peak hawkishness for a Warsh-led Fed | Commentary as summarised in the brief. Warsh as Chairman is **verified** (Oct 2026 minutes) | H1: fedspeak-score, fed-priced, statement-delta | **KILLED**: markets price 41bp of the 50bp floated by January, and the minutes escalated (+2 judgement score, two hawkish dissents). A keyword scorer reads the minutes as net dovish, which also fails "peak". |
| Opposite view | The real risk is still insufficient restriction | Commentary as summarised in the brief | H2, reaction-function (96 rule variants) | **INCONCLUSIVE**: the rule band is 3.18 / 4.20 / 7.38, too wide to judge. 90% of variants and the market's 12-month path (~4.5%) sit above the 3.88% actual. |

Official voices in the same window (primary, federalreserve.gov): Cook (20 Nov) called financial conditions "too accommodative"; Bowman (10 Nov) said conditions "have tightened a bit". The Oct minutes record that "a couple of participants" saw a case for more than 25bp.

## Data / references
- Study folder: `domestic/quantitative/2026-11-peak-hawk-or-2018/` (PREREGISTRATION.md, SOURCES.md, RESULT.md, outputs/ledger.csv)
- Waller, 10 Nov 2026: https://www.federalreserve.gov/newsevents/speech/waller20261110a.htm
- FOMC minutes, Oct 27-28 2026: https://www.federalreserve.gov/monetarypolicy/fomcminutes20261028.htm
- FOMC statement 30 Jan 2019 (the 2018 "pivot"): https://www.federalreserve.gov/newsevents/pressreleases/monetary20190130a.htm
- The commentators' own posts were not retrieved; their claims are recorded as the brief summarised them and should be checked against the originals before quoting.

## Refresh after the 9 Dec 2026 FOMC (added 9 Dec 2026)

Numbers from `domestic/quantitative/2026-11-peak-hawk-or-2018/RESULT.md` (refresh section) and the 9 Dec statement and SEP on federalreserve.gov.

- **Peak camp:** still not supported. The Fed hiked to **4.00-4.25%** and raised the median 2027 dot to **4.625%** from **4.125%**.
- **Not-tight-enough camp:** still unproven.
  - **56 of 96** rule variants (**58%**) sit above the new **4.125%** midpoint, down from 90% at 3.88%.
  - The rules still disagree too widely (3.18 / 4.20 / 7.38) to settle it.
- **Credit camp:** still partly backed. The riskiest junk bonds have widened **+116bp** versus safer junk bonds since the October high, while broad spreads stay near historic lows.

## 2018 camp recheck (added 25 Dec 2026; post-hoc)

**The verdict moves from KILLED to INCONCLUSIVE.** This note copies its number from H3 of `domestic/quantitative/2026-11-peak-hawk-or-2018/` (now v2). It rests on the **same 13 cases** and is not separate evidence.

- 5 of 13 gives a 90% range of **21% to 61%** for the true rate. That rules out "about two times in three", not "a bit more than half".
- A true rate of 60% would have been found **35%** of the time. The 60% mark was chosen after the result was known.
- The numbers come from `run/check_h3_power.py` in the study folder. No second script is kept here, because there is no second dataset.
- Earlier version: [versions/v1](2026-11-25-peak-hawk-debate/versions/v1/2026-11-25-peak-hawk-debate.md). Changes: [REVISIONS.md](2026-11-25-peak-hawk-debate/REVISIONS.md).

Kill basis: fw-2026-11-25-peak-hawk-debate-2018-camp | smallest effect that matters 60% true rate | 90% range 21% to 61% | chance of finding it 35%

The line above does not support a kill, which is why the verdict is inconclusive.
