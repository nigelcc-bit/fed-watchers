# Data Dictionary

| file | series | description | source | frequency | units | vintage |
|------|--------|-------------|--------|-----------|-------|---------|
| processed/example.parquet | DGS10 | US 10Y yield | FRED | daily | % | 2026-11-25 |
| processed/peakhawk_fred_series.parquet | long table: series, date, value | All FRED series below, latest vintage | FRED fredgraph.csv | mixed | mixed | 2026-11-25 |
| raw/fred/ANFCI.csv | ANFCI | Chicago Fed adjusted national financial conditions index | FRED | weekly | index | 2026-11-25 |
| raw/fred/BAA.csv | BAA | Moody's Seasoned Baa corporate bond yield | FRED | monthly | % | 2026-11-25 |
| raw/fred/BAA10Y.csv | BAA10Y | Moody's Baa yield minus 10y Treasury | FRED | daily | pp | 2026-11-25 |
| raw/fred/BAMLH0A0HYM2.csv | BAMLH0A0HYM2 | ICE BofA US High Yield OAS (FRED keeps ~3 years) | FRED/ICE | daily | pp | 2026-11-25 |
| raw/fred/BAMLH0A1HYBB.csv | BAMLH0A1HYBB | ICE BofA BB US High Yield OAS | FRED/ICE | daily | pp | 2026-11-25 |
| raw/fred/BAMLH0A3HYC.csv | BAMLH0A3HYC | ICE BofA CCC & Lower US High Yield OAS | FRED/ICE | daily | pp | 2026-11-25 |
| raw/fred/CPILFESL.csv | CPILFESL | CPI less food and energy, SA (Oct 2025 missing: shutdown) | FRED/BLS | monthly | index | 2026-11-25 |
| raw/fred/DFEDTAR.csv | DFEDTAR | Fed funds target (single), 1982-09 to 2008-12 | FRED | daily | % | 2026-11-25 |
| raw/fred/DFEDTARU.csv | DFEDTARU | Fed funds target range upper limit, 2008-12+ | FRED | daily | % | 2026-11-25 |
| raw/fred/DFF.csv | DFF | Effective federal funds rate | FRED/NY Fed | daily | % | 2026-11-25 |
| raw/fred/DFII10.csv | DFII10 | 10y TIPS real yield | FRED | daily | % | 2026-11-25 |
| raw/fred/DGS10.csv | DGS10 | 10y Treasury constant maturity | FRED | daily | % | 2026-11-25 |
| raw/fred/DGS2.csv | DGS2 | 2y Treasury constant maturity | FRED | daily | % | 2026-11-25 |
| raw/fred/DRTSCILM.csv | DRTSCILM | SLOOS net % of banks tightening C&I standards, large and middle-market firms | FRED/FRB | quarterly | % | 2026-11-25 |
| raw/fred/FEDFUNDS.csv | FEDFUNDS | Effective fed funds, monthly average (pre-1982 hike proxy) | FRED | monthly | % | 2026-11-25 |
| raw/fred/GDPC1.csv | GDPC1 | Real GDP | FRED/BEA | quarterly | bn chained 2017 $ | 2026-11-25 |
| raw/fred/GDPPOT.csv | GDPPOT | CBO real potential GDP | FRED/CBO | quarterly | bn chained 2017 $ | 2026-11-25 |
| raw/fred/GS10.csv | GS10 | 10y Treasury, monthly average | FRED | monthly | % | 2026-11-25 |
| raw/fred/ICSA.csv | ICSA | Initial jobless claims, SA | FRED/DOL | weekly | count | 2026-11-25 |
| raw/fred/MEDCPIM094SFRBCLE.csv | MEDCPIM094SFRBCLE | Cleveland Fed median CPI, index level (y/y computed) | FRED/Cleveland Fed | monthly | index | 2026-11-25 |
| raw/fred/MEDCPIM158SFRBCLE.csv | MEDCPIM158SFRBCLE | Cleveland Fed median CPI, monthly % change at annual rate (pulled in error; not used) | FRED/Cleveland Fed | monthly | % ann. | 2026-11-25 |
| raw/fred/NFCI.csv | NFCI | Chicago Fed national financial conditions index | FRED | weekly | index | 2026-11-25 |
| raw/fred/NROU.csv | NROU | CBO noncyclical rate of unemployment | FRED/CBO | quarterly | % | 2026-11-25 |
| raw/fred/PCEPILFE.csv | PCEPILFE | PCE price index less food and energy | FRED/BEA | monthly | index | 2026-11-25 |
| raw/fred/PCETRIM12M159SFRBDAL.csv | PCETRIM12M159SFRBDAL | Dallas Fed trimmed mean PCE, 12-month | FRED/Dallas Fed | monthly | % | 2026-11-25 |
| raw/fred/T10YIE.csv | T10YIE | 10y breakeven inflation | FRED | daily | % | 2026-11-25 |
| raw/fred/UNRATE.csv | UNRATE | Unemployment rate | FRED/BLS | monthly | % | 2026-11-25 |
| raw/fred/VIXCLS.csv | VIXCLS | CBOE VIX close | FRED/Cboe | daily | index | 2026-11-25 |
| raw/fred/VXVCLS.csv | VXVCLS | CBOE 3-month VIX (VIX3M) close | FRED/Cboe | daily | index | 2026-11-25 |
| processed/peakhawk_yahoo_daily.parquet | ^GSPC, SPY, RSP, QQQ, CRWV | Daily close and adjusted close (raw JSON in raw/yahoo/) | Yahoo Finance chart API | daily | price | 2026-11-25 |
| raw/futures/zq_snapshot_20261125.parquet | ZQ Nov26-Dec27 | CBOT 30-day fed funds futures snapshot (bid/ask/last, delayed) | Interactive Brokers MCP | snapshot | price | 2026-11-25 ~06:15 UTC |
| raw/fomc/*.txt | n/a | FOMC statements, minutes, SEP tables, speeches (HTML stripped to text) | federalreserve.gov | n/a | text | 2026-11-25 |
| processed/peakhawk_fed_priced_path.parquet | derived | Meeting-by-meeting implied path and hike odds (step A1) | derived from ZQ | per meeting | % | 2026-11-25 |
| processed/peakhawk_fedspeak_waller.parquet | derived | Waller rubric scores with verbatim evidence (A2) | derived | per speech | score | 2026-11-25 |
| processed/peakhawk_rule_band.parquet | derived | 96 Taylor-type rule variants (A3) | derived | snapshot | % | 2026-11-25 |
| processed/peakhawk_kalman_tvp_rule.parquet | derived | Kalman-filtered TVP rule coefficients (A3) | derived | quarterly | coef | 2026-11-25 |
| processed/peakhawk_dec_scenarios.parquet | derived | December scenario table (A4) | derived | snapshot | bp | 2026-11-25 |
| processed/peakhawk_minutes_redline.parquet | derived | Oct vs Sep 2026 minutes redline scores (B) | derived | n/a | score | 2026-11-25 |
| processed/peakhawk_h3_events.parquet | derived | H3 events with outcomes O1-O3 (C) | derived | per event | mixed | 2026-11-25 |
| processed/peakhawk_h3_cards.parquet | derived | H3 beta-binomial cards (C) | derived | n/a | prob | 2026-11-25 |
| processed/peakhawk_h4_panel.parquet | derived | H4 symptom panel readings (D) | derived | snapshot | mixed | 2026-11-25 |
| raw/fred/DTB3.csv | DTB3 | 3-month Treasury bill, secondary market | FRED | daily | % | 2026-12-01 |
| raw/futures/zq_snapshot_20261201.json | ZQ Dec26-Dec27 | CBOT 30-day fed funds futures snapshot (bid/ask, delayed), 07:20 UTC | Interactive Brokers MCP | snapshot | price | 2026-12-01 |
| raw/fomc_calendar/fomc_meetings_1994_2026.csv | FOMC meetings | Decision dates 1994-2026 with scheduled flag (conference calls, unscheduled, 2003-09-15 special session flagged) | federalreserve.gov fomchistorical/fomccalendars pages | per meeting | date | 2026-12-01 |
| raw/factset_consensus_ice_crwv/ (gitignored) | FactSet Earnings Insight weekly; Investing.com consensus vs actual; ICE BofA OAS 1996+; BAA10Y 1986+; CRWV press points | User data pack built 1 Dec 2026; see its README (caveats binding) | FactSet, Investing.com, ICE BofA via FRED/Wayback, press | weekly / per release / daily | mixed | 2026-12-01 |
| processed/hikeeq_fomc_event_panel.parquet | derived | Scheduled FOMC decision days 1994-2026: S&P log return, d2y, d10y, dDFII10, dT10YIE (bp), hike/cut flags | derived (FRED, Yahoo, Fed calendar) | per meeting | %, bp | 2026-12-01 |
| processed/hikeeq_data_surprise_map.parquet | derived | 2y response per 1-sigma surprise by release, current vs prior 36 months | derived (pack consensus, FRED DGS2) | per release | bp | 2026-12-01 |
| processed/hikeeq_factset_fwd_eps_rebuilt.parquet | derived | FactSet forward 12m EPS rebuilt as previous-session S&P close / parsed forward P/E, with the pack value alongside | derived (pack, Yahoo) | weekly | index pts | 2026-12-01 |
| raw/fred/CE16OV.csv | CE16OV | Household-survey employment level, SA (thousands) | FRED (BLS CPS) | monthly | thousands | 2026-12-06 |
| raw/fred/CLF16OV.csv | CLF16OV | Civilian labour force level, SA (thousands) | FRED (BLS CPS) | monthly | thousands | 2026-12-06 |
| raw/fred/CIVPART.csv | CIVPART | Labour force participation rate, SA | FRED (BLS CPS) | monthly | % | 2026-12-06 |
| raw/fred/UNEMPLOY.csv | UNEMPLOY | Unemployment level, SA (thousands) | FRED (BLS CPS) | monthly | thousands | 2026-12-06 |
| raw/fred/CES0500000003.csv | CES0500000003 | Average hourly earnings, total private, SA (2006+) | FRED (BLS CES) | monthly | $/hour | 2026-12-06 |
| raw/fred/PAYEMS.csv | PAYEMS | Total nonfarm payrolls, SA, latest vintage (not first or 3rd estimate) | FRED (BLS CES) | monthly | thousands | 2026-12-06 |
| raw/fred/USREC.csv | USREC | NBER recession indicator (1 = recession month) | FRED (NBER) | monthly | 0/1 | 2026-12-06 |
| raw/fred/LNS17900000.csv | LNS17900000 | Labour force flows: unemployed to not in labour force, SA (1990+) | FRED (BLS CPS) | monthly | thousands | 2026-12-06 |
| raw/fred/LNS17100000.csv | LNS17100000 | Labour force flows: unemployed to employed, SA (1990+) | FRED (BLS CPS) | monthly | thousands | 2026-12-06 |
| raw/fred/LNS17400000.csv | LNS17400000 | Labour force flows: employed to unemployed, SA (1990+) | FRED (BLS CPS) | monthly | thousands | 2026-12-06 |
| raw/payroll_revisions_q5/ (gitignored) | CES revisions, birth-death, collection rates, Philly RTDSM vintages, Dallas Fed breakeven, benchmark article | User data pack for the first-print payrolls study; see its README (caveats binding). Not yet received as of 2026-12-06 | BLS, Philadelphia Fed, Dallas Fed | monthly / per vintage | mixed | pending |
| processed/fpp_fred_monthly.parquet | derived | Monthly FRED labour panel for the first-print payrolls study (P5-P7) | derived (FRED) | monthly | mixed | 2026-12-06 |
| raw/fomc_statements/statement_20261209.txt, statement_20261028.txt, implementation_note_20261209.txt | FOMC statements | Text extracts of the 9 Dec and 28 Oct 2026 statements and the 9 Dec implementation note | federalreserve.gov press releases | per meeting | text | 2026-12-09 |
| raw/fomc_statements/sep_table1_20261209.txt, sep_table1_20260916.txt | SEP Table 1 | Text extracts of the December and September 2026 Summary of Economic Projections, Table 1 (medians, central tendency, range) | federalreserve.gov fomcprojtabl pages | quarterly | % | 2026-12-09 |
| raw/yahoo_dec9/*.json | ^GSPC, RSP, 20 AI-chain names | Short (Oct 2026+) daily closes for the 9 Dec scoring, kept apart from the long shared caches in raw/yahoo | Yahoo Finance chart API | daily | price | 2026-12-09 |
| domestic/quantitative/2026-12-hike-and-equities/outputs/dec9_cross_section.csv | derived | 9 Dec vs 8 Dec returns for the AI cohort, S&P 500 and RSP | derived (Yahoo) | snapshot | % | 2026-12-09 |
| domestic/quantitative/2026-12-hike-and-equities/outputs/posthoc_tfit_fixed.csv | derived | All 34 slopes tested with the fat-tail fit across four studies: OLS p, published t-fit p, factor put back, random-sign p and 90% range | derived (committed study panels) | one row per slope | mixed | 2026-12-25 |
| catch/releases.parquet | release series | Release dates (ALFRED vintage dates, FRED calendar, ISM page/rule) with ET time and reference period; append-only | FRED/ALFRED, ISM | per release | date | weekly |
| catch/observations.parquet | release series + DGS2, DGS10, DFII10, T10YIE, SP500 | Current-vintage values; a new row whenever a value changes (latest row per series/period = current) | FRED fredgraph.csv | mixed | native | weekly |
| catch/first_prints.parquet | release series | First published value per period, with prior and 12-back values from the same vintage | ALFRED, ISM page, manual | per release | native | weekly |
| catch/revisions.parquet | release series | Value changes detected between weekly runs | FRED | per run | native | weekly |
| catch/reactions.parquet | release series | Close-to-close 2y, 10y, real 10y, breakeven 10y (bp) and S&P 500 (%) on release days | FRED | per release | bp / % | weekly |
| catch/surprises.parquet | release series | Actual (first print, registry transform) minus manual consensus, with z from derived sd | catch/consensus/consensus.csv | per release | surprise unit | weekly |
| catch/run_log.parquet | n/a | One row per collector run: counts, failures, notes | collector | per run | n/a | weekly |
| raw/pce_supply_demand_wages/1_sf_fed_supply_demand_pce/sf_fed_supply_demand_pce_tidy_1969_present.csv | demand, supply, ambiguous, total contributions | SF Fed supply- and demand-driven PCE (Shapiro method), core and headline, y/y, m/m and 3m avg of annualised m/m; date strings may carry a leading space | SF Fed (user pack, pulled 12 Dec 2026) | monthly, 1969-01 to 2026-10 | pp | 2026-12-12 |
| raw/pce_supply_demand_wages/1_sf_fed_supply_demand_pce/supply-demand-pce-inflation.xlsx and chart CSVs | same | Original SF Fed workbook and four chart CSVs; match the tidy file to 0.00 | SF Fed (user pack) | monthly | pp | 2026-12-12 |
| raw/pce_supply_demand_wages/2_atlanta_fed_wage_growth_tracker/atlanta_fed_wage_growth_tracker_overall_and_subgroups.csv | overall, job stayer/switcher and subgroups | Atlanta Fed Wage Growth Tracker, 3ma, 12ma and non-smoothed; Oct 2026 blank (Oct 2025 CPS not collected) | Atlanta Fed (user pack) | monthly, 1997 to 2026-11 | % | 2026-12-12 |
| raw/pce_supply_demand_wages/2_atlanta_fed_wage_growth_tracker/wage-growth-data.xlsx | same | Original Atlanta Fed workbook | Atlanta Fed (user pack) | monthly | % | 2026-12-12 |
| raw/fred/PCEPI.csv | PCEPI | PCE price index (headline) | FRED/BEA | monthly | index | 2026-12-12 |
| raw/fred/PCETRIM1M158SFRBDAL.csv | PCETRIM1M158SFRBDAL | Dallas Fed trimmed mean PCE, 1-month annualised | FRED/Dallas Fed | monthly | % ann. | 2026-12-12 |
| raw/fred/MICH.csv | MICH | University of Michigan 1-year inflation expectations | FRED/UMich | monthly | % | 2026-12-12 |
| raw/fred/T5YIFR.csv | T5YIFR | 5-year, 5-year forward inflation expectation rate | FRED | daily | % | 2026-12-12 |
| domestic/quantitative/2026-12-hiking-into-supply/outputs/*.csv, results.json | derived | Hiking-into-supply study outputs: monthly SF Fed table with supply share, H4 per-event stress changes (HY OAS changes derived from the licensed ICE file), NFCI paths, wages vs demand, ledger | derived | mixed | mixed | 2026-12-12 |
| raw/fed_speeches/ne-speeches.json, ne-testimony.json | Board speeches and testimony | federalreserve.gov JSON feeds: date/time, title, speaker, location, link (2006-2026) | federalreserve.gov | per event | n/a | 2026-12-14 |
| raw/factset_consensus_ice_crwv/2_consensus_vs_actual/ (gitignored) | 17 Investing.com release series incl. PPI, retail sales, core PCE | Consensus pack rebuilt 14 Dec 2026 (drop-in replacement; 1 Dec files kept in a local backup folder); see its README_2026-12-14.md | Investing.com | per release | native | 2026-12-14 |
| domestic/quantitative/2026-12-data-lost-its-grip/data/daily_panel.csv | derived | Business days 2008-2026: d2y, d10y (bp), vol-scaled d2y, trailing-36 z per indicator (0 if no release), ZLB flag, POST 21/42/63 flags and cycle labels, Board speech flag | derived (pack z, FRED, federalreserve.gov) | daily | bp, z | 2026-12-14 |
| domestic/quantitative/2026-12-data-lost-its-grip/data/release_z.csv, commitment_events.csv, live_test_sd.csv | derived | Per-release trailing-36 z (hawkish-signed), hikes and hawkish FOMC days with cycle labels, trailing sd for the live-test series | derived | per release / per event | z, native | 2026-12-14 |
| domestic/quantitative/2026-12-dot-herding/data/sep_individual.csv | individual SEP projections | Every participant's projections (GDP, unemployment, PCE, core PCE, fed funds) by year and longer run, parsed from the 36 released SEP compilations Jan 2012 to Dec 2020 | federalreserve.gov FOMC<date>SEPcompilation.pdf (5-year lag) | per SEP | %, fed funds midpoints | 2026-12-21 |
| domestic/quantitative/2026-12-dot-herding/data/sep_keys.csv | participant keys | Participant number to name and affiliation for each released compilation, plus a normalised person id | federalreserve.gov FOMC<date>SEPkey.pdf | per SEP | n/a | 2026-12-21 |
| domestic/quantitative/2026-12-dot-herding/data/agg_dots.csv, agg_hist.csv | SEP dot plot and histograms | Participants per fed funds midpoint (Figure 2) and per 0.2-point unemployment and core PCE bucket (Figures 3.B, 3.D), all SEPs 2021-2026 plus Dec 2012 rebuilt | federalreserve.gov fomcprojtabl<date>.htm | per SEP | count | 2026-12-21 |
| domestic/quantitative/2026-12-dot-herding/data/raw/spf/Individual_TBILL.xlsx, Individual_COREPCE.xlsx | SPF individual responses | Philadelphia Fed SPF individual forecasts of the 3-month T-bill and core PCE inflation (public) | philadelphiafed.org (via Firecrawl) | quarterly survey | % | 2026-12-21 |
