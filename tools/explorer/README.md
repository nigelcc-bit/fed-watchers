# Data explorer (local, read-only)

This is a Streamlit and Plotly app for browsing the repo's own data. It shows interactive line charts, a table of exactly what is plotted, and a CSV download.

```bash
pip install -r tools/explorer/requirements.txt && streamlit run tools/explorer/app.py
```

Run it from the repo root. It opens at http://localhost:8501.

## What it loads

All the data goes into one long table with the columns `series_id, date, value, source, frequency, units`. It also carries `name`, and `prior_value` and `prior12_value` for first prints. The table is built from three places:

| Source tag | Files | Notes |
|---|---|---|
| `raw/fred` | `data/raw/fred/*.csv` | Only files listed in `data/DATA_DICTIONARY.md`. Units, frequency and name come from the dictionary row |
| `catch/observations` | `data/catch/observations.parquet` | The latest row per series and period, which is the current vintage. Units, frequency and name come from `catch/registry/*.yaml`, and the market series (DGS2, DGS10, DFII10, T10YIE, SP500) are labelled in `loader.py` |
| `catch/first_prints` | `data/catch/first_prints.parquet` | The first published value per period |

**Licensed data is never shown.** Any file that git ignores is skipped, so the licensed packs under `data/raw/` never appear. The app lists any skipped file at the top of the page.

**The app is read-only.** It never writes to `data/`, and a test checks this. Caching is in memory only.

## Controls

**Series:** pick one or more series. Each is labelled with its name, source and units.

**Per series:**
- **Transform:**
  - level;
  - m/m change;
  - m/m %;
  - y/y %;
  - z-score over the trailing 10 years;
  - rebase to 100 at the first plotted date.
- **First print vs current:** available for catch series. It adds the first-print line next to the current one.
- **Axis:** left or right.

**Date range and alignment:**
- **Date range:** a monthly slider.
- **Frequency alignment:** none, month-end or week-end (weeks ending Friday). Alignment takes the last value in each period.

### How the transforms are computed

- **Order of steps.** Transforms run at each series' native frequency first. The result is then aligned, then cut to the date range. Rebasing happens last.
- **Daily and weekly series.** A month-ago or year-ago value is the last observation on or before that date, within a few days.
- **Monthly series.** The month-ago or year-ago value must match the date exactly. A missing month gives no value, never a wrong one; for example, there is no core CPI y/y for Oct 2026 because FRED has no Oct 2025 CPI.
- **First prints.** m/m and y/y use the previous and 12-back values from the same vintage. Payrolls first-print m/m is therefore the change as first reported.

## Tests

```bash
python -m pytest -q tools/explorer/tests/
```

The tests check that:
- every FRED CSV and every catch Parquet file is read without error;
- every dictionary-listed FRED file is loaded;
- git-ignored files are skipped;
- loading and plotting leave `data/` unchanged;
- the transforms give the expected values;
- the app runs headless.
