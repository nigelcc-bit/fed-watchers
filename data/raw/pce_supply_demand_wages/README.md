# Supply/demand PCE + wage pressure pack (pulled 12 Dec 2026)

| # | Item | Status | Coverage |
|---|------|--------|----------|
| 1 | SF Fed `supply-demand-pce-inflation.xlsx` | **Got it.** This is the original file | Jan 1969 to Oct 2026 |
| 2 | The 4 chart CSVs | **Got them.** They match the Excel exactly | Oct 2021 to Oct 2026 |
| 3 | Atlanta Fed Wage Growth Tracker (Excel) | **Got it.** This is the original file | Jan 1997 to Nov 2026 (the 1983 version is also in the workbook) |

## 1–2. SF Fed Supply- and Demand-Driven PCE Inflation (`1_sf_fed_supply_demand_pce/`)
- **Source page:** https://www.frbsf.org/research-and-insights/data-and-indicators/supply-and-demand-driven-pce-inflation/ (page says "Updated 12/1/2026").
- **Original files:**
  - `supply-demand-pce-inflation.xlsx`
  - `supply-demand-pce-{headline,core}-{monthly,yoy}-chart-{1..4}.csv`
- **The Excel's sheet `Data` has 12 columns:** demand-driven, ambiguous and supply-driven contributions, for core and headline, each as y/y and as annualized m/m.
  - The m/m series start in Jan 1969.
  - The y/y series start in Dec 1969.
- **Cross-check:** for every overlapping month of all 4 chart CSVs and all 3 components, the maximum absolute difference against the Excel is **0.00**.
- **`sf_fed_supply_demand_pce_tidy_1969_present.csv`** is my derived file. It adds:
  - ISO dates
  - totals, where demand + supply + ambiguous = PCE inflation
  - a **3-month average of the annualized m/m core contributions** as a quick proxy for 3-month annualized core PCE. This is an approximation: an average of annualized monthly rates, not compounded.
- **Latest month, Oct 2026 core:**
  - y/y **3.26%**: demand **1.27**, supply **1.08**, ambiguous **0.91**.
  - 3-month proxy **3.61%**, already above y/y going into the 23 Dec print.
- **Gap for test (e):** the Excel has **no category-level detail**, only the three aggregate groups. Category-level testing would need to rebuild Shapiro's method from BEA's PCE category price and quantity tables (NIPA 2.4.4U and 2.4.3U). That is not on the SF Fed page.

## 3. Atlanta Fed Wage Growth Tracker (`2_atlanta_fed_wage_growth_tracker/`)
- **Source:** https://www.atlantafed.org/-/media/Project/Atlanta/FRBA/Documents/research-and-data/data/wage-growth-tracker/wage-growth-data.xlsx
- **`wage-growth-data.xlsx`** is the original. It has 20 sheets: overall, the chart data, the version from 1983, and breakdowns by job switcher/stayer, industry, occupation, wage quartile, age, sex, and more.
- **`atlanta_fed_wage_growth_tracker_overall_and_subgroups.csv`** is my derived file. It covers:
  - overall: 3-month MA, non-smoothed, and 12-month MA
  - job stayer and job switcher (12-month MA)
  - the 3-month MA subgroups from `data_overall`
- **Latest, Nov 2026:** overall **3.9%** (3-month MA), job switchers **4.4%** and job stayers **3.5%** (12-month MA).
- **Oct 2026 is blank in the source file.** The tracker compares wages 12 months apart, and October 2025 CPS data were not collected during the shutdown.
