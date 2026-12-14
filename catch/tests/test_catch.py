"""Offline tests for the data catch: schema, append-only, idempotence, missing-consensus report,
no-key fallback. Network is never touched: a fake Sources object serves synthetic data."""
import os
import sys
from datetime import date

import numpy as np
import pandas as pd
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

import add_consensus  # noqa: E402
import collect  # noqa: E402
from catchlib import registry  # noqa: E402
from catchlib.compute import CONSENSUS_COLUMNS  # noqa: E402
from catchlib.sources import FetchError, Sources, redact  # noqa: E402
from catchlib.store import SCHEMAS, AppendOnlyError, Store  # noqa: E402

TODAY = date(2026, 12, 11)


def monthly(n_end="2026-11-01", n=40):
    return [d.date().isoformat() for d in pd.date_range(end=n_end, periods=n, freq="MS")]


class FakeSources:
    """Synthetic FRED/ALFRED/ISM. Vintages: one per month, each adds one period."""
    has_key = False

    def __init__(self, ism_ok=True, alfred_ok=True, bump=0.0):
        self.ism_ok, self.alfred_ok, self.bump = ism_ok, alfred_ok, bump
        self.periods = monthly()
        self.vints = [f"{p[:4]}-{int(p[5:7]) % 12 + 1:02d}-05" if p[5:7] != "12" else f"{int(p[:4]) + 1}-01-05"
                      for p in self.periods]
        self.weekly = [d.date().isoformat() for d in pd.date_range(end="2026-12-05", periods=60, freq="W-SAT")]
        self.mkt = [d.date().isoformat() for d in pd.bdate_range("2024-01-01", "2026-12-10")]

    def _val(self, sid, i, vint_i=None):
        base = {"PAYEMS": 150000 + 100 * i, "UNRATE": 4.0 + 0.01 * i, "ICSA": 220000 + 10 * i}.get(sid, 100 + 0.3 * i)
        rev = 0 if vint_i is None or vint_i == i else 5 * (vint_i - i)
        return base + rev + self.bump

    def current(self, sid):
        if sid in ("DGS2", "DGS10", "DFII10", "T10YIE", "SP500"):
            v = np.linspace(3, 4, len(self.mkt)) if sid != "SP500" else np.linspace(4000, 6000, len(self.mkt))
            return pd.DataFrame({"period": self.mkt, "value": v})
        ps = self.weekly if sid == "ICSA" else self.periods
        return pd.DataFrame({"period": ps, "value": [self._val(sid, i, len(ps)) for i in range(len(ps))]})

    def vintage_dates(self, sid):
        if not self.alfred_ok:
            raise FetchError("ALFRED down")
        if sid == "ICSA":
            return [(pd.Timestamp(p) + pd.Timedelta(days=5)).date().isoformat() for p in self.weekly]
        return list(self.vints)

    def vintage_values(self, sid, vintages, cosds):
        ps = self.weekly if sid == "ICSA" else self.periods
        allv = self.vintage_dates(sid)
        out = {}
        for v in vintages:
            k = allv.index(v)
            out[v] = pd.Series({ps[i]: self._val(sid, i, k) for i in range(k + 1)})
        return out

    def calendar(self, rid, year):
        if year != 2026:
            return []
        return [{"date": "2026-12-16", "time_et": "08:30", "past": False},
                {"date": "2026-12-23", "time_et": "08:30", "past": False},
                {"date": "2027-03-01", "time_et": "08:30", "past": False}]

    def release_dates_api(self, rid, s, e):
        raise AssertionError("API must not be called without a key")

    def ism_report(self, tpl, today):
        if not self.ism_ok:
            raise FetchError("ISM blocked")
        return {"period": "2026-11-01", "value": 55.4, "next_release": "2027-01-05", "next_period": "2026-12-01",
                "next_time_et": "10:00", "url": tpl}


@pytest.fixture
def env(tmp_path):
    con = tmp_path / "consensus.csv"
    con.write_text(",".join(CONSENSUS_COLUMNS) + "\n")
    return {"data_dir": str(tmp_path / "data"), "consensus_path": str(con), "sd_path": str(tmp_path / "sd.csv"),
            "weekly_path": str(tmp_path / "WEEKLY.md"), "depth_path": str(tmp_path / "DEPTH.md"),
            "export_dir": str(tmp_path / "exports")}


def run(env, src=None, today=TODAY, mode="week"):
    return collect.run(mode, today=today, sources=src or FakeSources(), charts=False, outputs=True,
                       verbose=False, **env)


def snapshot(data_dir):
    st = Store(data_dir)
    return {t: st.read(t) for t in SCHEMAS}


# ---- registry and schema ------------------------------------------------------
def test_registry_loads_eleven_releases():
    reg = registry.load()
    assert set(reg) == {"PAYEMS", "UNRATE", "CPIAUCSL", "CPILFESL", "PCEPILFE", "JTSJOL", "ISM_MFG", "ISM_SVC",
                        "RSAFS", "ICSA", "PPIFIS"}
    assert reg["ISM_MFG"]["fred_series"] is None and reg["PAYEMS"]["fred_release_id"] == 50
    assert all(e["tier"] == 1 and e["visibility"] == "public" for e in reg.values())


def test_registry_rejects_bad_entry():
    e = dict(registry.load()["PAYEMS"])
    e["default_transform"] = "log"
    with pytest.raises(registry.RegistryError):
        registry.validate(e)


def test_tables_match_schema(env):
    run(env)
    for t, df in snapshot(env["data_dir"]).items():
        assert list(df.columns) == list(SCHEMAS[t]), t
        raw = pd.read_parquet(os.path.join(env["data_dir"], f"{t}.parquet"))
        assert list(raw.columns) == list(SCHEMAS[t]), t
    s = snapshot(env["data_dir"])
    assert len(s["first_prints"]) > 0 and len(s["observations"]) > 0 and len(s["run_log"]) == 1
    assert set(s["reactions"].status.dropna()) <= {"filled", "pending"}


# ---- append-only --------------------------------------------------------------
def test_store_append_keeps_old_rows(tmp_path):
    st = Store(str(tmp_path))
    st.append("run_log", [{"run_at": "a", "mode": "week", "releases_seen": 1}])
    st.append("run_log", [{"run_at": "b", "mode": "week", "releases_seen": 2}])
    df = st.read("run_log")
    assert list(df.run_at) == ["a", "b"]


def test_store_detects_changed_rows(tmp_path, monkeypatch):
    st = Store(str(tmp_path))
    st.append("run_log", [{"run_at": "a", "mode": "week"}])
    real = st.read

    def tampered(table):
        df = real(table)
        if len(df) == 2:
            df.loc[0, "run_at"] = "changed"
        return df

    monkeypatch.setattr(st, "read", tampered)
    with pytest.raises(AppendOnlyError):
        st.append("run_log", [{"run_at": "b", "mode": "week"}])


def test_first_prints_never_overwritten(env):
    run(env)
    before = snapshot(env["data_dir"])
    # later week: ALFRED now reports different numbers for every vintage (a rewrite of history)
    run(env, src=FakeSources(bump=1000.0), today=date(2026, 12, 18))
    after = snapshot(env["data_dir"])
    for t in SCHEMAS:
        n = len(before[t])
        assert after[t].iloc[:n].equals(before[t]), f"{t}: stored rows changed"
    fp = after["first_prints"]
    assert not fp.duplicated(["series_id", "period"]).any()
    # the bump shows up as revisions of the current vintage instead
    assert len(after["revisions"]) > len(before["revisions"])


# ---- idempotence ----------------------------------------------------------------
def test_weekly_run_is_idempotent(env):
    run(env)
    first = snapshot(env["data_dir"])
    run(env)
    second = snapshot(env["data_dir"])
    for t in SCHEMAS:
        if t == "run_log":
            assert len(second[t]) == len(first[t]) + 1
        else:
            assert second[t].equals(first[t]), f"{t} changed on a repeat run"


# ---- missing-consensus report ------------------------------------------------------
def test_missing_consensus_report(env):
    col = run(env)
    miss = col.missing_consensus(14)
    assert ("2026-12-16", "RSAFS") in set(zip(miss.release_date, miss.series_id))
    assert "2027-03-01" not in set(miss.release_date)  # outside the 14-day window
    text = open(env["weekly_path"]).read()
    assert "## Missing consensus" in text and "--series RSAFS --date 2026-12-16" in text
    add_consensus.add("RSAFS", "2026-12-16", "0.3", "test poll", path=env["consensus_path"])
    col2 = run(env)
    miss2 = col2.missing_consensus(14)
    assert ("2026-12-16", "RSAFS") not in set(zip(miss2.release_date, miss2.series_id))


def test_add_consensus_validates_and_appends(env):
    p = env["consensus_path"]
    add_consensus.add("PAYEMS", "2027-01-08", "50", "Reuters poll", path=p)
    with pytest.raises(SystemExit):
        add_consensus.add("PAYEMS", "2027-01-08", "60", "Reuters poll", path=p)  # duplicate without --correction
    with pytest.raises(SystemExit):
        add_consensus.add("PAYEMS", "2027-02-05", "50000", "x", path=p)  # wrong unit
    with pytest.raises(SystemExit):
        add_consensus.add("NOPE", "2027-02-05", "1", "x", path=p)
    with pytest.raises(SystemExit):
        add_consensus.add("CPIAUCSL", "2027-13-01", "0.2", "x", path=p)
    add_consensus.add("PAYEMS", "2027-01-08", "60", "revised poll", path=p, correction=True)
    df = pd.read_csv(p, dtype=str)
    assert list(df.columns) == CONSENSUS_COLUMNS
    assert list(df.consensus) == ["50", "60"]  # first row untouched


def test_surprise_computed_from_first_print(env):
    add_consensus.add("PAYEMS", "2026-12-05", "50", "test", path=env["consensus_path"])
    run(env)
    su = Store(env["data_dir"]).read("surprises")
    row = su[su.series_id == "PAYEMS"].iloc[0]
    assert row.actual == 95.0 and row.consensus == 50.0 and row.surprise == 45.0  # fake m/m: 100k less a 5k prior-month revision


# ---- no-key fallback --------------------------------------------------------------
class RecordingHttp:
    def __init__(self):
        self.urls = []

    def get(self, url, params=None):
        self.urls.append((url, dict(params or {})))
        if "fredgraph.csv" in url:
            return "observation_date,PAYEMS\n2026-10-01,100\n2026-11-01,.\n"
        return '{"observations": [{"date": "2026-10-01", "value": "100"}]}'


def test_no_key_uses_keyless_routes(monkeypatch):
    monkeypatch.delenv("FRED_API_KEY", raising=False)
    h = RecordingHttp()
    s = Sources(http=h)
    assert not s.has_key
    df = s.current("PAYEMS")
    assert list(df.period) == ["2026-10-01"]  # "." is a missing value
    assert "fredgraph.csv" in h.urls[0][0] and "api_key" not in h.urls[0][1]


def test_key_uses_api_and_is_never_shown(monkeypatch):
    monkeypatch.setenv("FRED_API_KEY", "abcdef0123456789")
    h = RecordingHttp()
    s = Sources(http=h)
    assert s.has_key
    s.current("PAYEMS")
    assert "api.stlouisfed.org" in h.urls[0][0]
    assert redact("https://x/?series_id=A&api_key=abcdef0123456789&file_type=json").count("abcdef") == 0


def test_no_key_run_logs_it_and_keeps_going(env, monkeypatch):
    monkeypatch.delenv("FRED_API_KEY", raising=False)
    col = run(env, src=FakeSources(ism_ok=False))
    log = Store(env["data_dir"]).read("run_log").iloc[-1]
    assert "FRED_API_KEY not set" in log.notes
    assert "ISM blocked" in log.failures  # a blocked source is logged, the run still finishes
    assert col.counts["new_prints"] > 0


def test_alfred_down_falls_back_to_live(env):
    run(env)
    src = FakeSources(alfred_ok=False)
    src.periods = monthly(n_end="2026-12-01", n=41)
    run(env, src=src, today=date(2027, 1, 9))
    fp = Store(env["data_dir"]).read("first_prints")
    assert (fp[(fp.series_id == "PAYEMS") & (fp.period == "2026-12-01")].source == "live").all()


# ---- WEEKLY.md reaction cells ------------------------------------------------------
def test_pending_reaction_shows_na_in_every_column():
    from catchlib.report import reaction_cells

    pending = pd.Series({"d2y_bp": np.nan, "d10y_bp": np.nan, "dreal10_bp": np.nan, "dbe10_bp": 2.0,
                         "spx_pct": np.nan, "status": "pending"})
    assert reaction_cells(pending) == ["n/a"] * 5 + ["pending"]
    filled = pending.copy()
    filled[["d2y_bp", "d10y_bp", "dreal10_bp", "spx_pct"]] = [-7.0, -3.0, -2.0, -1.4706]
    filled["status"] = "filled"
    assert reaction_cells(filled) == ["-7.0", "-3.0", "-2.0", "2.0", "-1.47", "filled"]
    assert reaction_cells(None) == ["n/a"] * 5 + ["not computed"]


def test_weekly_md_pending_row_has_no_partial_values(env):
    class PartialMarket(FakeSources):
        def current(self, sid):
            df = super().current(sid)
            if sid != "T10YIE":  # breakeven published for the last day, nominal yields and S&P not yet
                df = df[df.period < self.mkt[-1]]
            return df

    src = PartialMarket()
    src.vints[-1] = src.mkt[-1]  # latest PAYEMS release falls on the last market day
    run(env, src=src)
    rows = [l for l in open(env["weekly_path"]).read().splitlines() if l.startswith(f"| {src.mkt[-1]} | PAYEMS")]
    assert rows, "expected the PAYEMS release row"
    cells = [c.strip() for c in rows[0].strip("|").split("|")]
    assert cells[-6:] == ["n/a"] * 5 + ["pending"]
