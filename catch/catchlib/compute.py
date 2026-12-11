"""The collector: backfill and weekly steps. Every step appends; nothing is overwritten."""
import csv
import json
import os
from datetime import date, datetime, timedelta, timezone

import numpy as np
import pandas as pd

from .calendar_rules import ism_release_date
from .registry import CATCH_DIR
from .sources import FetchError
from .store import latest

MARKET = {"DGS2": "d2y_bp", "DGS10": "d10y_bp", "DFII10": "dreal10_bp", "T10YIE": "dbe10_bp", "SP500": "spx_pct"}
REACTION_START = "1976-06-01"  # DGS2 starts 1976-06-01 on FRED (checked by the backfill, see DEPTH.md)
CONSENSUS_CSV = os.path.join(CATCH_DIR, "consensus", "consensus.csv")
CONSENSUS_COLUMNS = ["release_date", "series_id", "consensus", "unit", "source_note", "entered_by", "entered_at",
                     "actual"]
SURPRISE_SD_CSV = os.path.join(CATCH_DIR, "derived", "surprise_sd.csv")


def now_utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def shift_period(period, freq, n):
    p = pd.Timestamp(period)
    if freq == "weekly":
        return (p + pd.Timedelta(days=7 * n)).date().isoformat()
    return (p + pd.DateOffset(months=n)).date().isoformat()


def transform_actual(entry, value, prior, prior12):
    t = entry["default_transform"]
    if t == "level":
        x = value
    elif t == "mom_change":
        x = value - prior if prior is not None and not pd.isna(prior) else np.nan
    elif t == "mom_pct":
        x = 100 * (value / prior - 1) if prior is not None and not pd.isna(prior) else np.nan
    else:
        x = 100 * (value / prior12 - 1) if prior12 is not None and not pd.isna(prior12) else np.nan
    if pd.isna(x):
        return np.nan
    x = x * float(entry.get("actual_scale") or 1)
    return round(float(x), int(entry.get("actual_round", 3)))


# ---- consensus CSV ---------------------------------------------------------
def read_consensus(path=CONSENSUS_CSV):
    if not os.path.exists(path):
        return pd.DataFrame(columns=CONSENSUS_COLUMNS)
    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    missing = [c for c in CONSENSUS_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"consensus.csv is missing columns {missing}")
    df = df[df["release_date"].str.strip() != ""].copy()
    df["consensus_num"] = pd.to_numeric(df["consensus"], errors="coerce")
    df["actual_num"] = pd.to_numeric(df["actual"], errors="coerce")
    return df


def read_surprise_sd(path=SURPRISE_SD_CSV):
    if not os.path.exists(path):
        return pd.DataFrame(columns=["series_id", "as_of", "sd", "n"])
    return pd.read_csv(path, dtype={"series_id": str, "as_of": str}, comment="#")


class Collector:
    def __init__(self, store, sources, reg, today=None, mode="week", consensus_path=CONSENSUS_CSV,
                 sd_path=SURPRISE_SD_CSV, verbose=True):
        self.store, self.src, self.reg = store, sources, reg
        self.today = today or date.today()
        self.mode = mode
        self.consensus_path, self.sd_path = consensus_path, sd_path
        self.verbose = verbose
        self.failures, self.notes = [], []
        self.counts = {"releases_seen": 0, "new_prints": 0, "revisions": 0, "reactions_filled": 0}
        self.run_at = now_utc()
        self.week_prints, self.week_revisions = [], []

    def say(self, msg):
        if self.verbose:
            print(msg, flush=True)

    def fail(self, label, err):
        self.failures.append(f"{label}: {err}")
        self.say(f"  FAILED {label}: {err}")

    @property
    def iso_today(self):
        return self.today.isoformat()

    # ---- observations and revisions -------------------------------------
    def update_observations(self, sid, track_revisions=True):
        try:
            cur = self.src.current(sid)
        except FetchError as e:
            self.fail(f"observations {sid}", e)
            return
        obs = self.store.read("observations")
        stored = latest(obs[obs.series_id == sid], ["series_id", "period"]).set_index("period")["value"]
        cur = cur.set_index("period")["value"]
        is_new = ~cur.index.isin(stored.index)
        common = cur.index[~is_new]
        changed = common[~np.isclose(cur[common].values, stored.reindex(common).values, rtol=0, atol=1e-9)]
        rows = [{"series_id": sid, "period": p, "value": cur[p], "vintage_date": self.iso_today,
                 "source": "fred_api" if self.src.has_key else "fredgraph", "recorded_at": self.run_at}
                for p in list(cur.index[is_new]) + list(changed)]
        self.store.append("observations", rows)
        if track_revisions and len(changed) and sid in {e["fred_series"] for e in self.reg.values()}:
            rev = [{"series_id": sid, "period": p, "old_value": stored[p], "new_value": cur[p],
                    "detected_at": self.iso_today, "vintage_date": self.iso_today} for p in changed]
            n = self.store.append("revisions", rev)
            self.counts["revisions"] += n
            self.week_revisions += rev
        self.say(f"  observations {sid}: {int(is_new.sum())} new, {len(changed)} changed")

    # ---- release calendar ------------------------------------------------
    def update_calendar(self, years):
        rel = self.store.read("releases")
        have = set(zip(rel.series_id, rel.release_date))
        rows = []
        by_rid = {}
        for e in self.reg.values():
            if e["fred_release_id"]:
                by_rid.setdefault(e["fred_release_id"], []).append(e)
        for rid, entries in by_rid.items():
            for y in years:
                try:
                    cal = self.src.calendar(rid, y)
                except FetchError as e:
                    self.fail(f"calendar rid={rid} {y}", e)
                    continue
                if self.src.has_key and y >= self.today.year:
                    try:
                        extra = self.src.release_dates_api(rid, f"{y}-01-01", f"{y}-12-31")
                        known = {c["date"] for c in cal}
                        cal += [{"date": d, "time_et": None, "past": d <= self.iso_today} for d in extra if d not in known]
                    except FetchError as e:
                        self.fail(f"release/dates rid={rid} {y}", e)
                for c in cal:
                    for e in entries:
                        if (e["id"], c["date"]) in have:
                            continue
                        have.add((e["id"], c["date"]))
                        rows.append({"release_id": rid, "series_id": e["id"], "release_date": c["date"],
                                     "release_time_et": c["time_et"] or e.get("typical_time_et"),
                                     "reference_period": None, "source": "fred_calendar",
                                     "time_basis": "calendar" if c["time_et"] else "typical",
                                     "recorded_at": self.run_at})
        n = self.store.append("releases", rows)
        self.say(f"  calendar: {n} release-date rows added for years {years}")

    def _calendar_times(self):
        rel = self.store.read("releases")
        rel = rel[rel.time_basis == "calendar"]
        return {(r.series_id, r.release_date): r.release_time_et for r in rel.itertuples()}

    # ---- first prints ----------------------------------------------------
    def update_first_prints(self, e):
        sid, freq = e["id"], e["frequency"]
        fp = self.store.read("first_prints")
        mine = fp[fp.series_id == e["id"]]
        max_seen = mine.period.max() if len(mine) else None
        last_rel = mine.release_date.max() if len(mine) else None
        try:
            vint = self.src.vintage_dates(e["fred_series"])
        except FetchError as err:
            self.fail(f"ALFRED vintage dates {sid}", err)
            return self._live_first_prints(e, max_seen)
        if last_rel:
            vint = [v for v in vint if v > last_rel]
        if not vint:
            return
        lookback = 10 if freq == "weekly" else 14
        times = self._calendar_times()
        prints, rels = [], []
        batch = 12
        for k in range(0, len(vint), batch):
            vs = vint[k:k + batch]
            cosd = shift_period(max_seen, freq, -lookback) if max_seen else None
            try:
                vals = self.src.vintage_values(e["fred_series"], vs, [cosd] * len(vs))
            except FetchError as err:
                self.fail(f"ALFRED values {sid} {vs[0]}..{vs[-1]}", err)
                if not prints and last_rel:
                    return self._live_first_prints(e, max_seen)
                break
            for v in vs:
                ser = vals[v]
                if ser.empty:
                    continue
                if max_seen is None:  # the series' first vintage: its history is not a first print
                    max_seen = ser.index.max()
                    continue
                new = sorted(p for p in ser.index if p > max_seen)
                for p in new:
                    prints.append({"series_id": sid, "period": p, "value": ser[p],
                                   "prior_value": ser.get(shift_period(p, freq, -1), np.nan),
                                   "prior12_value": ser.get(shift_period(p, freq, -12), np.nan) if freq == "monthly" else np.nan,
                                   "release_date": v, "fetched_at": self.run_at, "source": "alfred"})
                if new:
                    max_seen = new[-1]
                    t = times.get((sid, v))
                    rels.append({"release_id": e["fred_release_id"], "series_id": sid, "release_date": v,
                                 "release_time_et": t or e.get("typical_time_et"), "reference_period": new[-1],
                                 "source": "alfred", "time_basis": "calendar" if t else "typical",
                                 "recorded_at": self.run_at})
            if self.mode == "backfill" and k and k % 120 == 0:
                self.say(f"    {sid}: {k}/{len(vint)} vintages")
        self._store_prints(prints, rels)
        self.say(f"  first prints {sid}: {len(prints)} new from {len(vint)} vintages (ALFRED)")

    def _store_prints(self, prints, rels):
        fp = self.store.read("first_prints")
        have = set(zip(fp.series_id, fp.period))
        prints = [p for p in prints if (p["series_id"], p["period"]) not in have]
        n = self.store.append("first_prints", prints)
        self.counts["new_prints"] += n
        self.week_prints += prints
        rel = self.store.read("releases")
        known = latest(rel, ["series_id", "release_date"])
        known = {(r.series_id, r.release_date): r.reference_period for r in known.itertuples()}
        # add a row when the date is new, or when only a calendar row (no reference period) exists
        rels = [r for r in rels if (r["series_id"], r["release_date"]) not in known
                or pd.isna(known[(r["series_id"], r["release_date"])])]
        self.store.append("releases", rels)

    def _live_first_prints(self, e, max_seen):
        """Fallback when ALFRED is unreachable: take new periods from the current vintage."""
        obs = self.store.read("observations")
        cur = latest(obs[obs.series_id == e["fred_series"]], ["series_id", "period"]).set_index("period")["value"]
        if max_seen is None or cur.empty:
            return
        new = sorted(p for p in cur.index if p > max_seen)
        rel = self.store.read("releases")
        past = rel[(rel.series_id == e["id"]) & (rel.release_date <= self.iso_today)].release_date
        rdate = past.max() if len(past) else self.iso_today
        prints = [{"series_id": e["id"], "period": p, "value": cur[p],
                   "prior_value": cur.get(shift_period(p, e["frequency"], -1), np.nan),
                   "prior12_value": cur.get(shift_period(p, e["frequency"], -12), np.nan),
                   "release_date": rdate, "fetched_at": self.run_at, "source": "live"} for p in new]
        self._store_prints(prints, [])
        self.notes.append(f"{e['id']}: first print taken live from the current vintage (ALFRED unreachable)")

    # ---- ISM -------------------------------------------------------------
    def update_ism(self, e):
        try:
            r = self.src.ism_report(e["ism_page"], self.today)
        except FetchError as err:
            self.fail(f"ISM page {e['id']}", err)
            self.notes.append(f"{e['id']}: actual is manual this week (add it to consensus.csv)")
            r = None
        rels, prints = [], []
        if r:
            rd = self._release_date_for(e["id"], r["period"]) or ism_release_date(e["id"], r["period"])
            prints.append({"series_id": e["id"], "period": r["period"], "value": r["value"],
                           "release_date": rd, "fetched_at": self.run_at, "source": "ism_web"})
            rels.append({"release_id": None, "series_id": e["id"], "release_date": rd,
                         "release_time_et": e.get("typical_time_et"), "reference_period": r["period"],
                         "source": "ism_rule", "time_basis": "typical", "recorded_at": self.run_at})
            if r.get("next_release"):
                rels.append({"release_id": None, "series_id": e["id"], "release_date": r["next_release"],
                             "release_time_et": r.get("next_time_et") or e.get("typical_time_et"),
                             "reference_period": r["next_period"], "source": "ism_web",
                             "time_basis": "calendar", "recorded_at": self.run_at})
        # manual actuals entered in consensus.csv
        try:
            con = read_consensus(self.consensus_path)
        except ValueError as err:
            self.fail("consensus.csv", err)
            con = pd.DataFrame(columns=CONSENSUS_COLUMNS + ["actual_num"])
        for c in con[(con.series_id == e["id"]) & con.actual_num.notna()].itertuples():
            rel = self.store.read("releases")
            hit = rel[(rel.series_id == e["id"]) & (rel.release_date == c.release_date)].reference_period.dropna()
            period = hit.iloc[-1] if len(hit) else (pd.Timestamp(c.release_date) - pd.offsets.MonthBegin(1)).date().isoformat()
            prints.append({"series_id": e["id"], "period": period, "value": c.actual_num,
                           "release_date": c.release_date, "fetched_at": self.run_at, "source": "manual"})
        self._store_prints(prints, rels)

    def _release_date_for(self, sid, period):
        rel = self.store.read("releases")
        hit = rel[(rel.series_id == sid) & (rel.reference_period == period)]
        return hit.release_date.iloc[0] if len(hit) else None

    # ---- reactions -------------------------------------------------------
    def update_reactions(self, since=REACTION_START):
        obs = self.store.read("observations")
        mkt = {}
        for m in MARKET:
            s = latest(obs[obs.series_id == m], ["series_id", "period"]).set_index("period")["value"].sort_index()
            mkt[m] = s
        rel = self.store.read("releases")
        rel = rel[(rel.release_date >= since) & (rel.release_date <= self.iso_today)]
        keys = sorted(set(zip(rel.release_date, rel.series_id)))
        old = latest(self.store.read("reactions"), ["release_date", "series_id"])
        old = {(r.release_date, r.series_id): r for r in old.itertuples()}
        cache, rows = {}, []
        for d, sid in keys:
            prev = old.get((d, sid))
            if prev is not None and prev.status == "filled":
                continue
            if d not in cache:
                cache[d] = self._reaction(d, mkt)
            vals, status = cache[d]
            if prev is not None and prev.status == status and all(
                    (pd.isna(getattr(prev, c)) and pd.isna(vals[c])) or getattr(prev, c) == vals[c] for c in vals):
                continue
            rows.append({"release_date": d, "series_id": sid, **vals, "status": status, "recorded_at": self.run_at})
        self.store.append("reactions", rows)
        self.counts["reactions_filled"] += sum(r["status"] == "filled" for r in rows)
        self.say(f"  reactions: {len(rows)} rows appended ({self.counts['reactions_filled']} filled)")

    def _reaction(self, d, mkt):
        vals, pending = {}, False
        for m, col in MARKET.items():
            s = mkt[m]
            if s.empty or d < s.index[0]:
                vals[col] = np.nan
                continue
            if d not in s.index:
                vals[col] = np.nan
                # not yet published (FRED lags a day) versus a market holiday long past
                if d > s.index[-1] or (self.today - date.fromisoformat(d)).days <= 7:
                    pending = True
                continue
            i = s.index.get_loc(d)
            if i == 0:
                vals[col] = np.nan
                continue
            a, b = s.iloc[i - 1], s.iloc[i]
            vals[col] = round(100 * (b / a - 1), 4) if m == "SP500" else round(100 * (b - a), 2)
        return vals, ("pending" if pending else "filled")

    # ---- surprises -------------------------------------------------------
    def update_surprises(self):
        try:
            con = read_consensus(self.consensus_path)
        except ValueError as err:
            self.fail("consensus.csv", err)
            return
        if con.empty:
            return
        fp = self.store.read("first_prints")
        sd = read_surprise_sd(self.sd_path)
        old = self.store.read("surprises")
        have = {(r.release_date, r.series_id, round(r.consensus, 6), round(r.actual, 6)) for r in old.itertuples()}
        rows = []
        for c in latest(con, ["release_date", "series_id"]).itertuples():
            e = self.reg.get(c.series_id)
            if e is None or pd.isna(c.consensus_num):
                continue
            hit = fp[(fp.series_id == c.series_id) & (fp.release_date == c.release_date)].sort_values("period")
            if hit.empty:
                continue
            h = hit.iloc[-1]
            actual = transform_actual(e, h.value, h.prior_value, h.prior12_value)
            if pd.isna(actual):
                continue
            surprise = round(actual - c.consensus_num, 6)
            s = sd[(sd.series_id == c.series_id) & (sd.as_of < c.release_date)]
            z = round(surprise / s.sd.iloc[-1], 3) if len(s) and s.sd.iloc[-1] > 0 else np.nan
            key = (c.release_date, c.series_id, round(c.consensus_num, 6), round(actual, 6))
            if key in have:
                continue
            rows.append({"release_date": c.release_date, "series_id": c.series_id, "reference_period": h.period,
                         "actual": actual, "consensus": c.consensus_num, "surprise": surprise, "surprise_z": z,
                         "consensus_source": c.source_note, "recorded_at": self.run_at})
        self.store.append("surprises", rows)
        self.say(f"  surprises: {len(rows)} rows appended")

    # ---- reports ---------------------------------------------------------
    def upcoming(self, days):
        rel = latest(self.store.read("releases"), ["series_id", "release_date"])
        end = (self.today + timedelta(days=days)).isoformat()
        up = rel[(rel.release_date > self.iso_today) & (rel.release_date <= end)]
        return up.sort_values(["release_date", "series_id"]).reset_index(drop=True)

    def missing_consensus(self, days=14):
        up = self.upcoming(days)
        try:
            con = read_consensus(self.consensus_path)
        except ValueError:
            con = pd.DataFrame(columns=CONSENSUS_COLUMNS)
        have = set(zip(con.release_date, con.series_id))
        mask = pd.Series([(d, s) not in have for d, s in zip(up.release_date, up.series_id)], index=up.index, dtype=bool)
        return up[mask].reset_index(drop=True)

    def log_run(self):
        row = {"run_at": self.run_at, "mode": self.mode, **self.counts,
               "failures": json.dumps(self.failures), "notes": json.dumps(self.notes)}
        self.store.append("run_log", [row])
        return row
