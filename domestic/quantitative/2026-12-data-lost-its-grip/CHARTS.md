# Charts: Has data lost its grip on Fed pricing?

As of 2026-12-14 (yields through 2026-12-10).

> **Data integrity:** All series measured, none starred. Surprises use Investing.com consensus (not the Bloomberg median), standardised by the trailing 36 releases only. Daily closes include other news. Pack verdict: KILLED: the charts contradict the claim that data lost its grip after commitment.

| # | Finding | Method |
|---|---|---|
| 1 | [Data's grip on the 2y is normal now: rolling sensitivity 0.92, 50th percentile](#exhibit-1) | Rolling regression (trailing 24 release days), H4 |
| 2 | [After the Fed commits, the 2y reacts at least as much to data, not less](#exhibit-2) | Event regression with POST interaction, H1a |
| 3 | [Dovish data still buys relief after commitment](#exhibit-3) | Split-slope regression, H2 |
| 4 | [Dropping any one cycle never produces real dampening; the best case is d = -0.03](#exhibit-4) | Leave-one-cycle-out re-estimation |

## Exhibit 1

**Data's grip on the 2y is normal now: rolling sensitivity 0.92, 50th percentile**

![Exhibit 1: Data's grip on the 2y is normal now: rolling sensitivity 0.92, 50th percentile](charts/01-rolling-sensitivity.svg)

- **Takeaway:** Sensitivity was several times normal in 2022-23 and is back near 1. Nothing suggests data has lost its grip in Dec 2026.
- **Method:** Rolling regression (trailing 24 release days), H4
- **Sources:** Investing.com consensus (trailing-36 z), FRED DGS2; non-ZLB primary release days 2016-2026
- **Data:** [01-rolling-sensitivity.csv](charts/01-rolling-sensitivity.csv)

## Exhibit 2

**After the Fed commits, the 2y reacts at least as much to data, not less**

![Exhibit 2: After the Fed commits, the 2y reacts at least as much to data, not less](charts/02-post-vs-normal.svg)

- **Takeaway:** d = +0.47 (se 0.34): the POST line is steeper. H1a KILLED.
- **Method:** Event regression with POST interaction, H1a
- **Sources:** Investing.com consensus (trailing-36 z), FRED DGS2; non-ZLB primary release days 2016-2026
- **Data:** [02-post-vs-normal.csv](charts/02-post-vs-normal.csv)

## Exhibit 3

**Dovish data still buys relief after commitment**

![Exhibit 3: Dovish data still buys relief after commitment](charts/03-asymmetry.svg)

- **Takeaway:** gamma- rises from 1.10 to 1.53 in POST. The difference-in-differences is +0.05 and flips sign in the t-fit. H2 KILLED.
- **Method:** Split-slope regression, H2
- **Sources:** Investing.com consensus (trailing-36 z), FRED DGS2; non-ZLB primary release days 2016-2026
- **Data:** [03-asymmetry.csv](charts/03-asymmetry.csv)

## Exhibit 4

**Dropping any one cycle never produces real dampening; the best case is d = -0.03**

![Exhibit 4: Dropping any one cycle never produces real dampening; the best case is d = -0.03](charts/04-leave-one-cycle-out.svg)

- **Takeaway:** Only dropping 2022-23 moves H1a d below zero, to -0.03. The H2 statistic stays near zero throughout.
- **Method:** Leave-one-cycle-out re-estimation
- **Sources:** Investing.com consensus (trailing-36 z), FRED DGS2; non-ZLB primary release days 2016-2026
- **Data:** [04-leave-one-cycle-out.csv](charts/04-leave-one-cycle-out.csv)
