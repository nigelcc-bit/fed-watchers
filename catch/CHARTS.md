# Data catch charts

As of 2026-12-11.

> **Data integrity:** All values come from the stored catch tables (FRED/ALFRED current and first vintages). Consensus is manual only; licensed pack consensus is never charted here.

| # | Finding | Method |
|---|---|---|
| 1 | [Surprise vs consensus, last 12 releases per series](#exhibit-1) | first print minus manual consensus |
| 2 | [Payrolls: first print vs current value](#exhibit-2) | first print vs latest vintage |
| 3 | [Payrolls m/m change vs core CPI y/y](#exhibit-3) | dual-axis time series (left: payrolls m/m change, thousands; right: core CPI y/y %) |

## Exhibit 1

**Surprise vs consensus, last 12 releases per series**

![Exhibit 1: Surprise vs consensus, last 12 releases per series](charts/ex1_surprises.svg)

- **Takeaway:** 0 of 98 recent releases have a consensus entry; bars fill in as consensus.csv is kept up.
- **Method:** first print minus manual consensus
- **Sources:** FRED/ALFRED, ISM page, catch/consensus/consensus.csv
- **Data:** [ex1_surprises.csv](charts/ex1_surprises.csv)

## Exhibit 2

**Payrolls: first print vs current value**

![Exhibit 2: Payrolls: first print vs current value](charts/ex2_payrolls_first_vs_current.svg)

- **Takeaway:** Over the last 36 months the current m/m change differs from the first print by -66k on average (mean absolute 75k).
- **Method:** first print vs latest vintage
- **Sources:** FRED PAYEMS, ALFRED PAYEMS
- **Data:** [ex2_payrolls_first_vs_current.csv](charts/ex2_payrolls_first_vs_current.csv)

## Exhibit 3

**Payrolls m/m change vs core CPI y/y**

![Exhibit 3: Payrolls m/m change vs core CPI y/y](charts/ex3_payrolls_vs_core_cpi.svg)

- **Takeaway:** Transforms are labelled on each axis: payrolls are a monthly change in thousands, core CPI a 12-month % change computed from the index.
- **Method:** dual-axis time series (left: payrolls m/m change, thousands; right: core CPI y/y %)
- **Sources:** FRED PAYEMS, CPILFESL
- **Data:** [ex3_payrolls_vs_core_cpi.csv](charts/ex3_payrolls_vs_core_cpi.csv)
