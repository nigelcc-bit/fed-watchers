# catch/ : the fedwatcher data catch

This folder builds the repo's own record of US macro releases. It holds four things:

- the first print of each release, as it was published;
- every later revision;
- the consensus before the release, entered by hand;
- how markets moved on the day (2y, 10y, 10y real and 10y breakeven yields, the S&P 500).

The backfill reaches as far back as free sources allow. A weekly run then keeps the record current.

Data lives in `data/catch/` as tidy Parquet. Every table is **append-only**: nothing stored is ever overwritten, and a correction is a new row. Readers take the latest row per key.

## Weekly run: the Action collects, Claude reviews

**1. The GitHub Action collects (Saturdays 01:10 UTC).** `.github/workflows/data-catch.yml` runs on a schedule and can also be started by hand (Actions, data-catch, Run workflow). It:
- installs `catch/requirements.txt` on Python 3.12;
- runs the weekly command below;
- runs `scripts/check_findings.py` and `pytest tests/ catch/tests/`;
- if any data table changed, commits to a branch `data-catch/<date>` and opens a PR against `main`.

The new `run_log` row alone does not count as a change. On a week with no new data, no PR is opened and that run's log stays in the Actions run page. The Action never merges.

**2. The Saturday Claude task reviews (01:40 UTC).** The scheduled task "fedwatcher data catch" no longer collects. It reviews the Action's `data-catch/<date>` PR:
- reads `WEEKLY.md`: new prints, revisions, reactions and failures;
- checks that no stored row changed;
- flags the releases still missing consensus;
- comments on the PR.

If the Action did not run or failed, the task can run the command itself as a fallback.

**FRED_API_KEY.** The Action reads it from the repository secret `FRED_API_KEY`. If the secret is not set, the key is empty and the collector uses its keyless routes.

The weekly command, run from the repo root:

```bash
python catch/collect.py --week
```

To install the dependencies in a fresh environment:

```bash
pip install -r catch/requirements.txt
```

The collector needs Python 3.11 or later. It is idempotent: a repeat run on the same day adds only a `run_log` row.

Each run does the following:
- reads the release calendar;
- pulls new observations and records revisions;
- snapshots first prints, both new ALFRED vintages and the ISM public page;
- fills pending market reactions;
- scores surprises where a consensus row exists;
- appends to `run_log`;
- rewrites `WEEKLY.md`, `CHARTS.md`, `charts/`, `DEPTH.md` and `exports/`.

A blocked source does not stop the run: the failure is logged and the last good data is kept.

**Read `WEEKLY.md` first.** Its "Missing consensus" section lists the upcoming releases in the next 14 days that have no consensus row.

Other commands:

```bash
python catch/collect.py --backfill
```

```bash
python catch/collect.py --verify
```

```bash
python catch/collect.py --depth
```

```bash
python -m pytest -q catch/tests/
```

- `--backfill` is the one-off full history. It is already done; rerunning it only adds what is missing.
- `--verify` checks each registry series ID and release ID against FRED.
- `--depth` rewrites `DEPTH.md` from the stored tables.
- The pytest command runs the offline tests, which use no network.

### FRED API key (optional)

If `FRED_API_KEY` is set in the environment, the collector uses the FRED API. That adds future release dates beyond what the FRED calendar page lists, and API-based ID checks. The key is never printed, because URLs and errors are redacted.

Without a key, the collector uses keyless routes:
- `fredgraph.csv` for current vintages;
- the ALFRED graph CSV for first prints;
- the FRED calendar HTML for release dates.

Keyless runs are noted in `run_log`. Do not commit a key. In the cloud environment, store it as an environment secret, not in a file.

## How to add a release

1. Add `catch/registry/<ID>.yaml` with the same fields as the others:
   - `id`, `name`, `agency`, `fred_series` and `fred_release_id` (both null for non-FRED sources, which then need a `schedule_rule`);
   - `frequency` (monthly or weekly) and `units`;
   - `default_transform` (level, mom_change, mom_pct or yoy_pct) and `surprise_unit`;
   - `tier: 1` and `visibility: public`;
   - `actual_scale`, `actual_round`, `typical_time_et` (quoted, e.g. `'08:30'`), `pack_indicator` and `pack_scale`.
2. Check the IDs with `python catch/collect.py --verify`, and record what you checked under `verified:`.
3. Run `python catch/collect.py --backfill` to load its history, then `python -m pytest -q catch/tests/`.

## How to enter consensus

Consensus is entered by hand and never auto-filled. Existing rows are never edited. Append a row with:

```bash
python catch/add_consensus.py --series PAYEMS --date 2027-01-08 --value 50 --source "Reuters poll"
```

- `--date` is the release date. `--value` is in the registry's `surprise_unit`:
  - payrolls: m/m change in thousands (`50`, not `50000`);
  - CPI, core CPI, core PCE and retail sales: m/m %;
  - unemployment: %;
  - JOLTS: thousands of openings;
  - claims: thousands;
  - ISM: index points.
- To change a number, add `--correction`. A new row is appended and the latest row wins; the old row stays.
- **ISM.** ISM is not on FRED. Its headline PMI is read from ISM's public report page each week. If that page is unreachable, enter the actual by hand with `--actual 55.4` on the ISM row.

The file is `catch/consensus/consensus.csv`. Its columns are release_date, series_id, consensus, unit, source_note, entered_by, entered_at and actual. `actual` is used only for ISM.

## Visibility rule

The repo is public.

**May be committed:**
- FRED, ALFRED, BLS and BEA data;
- the hand-entered `consensus.csv`;
- ISM headline values taken from ISM's public page, going forward;
- the code.

**Never committed:**
- **Licensed data.** Pack-derived consensus history (Investing.com, 2008+) and ISM history are licensed and are never committed. They are read at runtime from `data/raw/`, which is gitignored.
- **What may be derived from them.** Only derived statistics are committed: `catch/derived/surprise_sd.csv`, the rolling sd of past surprises per series, which is used for `surprise_z`.
- **Charts.** These use manual consensus only.

## Files

| Path | What |
|---|---|
| `collect.py` | Entry point (`--week`, `--backfill`, `--verify`, `--depth`) |
| `add_consensus.py` | Appends a validated consensus row |
| `registry/` | One YAML per release (10 in v1) |
| `catchlib/` | Fetchers (`sources.py`), append-only store (`store.py`), steps (`compute.py`), reports, charts. `house_charts.py` is a vendored copy of the chart-pack house style |
| `consensus/consensus.csv` | Manual consensus |
| `derived/surprise_sd.csv` | Rolling surprise sd (derived; see visibility rule) |
| `WEEKLY.md` | This week's catch and the releases missing consensus |
| `DEPTH.md` | Verified start date of each history |
| `CHARTS.md`, `charts/` | Weekly chart pack |
| `SOURCES.md` | Endpoints and documentation links |
| `../data/catch/*.parquet` | releases, observations, first_prints, revisions, reactions, surprises, run_log |
| `../exports/` | `indicators/<id>.yaml` and `catch_manifest.json`, for downstream readers. The collector never writes outside this repo |

### Table notes

- **observations** holds the current vintage plus every change since the backfill: a new row is added whenever a value changes. The latest row per (series_id, period) is the current value. It also holds the market series used for reactions (DGS2, DGS10, DFII10, T10YIE, SP500).
- **first_prints** has one row per (series_id, period) and is never replaced. `prior_value` and `prior12_value` come from the same vintage, so m/m and y/y first prints can be computed. `source` is one of:
  - `alfred`: the first ALFRED vintage;
  - `live`: ALFRED was unreachable, so the value was taken from the current vintage at the first weekly run after release;
  - `ism_web`;
  - `manual`.
- **reactions** are close-to-close changes on the release day versus the previous trading day. Yields are in bp; `spx_pct` is in %. `status` is `pending` until FRED has the day's close.
