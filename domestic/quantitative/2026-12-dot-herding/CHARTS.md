# Charts: Dot herding

As of 2026-12-21.

> **Data integrity:** All series measured, none starred. Macro dispersion uses 0.2-point histogram bucket midpoints; 2026 is aggregate-only and its T2 ratio is a projection. Pack verdict: INCONCLUSIVE for herding (v5; v1 to v4 said KILLED): charts 1-3 and 5 show no squeeze, but the test would have caught a 30% one only about 15% of the time. Chart 4 is **withdrawn as evidence** in v4: its test cannot identify a pull toward the median. The earlier version is in [versions/v3/](versions/v3/CHARTS.md).

| # | Finding | Method |
|---|---|---|
| 1 | [Dec 2026: H0 not rejected (low power, N=14)](#exhibit-1) | Cross-section regression of rate SD on core PCE and unemployment SD, 14 Decembers (T1h) |
| 2 | [Relative to inflation views, the 2026 dots sit mid-pack, 6th tightest of 15](#exhibit-2) | Base rate, rank among December SEPs (T1b) |
| 3 | [Dots are usually more dispersed than own forecasts imply, not less](#exhibit-3) | Leave-one-meeting-out rule, December SEPs 2012-2020 plus 2026 projection (T2a, T2c) |
| 4 | [Withdrawn: g is the same whatever the target, median or not](#exhibit-4) | Fixed-event revision panel with random-peer placebo (T3a, T3b), withdrawn in v4 |
| 5 | [No significant 2026 compression among private forecasters](#exhibit-5) | FOMC vs SPF rate/inflation dispersion ratios (T4) |

## Exhibit 1

**Dec 2026: H0 not rejected (low power, N=14)**

![Exhibit 1: Dec 2026: H0 not rejected (low power, N=14)](charts/01-dispersion-vs-macro.svg)

- **Takeaway:** Actual 0.29 vs predicted 0.30; 90% interval 0.09 to 0.50.
- **Method:** Cross-section regression of rate SD on core PCE and unemployment SD, 14 Decembers (T1h)
- **Sources:** Federal Reserve SEP compilations 2012-2020 (with participant keys) and accessible SEP tables 2021-2026
- **Data:** [01-dispersion-vs-macro.csv](charts/01-dispersion-vs-macro.csv)

## Exhibit 2

**Relative to inflation views, the 2026 dots sit mid-pack, 6th tightest of 15**

![Exhibit 2: Relative to inflation views, the 2026 dots sit mid-pack, 6th tightest of 15](charts/02-ratio-by-december.svg)

- **Takeaway:** Rate SD / core PCE SD 1.31, 36th percentile.
- **Method:** Base rate, rank among December SEPs (T1b)
- **Sources:** Federal Reserve SEP compilations 2012-2020 (with participant keys) and accessible SEP tables 2021-2026
- **Data:** [02-ratio-by-december.csv](charts/02-ratio-by-december.csv)

## Exhibit 3

**Dots are usually more dispersed than own forecasts imply, not less**

![Exhibit 3: Dots are usually more dispersed than own forecasts imply, not less](charts/03-excess-tightness.svg)

- **Takeaway:** Pooled ratio 1.82; 2026 projected 1.42, inside the historical range.
- **Method:** Leave-one-meeting-out rule, December SEPs 2012-2020 plus 2026 projection (T2a, T2c)
- **Sources:** Federal Reserve SEP compilations 2012-2020 (with participant keys) and accessible SEP tables 2021-2026
- **Data:** [03-excess-tightness.csv](charts/03-excess-tightness.csv)

## Exhibit 4

**Withdrawn: g is the same whatever the target, median or not**

![Exhibit 4: Withdrawn: g is the same whatever the target, median or not](charts/04-revision-pull.svg)

- **Takeaway:** g is 0.24 with the median, 0, 100 or a random number per meeting as the target. It measures ordinary mean reversion of a participant's own dot. The placebo is lower (0.12) only because one peer's dot adds noise.
- **Method:** Fixed-event revision panel with random-peer placebo (T3a, T3b)
- **Sources:** Federal Reserve SEP compilations 2012-2020 (with participant keys) and accessible SEP tables 2021-2026
- **Data:** [04-revision-pull.csv](charts/04-revision-pull.csv)

## Exhibit 5

**No significant 2026 compression among private forecasters**

![Exhibit 5: No significant 2026 compression among private forecasters](charts/05-fomc-vs-spf.svg)

- **Takeaway:** SPF 2026 ratio 1.56, above its median 1.24: no common-information compression.
- **Method:** FOMC vs SPF rate/inflation dispersion ratios (T4)
- **Sources:** Federal Reserve SEP compilations 2012-2020 (with participant keys) and accessible SEP tables 2021-2026; Philadelphia Fed SPF
- **Data:** [05-fomc-vs-spf.csv](charts/05-fomc-vs-spf.csv)
