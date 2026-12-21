# Charts: Dot herding

As of 2026-12-21.

> **Data integrity:** All series measured, none starred. Macro dispersion uses 0.2-point histogram bucket midpoints; 2026 is aggregate-only and its T2 ratio is a projection. Pack verdict: KILLED for herding as pre-registered (charts 1-3, 5), with the revision pull (chart 4) shown as the surviving component.

| # | Finding | Method |
|---|---|---|
| 1 | [Dec 2026 dots are exactly as dispersed as history predicts](#exhibit-1) | Cross-section regression of rate SD on core PCE and unemployment SD, 14 Decembers (T1h) |
| 2 | [Relative to inflation views, the 2026 dots sit mid-pack, 6th tightest of 15](#exhibit-2) | Base rate, rank among December SEPs (T1b) |
| 3 | [Dots are usually more dispersed than own forecasts imply, not less](#exhibit-3) | Leave-one-meeting-out rule, December SEPs 2012-2020 plus 2026 projection (T2a, T2c) |
| 4 | [Revisions pull toward the median about twice as hard as toward a random peer](#exhibit-4) | Fixed-event revision panel with random-peer placebo (T3a, T3b) |
| 5 | [Private forecasters are not unusually tight in 2026 either](#exhibit-5) | FOMC vs SPF rate/inflation dispersion ratios (T4) |

## Exhibit 1

**Dec 2026 dots are exactly as dispersed as history predicts**

![Exhibit 1: Dec 2026 dots are exactly as dispersed as history predicts](charts/01-dispersion-vs-macro.svg)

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

**Revisions pull toward the median about twice as hard as toward a random peer**

![Exhibit 4: Revisions pull toward the median about twice as hard as toward a random peer](charts/04-revision-pull.svg)

- **Takeaway:** g 0.24 vs placebo 0.12: real drift toward the median, but it does not compress dots below the rule.
- **Method:** Fixed-event revision panel with random-peer placebo (T3a, T3b)
- **Sources:** Federal Reserve SEP compilations 2012-2020 (with participant keys) and accessible SEP tables 2021-2026
- **Data:** [04-revision-pull.csv](charts/04-revision-pull.csv)

## Exhibit 5

**Private forecasters are not unusually tight in 2026 either**

![Exhibit 5: Private forecasters are not unusually tight in 2026 either](charts/05-fomc-vs-spf.svg)

- **Takeaway:** SPF 2026 ratio 1.56, above its median 1.24: no common-information compression.
- **Method:** FOMC vs SPF rate/inflation dispersion ratios (T4)
- **Sources:** Federal Reserve SEP compilations 2012-2020 (with participant keys) and accessible SEP tables 2021-2026; Philadelphia Fed SPF
- **Data:** [05-fomc-vs-spf.csv](charts/05-fomc-vs-spf.csv)
