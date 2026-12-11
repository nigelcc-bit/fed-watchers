"""The explorer loader reads every FRED and catch file without error, and never writes to data/."""
import glob
import os
import sys

import numpy as np
import pandas as pd
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import loader as L  # noqa: E402

FRED_FILES = sorted(glob.glob(os.path.join(L.DATA, "raw", "fred", "*.csv")))
CATCH_FILES = sorted(glob.glob(os.path.join(L.DATA, "catch", "*.parquet")))


def data_state():
    out = {}
    for root, _, files in os.walk(L.DATA):
        for f in files:
            p = os.path.join(root, f)
            st = os.stat(p)
            out[p] = (st.st_size, st.st_mtime_ns)
    return out


@pytest.mark.parametrize("path", FRED_FILES, ids=os.path.basename)
def test_every_fred_csv_reads(path):
    df, sid = L.read_fred_csv(path)
    assert sid == os.path.basename(path)[:-4]
    assert len(df) > 0 and df["date"].is_monotonic_increasing and df["value"].notna().all()


@pytest.mark.parametrize("path", CATCH_FILES, ids=os.path.basename)
def test_every_catch_parquet_reads(path):
    df = pd.read_parquet(path)
    assert len(df.columns) > 0


def test_files_exist():
    assert FRED_FILES and CATCH_FILES


def test_every_dictionary_fred_file_is_loaded():
    d = L.read_dictionary()
    listed = set(d[d.file.str.match(r"^raw/fred/[^/]+\.csv$")].file)
    on_disk = {"raw/fred/" + os.path.basename(p) for p in FRED_FILES}
    long, skipped = L.load_all()
    loaded = set(long[long.source == L.SRC_FRED].series_id)
    for f in listed & on_disk:
        if os.path.join("data", f) not in skipped:
            assert os.path.basename(f)[:-4] in loaded, f


def test_catch_series_loaded_with_first_prints():
    long, _ = L.load_all()
    cur = set(long[long.source == L.SRC_CURRENT].series_id)
    first = set(long[long.source == L.SRC_FIRST].series_id)
    assert {"PAYEMS", "CPILFESL", "DGS2", "SP500"} <= cur
    assert {"PAYEMS", "UNRATE", "ICSA"} <= first
    assert list(long.columns) == L.COLUMNS
    assert long.units.notna().all() and long.frequency.notna().all()


def test_licensed_files_are_skipped():
    ignored = L.git_ignored(["data/raw/factset_consensus_ice_crwv/x.csv", "data/raw/fred/DGS2.csv"])
    assert "data/raw/factset_consensus_ice_crwv/x.csv" in ignored
    assert "data/raw/fred/DGS2.csv" not in ignored


def test_loader_and_build_do_not_write_to_data():
    before = data_state()
    long, _ = L.load_all()
    picks = [dict(series_id="PAYEMS", source=L.SRC_CURRENT, transform=t, first_vs_current=True, axis="left")
             for t in L.TRANSFORMS]
    for a in L.ALIGN:
        L.build(long, picks, "2020-01-01", "2026-12-31", a)
    assert data_state() == before


def test_transforms():
    idx = pd.date_range("2020-01-01", periods=25, freq="MS")
    s = pd.Series(np.arange(100.0, 125.0), index=idx)
    assert L.transform(s, "m/m change").iloc[-1] == 1.0
    assert round(L.transform(s, "y/y %").iloc[-1], 6) == round(100 * (124 / 112 - 1), 6)
    assert np.isnan(L.transform(s, "y/y %").iloc[11])
    gap = s.drop(idx[12])  # a missing month gives no y/y a year later instead of a wrong one
    assert np.isnan(L.transform(gap, "y/y %").loc[idx[24]])
    assert L.rebase(s).iloc[0] == 100.0
    # first prints: change uses the same-vintage prior, not the previous first print
    fp = pd.Series([10.0, 20.0], index=idx[:2])
    prior = pd.Series([9.0, 18.0], index=idx[:2])
    assert list(L.transform(fp, "m/m change", prior=prior)) == [1.0, 2.0]


def test_app_runs_headless():
    pytest.importorskip("streamlit")
    pytest.importorskip("plotly")
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_file(os.path.join(os.path.dirname(HERE), "app.py"), default_timeout=120).run()
    assert not at.exception, at.exception
    assert len(at.dataframe) == 1
