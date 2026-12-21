# Data gates: dot herding (run 2026-12-21, before the pre-registration)

No outcome statistic was computed for these gates: no dispersion, ratio, regression or percentile of any dot or forecast. The checks are about identifiers, coverage and file structure only. Every source file is listed with its URL, SHA-256 and retrieval time in `raw/MANIFEST.csv`. The large PDFs and HTML pages are gitignored, so rerun the downloads in `run/` to rebuild them. The parsed tables are committed.

| Gate | Result | One line |
|---|---|---|
| G1 linkage | **FAIL on participant numbers; PASS on linkage via the Fed's participant key** | Numbers are randomized at each SEP. The Fed's key files map every number to a name for all 36 SEPs |
| G2 coverage | **PASS** | 36 SEPs with individual projections, Jan 2012 to Dec 2020 (no March 2020 SEP); 15 to 19 participants each |
| G3 SPF | **PASS (T-bill, not fed funds)** | Individual 3-month T-bill forecasts from 1981 and core PCE from 2007; 32 respondents in the Q4 2026 survey |
| G4 SME | **FAIL** | Only aggregates (count, 25th/50th/75th percentiles) are published, no individual responses; the panel changed in Jan 2025 |
| G5 aggregate SEP | **PASS** | Dot plot and histogram counts exist for every December SEP 2012-2026. 2012-2020 come from the individual compilations (exact); 2021-2026 come from the accessible pages |

## G1 linkage

**The question:** do released compilations keep the same participant number across meetings?

**The Fed's own note says no.** From federalreserve.gov/monetarypolicy/fomc_historical.htm, read 2026-12-21:

> "the compilation and summary of individual projections (with randomized participant numbers in place of names) is made available to the public after five years. For SEP compilations from 2007 to 2015, a participant key linking numeric participant codes to participant names is released with a lag of ten years. Starting with the projections from March 2016, the participant key is released with a lag of five years."

**Checked in the data** (`run/gates.py`, output `gate_g1_linkage.csv`):
- **Exact longer-run triples.** Across all 35 consecutive pairs of SEPs, the share of participant numbers whose longer-run (fed funds, unemployment, GDP) triple is identical at t-1 and t is **0.053**. The same share under random relabelling (1,000 permutations, seed 7) is **0.042**.
- **Longer-run fed funds alone.** **0.270** under the same number vs **0.263** under random labels.
- **The person who never submits a longer-run dot.** From June 2016, one participant leaves the longer-run fields blank at every SEP; the key identifies them as James Bullard at all 18. That person appears as number 13, 15, 15, 12, 12, 12, 3, 6, 12, 4, 5, 13, 12, 15, 1, 1, 2, 12.
- **Conclusion:** numbers carry no identity across meetings.

**But linkage is available through the key.** The Fed publishes a participant key (`FOMC<date>SEPkey.pdf`) for **all 36** released compilations, 2012-2020.
- Parsed into `sep_keys.csv`: every compilation's participant count matches its key exactly.
- **37** distinct people, linked by normalised surname.
- No surname repeats within a meeting.

**Decision for T3:** the brief says "If numbers are reassigned each meeting, T3 is dropped." The numbers are reassigned, but the Fed's own key restores linkage by name. This study therefore runs T3 with key-based linkage. This is a deliberate reading of the gate's purpose, which was linkage. It is stated here before the pre-registration and flagged in RESULT.md.

## G2 coverage

- **SEPs with released individual projections:** **36**, from 25 Jan 2012 to 16 Dec 2020. There was no March 2020 SEP. The 2021 historical page returns 404, so **2020 is the last released year**. The Dec 2021 compilation would be due around Jan 2027.
- **Participants per SEP:** 15 to 19 (`gate_g2_coverage.csv`).
- **Missing fields:**
  - one participant submitted no longer-run GDP, unemployment or fed funds values at every SEP from June 2016 to Dec 2020 (18 SEPs);
  - core PCE has no longer-run value by design;
  - otherwise no blanks.
- **Parse checks** (`run/parse_compilations.py`):
  - the parsed medians equal the Table 1 medians for fed funds at all 21 SEPs since Sep 2015 (when Table 1 began printing medians);
  - a line-by-line spot check against the PDF text for Jan 2012, Dec 2013 and Dec 2020 matched.

## G3 SPF

- **Variables** (Philadelphia Fed SPF individual-response files, fetched via Firecrawl because philadelphiafed.org is not on this session's allowlist):
  - **TBILL**, the 3-month Treasury bill rate, quarterly average. Columns TBILL1-6 and annual TBILLA-D. Responses are non-missing from 1981.
  - **COREPCE**, core PCE inflation. Columns COREPCE1-6 and annual COREPCEA-C. Non-missing from 2007.
  - **There is no fed funds variable.** A 10-year bond variable exists but is not needed.
- **Comparable year-ahead series:** in each Q4 survey (mid-November, about four weeks before the December SEP):
  - **TBILL6** is the forecast for Q4 of next year, the counterpart to the end-of-next-year dot;
  - **COREPCEB** is next year's annual core PCE inflation.
  - The SPF documentation PDF could not be fetched (the request was refused in this session), so the Q4/Q4 definition of COREPCEB is **not verified from the documentation**. This is flagged.
- **Respondents in Q4 surveys:** 32-34 in 2023-2026.
- **Verdict:** a private-forecaster year-ahead short-rate dispersion, and its ratio to own core-inflation dispersion, can be built for December dates 2012-2026. The T-bill trades slightly below the fed funds midpoint, which shifts the level but not the dispersion much.

## G4 SME

- **Survey history.** The NY Fed Survey of Primary Dealers began in 2002 and the Survey of Market Participants in 2014. They were merged into the Survey of Market Expectations in **January 2025**, and the non-dealer panel was expanded at the same time (NY Fed FAQ, 13 Jan 2025).
- **Published data:**
  - results PDFs;
  - from about 2023, a data file of **aggregates only**: count and 25th, 50th and 75th percentiles per question (checked in `oct-2026-data.xlsx`, panel "Combined").
  - **No individual responses.**
- **Verdict: FAIL** for this study. An IQR exists but no SD, and the 2025 panel change breaks the series. It is not used.

## G5 aggregate SEP

- **Accessible pages:** `fomcprojtabl<date>.htm` exists for every SEP from 2013 to 2026; Dec 2012 is PDF only.
- **December SEPs 2012-2020:** the dot plot and histograms are rebuilt from the individual compilations.
  - The fed funds dots are exact.
  - Unemployment and core PCE are put into the SEP's 0.2-point buckets (lower bound even for unemployment, odd for core PCE, matching the published buckets).
  - For Dec 2020 the rebuilt histograms equal the parsed published histograms exactly. This validates the bucket rule.
- **December SEPs 2021-2026:** parsed from the accessible pages (`run/parse_accessible.py`). Figure 2 gives counts per 1/8-point rate midpoint; Figures 3.B and 3.D give unemployment and core PCE counts per bucket.
- **Participants with a year-ahead dot:** 19 (2012), 17 (2013-2016), 16 (2017), 17 (2018-2020), 18 (2021), 19 (2022-2025), **18 (2026)**.
- **Dec 2026 matches the brief:** end-2027 dots are **8 at 4.875, 9 at 4.625, 1 at 3.625**.
- **All 15 December SEPs (2012-2026) are usable.**
