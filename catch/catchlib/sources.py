"""Fetchers for FRED, ALFRED, the FRED release calendar and ISM's public report pages.

Endpoints and documentation links are listed in catch/SOURCES.md.

The FRED API key is read from the FRED_API_KEY environment variable and is
never printed: every URL or error message that leaves this module passes
through `redact()`. Without a key the collector uses the keyless routes
(fredgraph.csv, the ALFRED graph CSV and the ALFRED/FRED HTML pages).
"""
import html as _html
import io
import os
import re
import time
from datetime import date, datetime, timedelta

import pandas as pd

FRED = "https://fred.stlouisfed.org"
ALFRED = "https://alfred.stlouisfed.org"
API = "https://api.stlouisfed.org/fred"
ISM_INDEX = "https://www.ismworld.org/supply-management-news-and-reports/reports/ism-pmi-reports/"
ALFRED_MAX_COLUMNS = 12  # the ALFRED graph CSV returns at most 12 series per request (tested 11 Dec 2026)

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
          "October", "November", "December"]


class FetchError(RuntimeError):
    pass


def redact(text):
    return re.sub(r"(api_key=)[^&\s'\"]+", r"\1***", str(text))


def html_text(raw):
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", _html.unescape(s))


class Http:
    """requests wrapper: retries, a small pause between calls, redacted errors."""

    def __init__(self, timeout=120, retries=3, pause=0.4):
        import requests

        self._s = requests.Session()
        self.timeout, self.retries, self.pause = timeout, retries, pause

    def get(self, url, params=None):
        last = None
        for i in range(self.retries):
            try:
                r = self._s.get(url, params=params, timeout=self.timeout)
                time.sleep(self.pause)
                if r.status_code == 200:
                    return r.text
                last = f"HTTP {r.status_code} from {redact(r.url)}"
                if r.status_code in (400, 401, 403, 404):
                    break
            except Exception as e:  # network errors
                last = f"{type(e).__name__}: {redact(e)}"
            time.sleep(2 * (i + 1))
        raise FetchError(redact(last))


def _obs_frame(dates, values):
    df = pd.DataFrame({"period": list(dates), "value": pd.to_numeric(pd.Series(list(values)), errors="coerce")})
    return df.dropna(subset=["value"]).reset_index(drop=True)


class Sources:
    def __init__(self, http=None, api_key=None):
        self.http = http or Http()
        key = api_key if api_key is not None else os.environ.get("FRED_API_KEY", "")
        self._key = key.strip() or None

    @property
    def has_key(self):
        return self._key is not None

    def _api(self, path, **params):
        params.update(api_key=self._key, file_type="json")
        import json

        return json.loads(self.http.get(f"{API}/{path}", params=params))

    # ---- current vintage -------------------------------------------------
    def current(self, sid):
        """Current-vintage history: DataFrame(period, value)."""
        if self.has_key:
            j = self._api("series/observations", series_id=sid)
            obs = j.get("observations", [])
            return _obs_frame([o["date"] for o in obs], [o["value"] for o in obs])
        txt = self.http.get(f"{FRED}/graph/fredgraph.csv", params={"id": sid})
        df = pd.read_csv(io.StringIO(txt), na_values=["."])
        if df.shape[1] != 2:
            raise FetchError(f"fredgraph.csv for {sid}: unexpected columns {list(df.columns)}")
        return _obs_frame(df.iloc[:, 0].astype(str), df.iloc[:, 1])

    # ---- ALFRED vintages -------------------------------------------------
    def vintage_dates(self, sid):
        if self.has_key:
            out, offset = [], 0
            while True:
                j = self._api("series/vintagedates", series_id=sid, offset=offset, limit=10000)
                out += j.get("vintage_dates", [])
                if len(out) >= int(j.get("count", 0)) or not j.get("vintage_dates"):
                    return out
                offset = len(out)
        raw = self.http.get(f"{ALFRED}/series/downloaddata", params={"seid": sid})
        i = raw.find("form_selected_vintage_dates")
        if i < 0:
            raise FetchError(f"ALFRED download page for {sid}: vintage list not found")
        j = raw.find("</select>", i)
        return sorted(set(re.findall(r'value="(\d{4}-\d\d-\d\d)"', raw[i:j])))

    def vintage_values(self, sid, vintages, cosds):
        """Values of `sid` as of each vintage. Returns {vintage: Series(period -> value)}.

        cosds: observation start per vintage (None = full history). Batched at 12 per request.
        """
        out = {}
        for k in range(0, len(vintages), ALFRED_MAX_COLUMNS):
            vs = vintages[k:k + ALFRED_MAX_COLUMNS]
            cs = [c or "1776-07-04" for c in cosds[k:k + ALFRED_MAX_COLUMNS]]
            params = {"id": ",".join([sid] * len(vs)), "vintage_date": ",".join(vs), "cosd": ",".join(cs)}
            txt = self.http.get(f"{ALFRED}/graph/alfredgraph.csv", params=params)
            df = pd.read_csv(io.StringIO(txt), na_values=["."], dtype={0: str})
            df = df.set_index(df.columns[0])
            for v in vs:
                col = f"{sid}_{v.replace('-', '')}"
                if col not in df.columns:
                    raise FetchError(f"ALFRED CSV for {sid} lacks column {col}")
                out[v] = pd.to_numeric(df[col], errors="coerce").dropna()
        return out

    # ---- release dates ---------------------------------------------------
    def calendar(self, rid, year):
        """FRED release calendar (HTML). Returns list of dicts(date, time_et, past).

        FRED shows times in US Central time; converted to ET by adding one hour.
        """
        rows, page = [], 1
        while True:
            params = {"rid": rid, "y": year, "vs": f"{year}-01-01", "ve": f"{year}-12-31"}
            if page > 1:
                params["pageID"] = page
            raw = self.http.get(f"{FRED}/releases/calendar", params=params)
            s = re.sub(r"<script.*?</script>|<style.*?</style>", "", raw, flags=re.S)
            s = _html.unescape(re.sub(r"<[^>]+>", "|", s))
            s = re.sub(r"\s*\|[\s|]*", "|", s)
            for m in re.finditer(r"\|(\w+day) (\w+) (\d\d), (\d{4})\|(Updated\|)?(\d{1,2}):(\d\d) (am|pm)\|", s):
                d = datetime.strptime(f"{m.group(2)} {m.group(3)} {m.group(4)}", "%B %d %Y").date()
                h = int(m.group(6)) % 12 + (12 if m.group(8) == "pm" else 0) + 1
                rows.append({"date": d.isoformat(), "time_et": f"{h:02d}:{m.group(7)}", "past": bool(m.group(5))})
            if f"pageID={page + 1}" in raw:
                page += 1
                continue
            return rows

    def release_dates_api(self, rid, start, end):
        j = self._api("release/dates", release_id=rid, realtime_start=start, realtime_end=end,
                      include_release_dates_with_no_data="true", limit=10000)
        return [d["date"] for d in j.get("release_dates", [])]

    # ---- verification ----------------------------------------------------
    def series_check(self, sid):
        """(title, release_ids) for a FRED series."""
        if self.has_key:
            s = self._api("series", series_id=sid)["seriess"][0]
            r = self._api("series/release", series_id=sid)["releases"]
            return s["title"], sorted({int(x["id"]) for x in r})
        raw = self.http.get(f"{FRED}/series/{sid}")
        t = re.search(r"<title>(.*?) \(" + re.escape(sid) + r"\)", raw, flags=re.S)
        rids = sorted({int(x) for x in re.findall(r"/release(?:s/calendar)?\?rid=(\d+)", raw)})
        return (_html.unescape(t.group(1)).strip() if t else None), rids

    def release_name(self, rid):
        if self.has_key:
            return self._api("release", release_id=rid)["releases"][0]["name"]
        raw = self.http.get(f"{FRED}/release", params={"rid": rid})
        t = re.search(r"<title>(.*?)\s*\|", raw, flags=re.S)
        return _html.unescape(t.group(1)).strip() if t else None

    # ---- ISM -------------------------------------------------------------
    def ism_report(self, page_template, today):
        """Latest headline PMI from ISM's public report page.

        Returns dict(period, value, next_release, next_period) or raises FetchError.
        The page for the most recent reference month is tried first, then the month before.
        """
        tried = []
        for back in (1, 2):
            m = (today.replace(day=1) - timedelta(days=1)) if back == 1 else \
                ((today.replace(day=1) - timedelta(days=1)).replace(day=1) - timedelta(days=1))
            url = page_template.format(month=MONTHS[m.month - 1].lower())
            tried.append(url)
            try:
                s = html_text(self.http.get(url))
            except FetchError:
                continue
            hit = month = None
            for h in re.finditer(r"(?:Manufacturing|Services) PMI\W{0,4}registered (\d{1,2}\.\d) percent", s):
                near = s[max(0, h.start() - 60): h.end() + 20]
                month = re.search(r"(?:percent in|In) (" + "|".join(MONTHS) + r")\b", near)
                if month:
                    hit = h
                    break
            if not hit:
                continue
            ref_month = MONTHS.index(month.group(1)) + 1
            ref_year = today.year if ref_month < today.month else today.year - 1
            nxt = re.search(r"featuring (" + "|".join(MONTHS) + r") (\d{4}) data will be released at "
                            r"(\d{1,2}:\d\d) a\.m\. ET on \w+, (\w+ \d{1,2}, \d{4})", s)
            out = {"period": date(ref_year, ref_month, 1).isoformat(), "value": float(hit.group(1)),
                   "next_release": None, "next_period": None, "url": url}
            if nxt:
                out["next_release"] = datetime.strptime(nxt.group(4), "%B %d, %Y").date().isoformat()
                out["next_period"] = date(int(nxt.group(2)), MONTHS.index(nxt.group(1)) + 1, 1).isoformat()
                out["next_time_et"] = f"{int(nxt.group(3).split(':')[0]):02d}:{nxt.group(3).split(':')[1]}"
            return out
        raise FetchError("ISM headline PMI not found on " + ", ".join(tried))
