#!/usr/bin/env python3
"""Append one hand-entered consensus row to catch/consensus/consensus.csv.

    python catch/add_consensus.py --series PAYEMS --date 2027-01-08 --value 50 --source "Reuters poll"

Rows are only ever appended. A second row for the same release needs --correction; the
latest row then wins, and the earlier row stays in the file. For ISM (not on FRED) the
actual can be entered with --actual once the report is out.
"""
import argparse
import csv
import os
import sys
from datetime import date, datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from catchlib import registry  # noqa: E402
from catchlib.compute import CONSENSUS_COLUMNS, CONSENSUS_CSV, read_consensus  # noqa: E402


def add(series, when, value, source, entered_by="manual", actual=None, correction=False, path=CONSENSUS_CSV,
        reg=None):
    reg = reg or registry.load()
    if series not in reg:
        raise SystemExit(f"unknown series {series!r}; known: {', '.join(sorted(reg))}")
    try:
        d = date.fromisoformat(when)
    except ValueError:
        raise SystemExit(f"--date must be YYYY-MM-DD, got {when!r}")
    try:
        v = float(value)
    except ValueError:
        raise SystemExit(f"--value must be a number, got {value!r}")
    if actual is not None:
        try:
            actual = float(actual)
        except ValueError:
            raise SystemExit(f"--actual must be a number, got {actual!r}")
    if not source or not source.strip():
        raise SystemExit("--source is required (where the consensus came from)")
    e = reg[series]
    if e["default_transform"] in ("mom_pct", "yoy_pct") and abs(v) > 10:
        raise SystemExit(f"{series} consensus is a % change; {v} looks wrong")
    if series == "PAYEMS" and abs(v) > 2000:
        raise SystemExit("PAYEMS consensus is the m/m change in thousands (e.g. 50, not 50000)")
    if series == "ICSA" and abs(v) > 5000:
        raise SystemExit("ICSA consensus is in thousands of claims (e.g. 225, not 225000)")
    existing = read_consensus(path)
    if ((existing.release_date == d.isoformat()) & (existing.series_id == series)).any() and not correction:
        raise SystemExit(f"a row for {series} on {d} already exists; pass --correction to append a newer one")
    new_file = not os.path.exists(path) or os.path.getsize(path) == 0
    row = {"release_date": d.isoformat(), "series_id": series, "consensus": repr(v) if v != int(v) else str(int(v)),
           "unit": e["surprise_unit"], "source_note": source.strip(), "entered_by": entered_by,
           "entered_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "actual": "" if actual is None else str(actual)}
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CONSENSUS_COLUMNS)
        if new_file:
            w.writeheader()
        w.writerow(row)
    return row


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--series", required=True)
    ap.add_argument("--date", required=True, help="release date, YYYY-MM-DD")
    ap.add_argument("--value", required=True, help="consensus, in the registry's surprise_unit")
    ap.add_argument("--source", required=True)
    ap.add_argument("--entered-by", default="manual")
    ap.add_argument("--actual", help="ISM only: the headline actual, once released")
    ap.add_argument("--correction", action="store_true")
    a = ap.parse_args(argv)
    row = add(a.series, a.date, a.value, a.source, a.entered_by, a.actual, a.correction)
    print("appended:", row)
    return 0


if __name__ == "__main__":
    sys.exit(main())
