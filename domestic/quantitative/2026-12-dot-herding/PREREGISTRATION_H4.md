# Pre-registration addendum: H4 strategic signalling (not run)

Written 2026-12-21 in the follow-up PR, **before H4 is run**. H4 is not run in this PR. This addendum does not change PREREGISTRATION.md, its tests, its BH family or its verdicts. H4 forms its own family.

## Hypothesis

**H4, strategic signalling:** participants push their dot **away** from the committee median, in the direction their own forecasts already point, to pull the median their way. This is the opposite of herding.

- Under H4, a participant whose rule-implied rate is above the previous median places the dot even higher than the rule implies, and one below places it lower.
- Under herding (H1) the sign is reversed.

## Data

- **Confirmatory sample:** the four 2021 SEP compilations and their participant keys, due about January 2027 on the Fed's 5-year schedule. These are out of sample: no 2021 individual projection had been seen when this was written.
- **Exploratory only:** the same test on 2012-2020 (already used in T2 and T3). Reported, never decisive.

## Test

- **Rule:** the pooled all-SEP T2 rule of the main study (own year-ahead core PCE, own unemployment gap, own longer-run rate, meeting fixed effects), with coefficients **frozen at the 2012-2020 estimates in `outputs/results.json` (T2b)**.
- **For each participant i at SEP t:**
  - fitted_i = the rule-implied year-ahead dot (meeting fixed effect from SEP t);
  - resid_i = dot_i - fitted_i;
  - signal_i = fitted_i - median_{t-1} (previous SEP's median year-ahead dot, fixed-event as in T3).
- **Model:** resid_i = a_t + s signal_i + e_i, with SEP fixed effects and SEs clustered by person.
- **H4a (primary):** s > 0, one-sided.
- **H4b (placebo):** replace median_{t-1} with a random other participant's previous dot (500 draws, seed 7). p = the share of placebo s at or above the actual s.
- **Correction:** BH at q = 0.10 over H4a and H4b.

## Kill conditions

- **H4 killed if** s <= 0, or H4b placebo p >= 0.10.
- **INCONCLUSIVE if** fewer than 40 participant rows have all fields, or the 2021 compilation is not published by 30 June 2027.

## Known weakness, stated in advance

**Measurement error biases s.** Noise in own forecasts enters fitted_i, which pushes s toward a negative value.
- That makes H4a conservative: it is biased against finding signalling.
- It also makes a negative s weak evidence for herding. A negative s is not read as support for H1.
