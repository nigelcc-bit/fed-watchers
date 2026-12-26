# Charts: Hiking into supply?

As of 2026-12-12 (SF Fed data through Oct 2026).

> **Data integrity:** All series measured, none starred. The SF Fed split is the latest vintage (revision look-ahead); FOMC and hike shares are lagged 2 months. Oct 2026 y/y spans the Oct 2025 shutdown; the Atlanta Fed tracker is blank for Oct 2026. Pack verdict: KILLED for the Shapiro stress claim (charts 4-5 contradict it); charts 1-2 support reading (b).

| # | Finding | Method |
|---|---|---|
| 1 | [Demand now supplies 1.27pp of 3.26% core; supply's share is low](#exhibit-1) | Stacked contributions, tightening periods shaded |
| 2 | [Demand-driven core is 1.27pp, about double its on-target average](#exhibit-2) | Level vs reference band (months with core 1.75-2.25%) |
| 3 | [A supply-heavy, cooling mix lifts the odds of disinflation a little; today is not in it](#exhibit-3) | Conditional frequency, thinned windows, Beta(1,1) intervals |
| 4 | [Stocks do not take hawkish surprises worse when inflation is supply-driven](#exhibit-4) | FOMC-day regression with interaction, OLS-HAC 90% CI |
| 5 | [After hikes, conditions tightened no more in supply regimes; if anything, less](#exhibit-5) | Event study, mean NFCI change after 52 hikes 1994-2026 |
| 6 | [Wage growth is mid-range while demand-driven inflation is high](#exhibit-6) | Level comparison on two axes (descriptive only) |

## Exhibit 1

**Demand now supplies 1.27pp of 3.26% core; supply's share is low**

![Exhibit 1: Demand now supplies 1.27pp of 3.26% core; supply's share is low](charts/01-contributions.svg)

- **Takeaway:** Supply share is 33%, the 13th percentile since 1969. Unlike 1974-81 and 2021-22, today's core inflation is not mainly supply-driven.
- **Method:** Stacked contributions, tightening periods shaded
- **Sources:** SF Fed supply/demand PCE (latest vintage); FRED DFEDTAR, DFEDTARU, FEDFUNDS
- **Data:** [01-contributions.csv](charts/01-contributions.csv)

## Exhibit 2

**Demand-driven core is 1.27pp, about double its on-target average**

![Exhibit 2: Demand-driven core is 1.27pp, about double its on-target average](charts/02-demand-vs-band.svg)

- **Takeaway:** Above the band's 90th percentile (0.93) and rising 3 months running: H1 reading (b). Live-test lines at 1.35 and 1.20.
- **Method:** Level vs reference band (months with core 1.75-2.25%)
- **Sources:** SF Fed supply/demand PCE (latest vintage)
- **Data:** [02-demand-vs-band.csv](charts/02-demand-vs-band.csv)

## Exhibit 3

**A supply-heavy, cooling mix lifts the odds of disinflation a little; today is not in it**

![Exhibit 3: A supply-heavy, cooling mix lifts the odds of disinflation a little; today is not in it](charts/03-h2-momentum.svg)

- **Takeaway:** 22/50 vs a 32.6% base; WEAK, fails BH. Today meets neither condition.
- **Method:** Conditional frequency, thinned windows, Beta(1,1) intervals
- **Sources:** SF Fed supply/demand PCE (latest vintage); FRED MEDCPIM094SFRBCLE, PCETRIM12M159SFRBDAL, PCETRIM1M158SFRBDAL
- **Data:** [03-h2-momentum.csv](charts/03-h2-momentum.csv)

## Exhibit 4

**Stocks do not take hawkish surprises worse when inflation is supply-driven**

![Exhibit 4: Stocks do not take hawkish surprises worse when inflation is supply-driven](charts/04-h3-spx-by-regime.svg)

- **Takeaway:** Interaction +0.041 (90% CI -0.084 to +0.165); t-fit flips sign and does not rule out a doubling. H3 INCONCLUSIVE (v4; was KILLED). The chart title is the v1 wording and is stronger than the evidence.
- **Method:** FOMC-day regression with interaction, OLS-HAC 90% CI
- **Sources:** hike-and-equities event panel (Yahoo ^GSPC, FRED DGS2); SF Fed supply/demand PCE (latest vintage)
- **Data:** [04-h3-spx-by-regime.csv](charts/04-h3-spx-by-regime.csv)

## Exhibit 5

**After hikes, conditions tightened no more in supply regimes; if anything, less**

![Exhibit 5: After hikes, conditions tightened no more in supply regimes; if anything, less](charts/05-h4-nfci-after-hikes.svg)

- **Takeaway:** Supply minus demand -0.029 at 8 weeks: wrong sign for Shapiro. H4 KILLED.
- **Method:** Event study, mean NFCI change after 52 hikes 1994-2026
- **Sources:** FRED NFCI, DFEDTAR, DFEDTARU; SF Fed supply/demand PCE (latest vintage)
- **Data:** [05-h4-nfci-after-hikes.csv](charts/05-h4-nfci-after-hikes.csv)

## Exhibit 6

**Wage growth is mid-range while demand-driven inflation is high**

![Exhibit 6: Wage growth is mid-range while demand-driven inflation is high](charts/06-wages-vs-demand.svg)

- **Takeaway:** 3.9% wage growth is the 58th percentile since 1997. Two axes: do not read the crossing points as meaningful.
- **Method:** Level comparison on two axes (descriptive only)
- **Sources:** Atlanta Fed Wage Growth Tracker; SF Fed supply/demand PCE (latest vintage)
- **Data:** [06-wages-vs-demand.csv](charts/06-wages-vs-demand.csv)
