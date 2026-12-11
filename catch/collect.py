#!/usr/bin/env python3
"""fedwatcher data catch: collector entry point.

    python catch/collect.py --week        # weekly run (the scheduled task runs this)
    python catch/collect.py --backfill    # one-off full backfill
    python catch/collect.py --verify      # check registry series and release IDs against FRED
    python catch/collect.py --depth       # rewrite catch/DEPTH.md from the stored tables

See catch/README.md.
"""
import argparse
import os
import sys
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from catchlib import registry  # noqa: E402
from catchlib.compute import MARKET, SURPRISE_SD_CSV, Collector  # noqa: E402
from catchlib.report import derive_surprise_sd, write_depth, write_exports, write_weekly  # noqa: E402
from catchlib.sources import FetchError, Sources  # noqa: E402
from catchlib.store import Store  # noqa: E402


def run(mode, today=None, data_dir=None, sources=None, charts=True, outputs=True, consensus_path=None,
        sd_path=None, export_dir=None, weekly_path=None, depth_path=None, verbose=True):
    reg = registry.load()
    store = Store(data_dir)
    store.ensure_all()
    src = sources or Sources()
    kw = {}
    if consensus_path:
        kw["consensus_path"] = consensus_path
    if sd_path:
        kw["sd_path"] = sd_path
    col = Collector(store, src, reg, today=today, mode=mode, verbose=verbose, **kw)
    t = col.today
    col.say(f"catch {mode} for {t} ({'FRED API key set' if src.has_key else 'no FRED_API_KEY: keyless routes'})")
    if not src.has_key:
        col.notes.append("FRED_API_KEY not set: used fredgraph.csv, the ALFRED graph CSV and HTML pages; "
                         "future release dates limited to what the FRED calendar page lists")

    years = [t.year - 1, t.year, t.year + 1] if (mode == "backfill" or t.month == 1) else [t.year, t.year + 1]
    col.update_calendar(years)

    obs = store.read("observations")
    for e in registry.fred_entries(reg).values():
        held = (obs.series_id == e["fred_series"]).any()
        col.update_observations(e["fred_series"], track_revisions=bool(held))
    for m in MARKET:
        col.update_observations(m, track_revisions=False)

    for e in reg.values():
        if e["fred_series"]:
            col.update_first_prints(e)
        else:
            col.update_ism(e)

    col.update_reactions()
    sd_rows = derive_surprise_sd(reg, sd_path or SURPRISE_SD_CSV) if outputs else None
    if sd_rows is None:
        col.notes.append("licensed consensus pack not present: kept the committed surprise_sd.csv")
    col.update_surprises()

    rel = store.read("releases")
    win = rel[(rel.release_date > (t - timedelta(days=7)).isoformat()) & (rel.release_date <= (t + timedelta(days=14)).isoformat())]
    col.counts["releases_seen"] = int(win[["series_id", "release_date"]].drop_duplicates().shape[0])
    col.log_run()

    if outputs:
        write_weekly(col, **({"path": weekly_path} if weekly_path else {}))
        write_depth(col, **({"path": depth_path} if depth_path else {}))
        write_exports(col, **({"export_dir": export_dir} if export_dir else {}))
    if charts:
        from catchlib.charts import write_charts

        write_charts(col)
    col.say(f"done: {col.counts}; failures: {len(col.failures)}")
    return col


def verify():
    reg = registry.load()
    src = Sources()
    bad = 0
    print(f"verifying via {'FRED API' if src.has_key else 'FRED HTML pages (no FRED_API_KEY)'}")
    names = {}
    for e in registry.fred_entries(reg).values():
        try:
            title, rids = src.series_check(e["fred_series"])
            rid = e["fred_release_id"]
            if rid not in names:
                names[rid] = src.release_name(rid)
        except FetchError as err:
            print(f"{e['id']}: FAILED {err}")
            bad += 1
            continue
        ok = title == e["verified"]["series_title"] and rid in rids and names[rid] == e["verified"]["release_name"]
        bad += not ok
        print(f"{e['id']}: {'OK' if ok else 'MISMATCH'} title={title!r} rids={rids} release={names[rid]!r}")
    return bad


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--week", action="store_true")
    g.add_argument("--backfill", action="store_true")
    g.add_argument("--verify", action="store_true")
    g.add_argument("--depth", action="store_true")
    ap.add_argument("--today", help="override today's date (YYYY-MM-DD), for tests and reruns")
    ap.add_argument("--data-dir", help="store directory (default data/catch/)")
    ap.add_argument("--no-charts", action="store_true")
    a = ap.parse_args(argv)
    if a.verify:
        return 1 if verify() else 0
    today = date.fromisoformat(a.today) if a.today else None
    if a.depth:
        col = Collector(Store(a.data_dir), Sources(), registry.load(), today=today, mode="depth")
        write_depth(col)
        return 0
    run("backfill" if a.backfill else "week", today=today, data_dir=a.data_dir, charts=not a.no_charts)
    return 0


if __name__ == "__main__":
    sys.exit(main())
