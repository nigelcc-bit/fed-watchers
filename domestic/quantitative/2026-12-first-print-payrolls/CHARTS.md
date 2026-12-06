# First-print payrolls: chart pack (interim, exhibits 6-8)

As of 2026-12-06.

> **Data integrity:** Exhibits 1-5 (revision distribution, collection rate, P2 conditional frequency, birth-death, P4 scorecard) need the user pack payroll_revisions_q5_pack.zip, which was not available on 6 Dec. Starred (*) Dallas Fed values are as quoted in the study prompt, not read from the pack. Pack verdict: INCONCLUSIVE (decisive exhibits 1-5 missing).

| # | Finding | Method |
|---|---|---|
| 6 | [Markets do not clearly fade the payroll print](#exhibit-6) | event study (P5) |
| 7 | [The latest breakeven cannot be pinned down](#exhibit-7) | rolling regression (P6) |
| 8 | [Exit-driven unemployment falls reverse about as often as others](#exhibit-8) | conditional frequency (P7) |

## Exhibit 6

**Markets do not clearly fade the payroll print**

![Exhibit 6: Markets do not clearly fade the payroll print](charts/06-2y-coefficient-path.svg)

- **Takeaway:** Full sample: payroll coefficient keeps 86% of its day-one size by t+3 vs 117% for unemployment, not significant. In 2023-26 the payroll effect grows instead.
- **Method:** event study (P5)
- **Sources:** FRED DGS2; Investing.com consensus
- **Data:** [06-2y-coefficient-path.csv](charts/06-2y-coefficient-path.csv)

## Exhibit 7

**The latest breakeven cannot be pinned down**

![Exhibit 7: The latest breakeven cannot be pinned down](charts/07-rolling-breakeven.svg)

- **Takeaway:** Point estimate -23k sits near the Dallas Fed figure, but the 90% interval spans hundreds of thousands. Interim: current vintage, not 3rd estimate.
- **Method:** rolling regression (P6)
- **Sources:** FRED UNRATE, PAYEMS; Dallas Fed as quoted*
- **Data:** [07-rolling-breakeven.csv](charts/07-rolling-breakeven.csv)

## Exhibit 8

**Exit-driven unemployment falls reverse about as often as others**

![Exhibit 8: Exit-driven unemployment falls reverse about as often as others](charts/08-exit-episodes.svg)

- **Takeaway:** 25% vs 22% reversal; no meaningful difference. Wage growth slowed less often after exit episodes.
- **Method:** conditional frequency (P7)
- **Sources:** FRED household survey and AHE
- **Data:** [08-exit-episodes.csv](charts/08-exit-episodes.csv)
