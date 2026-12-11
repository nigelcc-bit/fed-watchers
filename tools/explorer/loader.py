"""Read-only loader and transforms for the data explorer.

Builds one long table (series_id, date, value, source, frequency, units, name, plus
prior_value / prior12_value for first prints) from:
  - data/raw/fred/*.csv listed in data/DATA_DICTIONARY.md
  - data/catch/observations.parquet (latest row per series and period = current vintage)
  - data/catch/first_prints.parquet
Files that git ignores (licensed packs) are skipped. Nothing here writes to disk.
"""
import os
import re
import subprocess

import numpy as np
import pandas as pd
import yaml

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(REPO, "data")
DICTIONARY = os.path.join(DATA, "DATA_DICTIONARY.md")
CATCH_REGISTRY = os.path.join(REPO, "catch", "registry")

# market series held in the catch that have no raw/fred dictionary row of their own
CATCH_MARKET = {"DGS2": ("2y Treasury constant maturity", "%"), "DGS10": ("10y Treasury constant maturity", "%"),
                "DFII10": ("10y TIPS real yield", "%"), "T10YIE": ("10y breakeven inflation", "%"),
                "SP500": ("S&P 500 index (FRED keeps about 10 years)", "index")}

COLUMNS = ["series_id", "date", "value", "source", "frequency", "units", "name", "prior_value", "prior12_value"]

SRC_FRED = "raw/fred"
SRC_CURRENT = "catch/observations"
SRC_FIRST = "catch/first_prints"


def read_dictionary(path=DICTIONARY):
    """Rows of the data dictionary table: file, series, description, source, frequency, units, vintage."""
    rows = []
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            if not line.startswith("|") or line.startswith("|---") or line.startswith("| file"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 7:
                rows.append(dict(zip(["file", "series", "description", "source", "frequency", "units", "vintage"],
                                     cells[:7])))
    return pd.DataFrame(rows)


def git_ignored(paths):
    """Subset of paths that git ignores. If git is unavailable, nothing is treated as ignored
    except the known licensed pack folders."""
    if not paths:
        return set()
    try:
        out = subprocess.run(["git", "-C", REPO, "check-ignore", "--stdin"], input="\n".join(paths),
                             capture_output=True, text=True, timeout=30)
        return {p.strip() for p in out.stdout.splitlines() if p.strip()}
    except (OSError, subprocess.SubprocessError):
        return {p for p in paths if re.search(r"factset_consensus|payroll_revisions", p)}


def read_fred_csv(path):
    """A fredgraph.csv download: observation_date (or DATE), SID; '.' or blank = missing."""
    df = pd.read_csv(path, na_values=["."])
    if df.shape[1] != 2:
        raise ValueError(f"{path}: expected 2 columns, got {list(df.columns)}")
    out = pd.DataFrame({"date": pd.to_datetime(df.iloc[:, 0]), "value": pd.to_numeric(df.iloc[:, 1], errors="coerce")})
    return out.dropna().reset_index(drop=True), str(df.columns[1])


def catch_registry(path=CATCH_REGISTRY):
    out = {}
    if os.path.isdir(path):
        for f in sorted(os.listdir(path)):
            if f.endswith(".yaml"):
                with open(os.path.join(path, f), encoding="utf-8") as fh:
                    e = yaml.safe_load(fh)
                out[e["fred_series"] or e["id"]] = e
                out[e["id"]] = e
    return out


def load_fred(dictionary=None):
    d = read_dictionary() if dictionary is None else dictionary
    d = d[d.file.str.match(r"^raw/fred/[^/]+\.csv$")]
    rel = [os.path.join("data", f) for f in d.file]
    ignored = git_ignored(rel)
    frames, skipped = [], []
    for r, p in zip(d.itertuples(), rel):
        full = os.path.join(REPO, p)
        if p in ignored or not os.path.exists(full):
            skipped.append(p)
            continue
        df, sid = read_fred_csv(full)
        df["series_id"] = r.series if r.series and r.series != "n/a" else sid
        df["source"], df["frequency"], df["units"], df["name"] = SRC_FRED, r.frequency, r.units, r.description
        frames.append(df)
    return frames, skipped


def load_catch():
    frames, skipped = [], []
    reg = catch_registry()
    for table, src in (("observations", SRC_CURRENT), ("first_prints", SRC_FIRST)):
        p = os.path.join("data", "catch", f"{table}.parquet")
        full = os.path.join(REPO, p)
        if p in git_ignored([p]) or not os.path.exists(full):
            skipped.append(p)
            continue
        t = pd.read_parquet(full)
        if table == "observations":
            t = t.drop_duplicates(["series_id", "period"], keep="last")  # latest row = current vintage
        for sid, g in t.groupby("series_id", sort=True):
            e = reg.get(sid)
            if e:
                freq, units, name = e["frequency"], e["units"], e["name"]
            elif sid in CATCH_MARKET:
                freq, (name, units) = "daily", CATCH_MARKET[sid]
            else:
                freq, units, name = "unknown", "unknown", sid
            df = pd.DataFrame({"date": pd.to_datetime(g.period.astype(str)), "value": g.value.astype(float).values,
                               "series_id": e["id"] if e else sid, "source": src, "frequency": freq, "units": units,
                               "name": name})
            if table == "first_prints":
                df["prior_value"] = g.prior_value.astype(float).values
                df["prior12_value"] = g.prior12_value.astype(float).values
            frames.append(df)
    return frames, skipped


def load_all():
    """Returns (long table, list of skipped files)."""
    f1, s1 = load_fred()
    f2, s2 = load_catch()
    frames = [f.reindex(columns=COLUMNS) for f in f1 + f2]
    long = pd.concat(frames, ignore_index=True)
    long["value"] = long["value"].astype(float)
    long = long.dropna(subset=["value"]).sort_values(["source", "series_id", "date"]).reset_index(drop=True)
    return long, s1 + s2


def catalogue(long):
    """One row per (series_id, source) for the sidebar."""
    c = (long.groupby(["series_id", "source"], sort=True)
         .agg(name=("name", "first"), units=("units", "first"), frequency=("frequency", "first"),
              start=("date", "min"), end=("date", "max"), n=("value", "size")).reset_index())
    c["key"] = c.series_id + " | " + c.source
    c["label"] = c.series_id + " (" + c.source + "): " + c.name + " [" + c.units + "]"
    return c


# ---- transforms ---------------------------------------------------------------
TRANSFORMS = ["level", "m/m change", "m/m %", "y/y %", "z-score 10y", "rebase 100 at start"]
ALIGN = {"none": None, "month-end": "ME", "week-end": "W-FRI"}


def align(s, how):
    rule = ALIGN[how]
    if rule is None:
        return s
    return s.resample(rule).last().dropna()


def _lag(s, months, tol_days):
    """Value at (date - months): the last observation on or before that date, at most tol_days earlier."""
    left = pd.DataFrame({"t": s.index - pd.DateOffset(months=months)}).reset_index()
    right = pd.DataFrame({"t": s.index, "v": s.values})
    m = pd.merge_asof(left.sort_values("t"), right, on="t", direction="backward",
                      tolerance=pd.Timedelta(days=tol_days)).sort_values("index")
    return pd.Series(m["v"].values, index=s.index)


def tolerance(s):
    """Lookup tolerance in days from the median spacing (exact for monthly data)."""
    if len(s) < 3:
        return 0
    step = pd.Series(s.index).diff().median().days
    return 0 if step >= 27 else max(3, int(step) + 3)


def transform(s, how, prior=None, prior12=None):
    """s: Series indexed by date. prior/prior12: same-vintage previous and 12-back values (first prints)."""
    s = s.sort_index().astype(float)
    if how == "level" or how == "rebase 100 at start":
        return s  # rebasing is applied after the date filter
    tol = tolerance(s)
    if how in ("m/m change", "m/m %"):
        p = prior.reindex(s.index) if prior is not None else _lag(s, 1, tol)
        return s - p if how == "m/m change" else 100 * (s / p - 1)
    if how == "y/y %":
        p = prior12.reindex(s.index) if prior12 is not None else _lag(s, 12, tol)
        return 100 * (s / p - 1)
    if how == "z-score 10y":
        r = s.rolling("3652D", min_periods=max(10, len(s) // 50 if len(s) < 500 else 120))
        return (s - r.mean()) / r.std()
    raise ValueError(how)


def rebase(s):
    s = s.dropna()
    if s.empty or s.iloc[0] == 0:
        return s * np.nan
    return 100 * s / s.iloc[0]


def series_for(long, series_id, source):
    g = long[(long.series_id == series_id) & (long.source == source)]
    return g.set_index("date").sort_index()


def build(long, picks, start, end, how_align):
    """picks: list of dicts(series_id, source, transform, first_vs_current, axis).
    Returns a long frame of plotted lines: label, axis, date, value."""
    out = []
    for p in picks:
        variants = [(p["source"], "")]
        if p.get("first_vs_current") and p["source"] == SRC_CURRENT:
            variants.append((SRC_FIRST, " first print"))
        for src, tag in variants:
            g = series_for(long, p["series_id"], src)
            if g.empty:
                continue
            prior = prior12 = None
            if src == SRC_FIRST:  # first prints: changes use the previous value from the same vintage
                prior, prior12 = g["prior_value"], g["prior12_value"]
            # transform at native frequency, then align, so same-vintage changes survive alignment
            y = align(transform(g["value"], p["transform"], prior, prior12).dropna(), how_align)
            y = y[(y.index >= pd.Timestamp(start)) & (y.index <= pd.Timestamp(end))]
            if p["transform"] == "rebase 100 at start":
                y = rebase(y)
            label = f"{p['series_id']}{tag or (' current' if p.get('first_vs_current') else '')} ({p['transform']})"
            out.append(pd.DataFrame({"label": label, "axis": p["axis"], "date": y.index, "value": y.values}))
    if not out:
        return pd.DataFrame(columns=["label", "axis", "date", "value"])
    return pd.concat(out, ignore_index=True).dropna(subset=["value"])
