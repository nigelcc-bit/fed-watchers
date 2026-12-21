"""Parse the accessible-version SEP tables (federalreserve.gov fomcprojtabl<date>.htm) for every SEP:
Figure 2 (dot plot: participants per rate midpoint, by year) and Figures 3.B (unemployment) and 3.D (core PCE)
histograms (participants per 0.2-point bucket, current-meeting column only).
Output: data/agg_dots.csv (meeting, year, rate, count) and data/agg_hist.csv (meeting, variable, year, lo, hi, count).
Dec 2012 has no accessible page (PDF only); its rows are rebuilt from the individual compilation and flagged."""
import io, re, sys
from pathlib import Path
import pandas as pd
ST = Path(__file__).resolve().parents[1]; RAW = ST / "data/raw/sep_accessible"
MON = {"January": 1, "March": 3, "April": 4, "June": 6, "July": 7, "September": 9, "October": 10, "December": 12}

def sections(t):
    parts = re.split(r"<h4[^>]*>", t)[1:]
    for p in parts:
        title = re.sub(r"\s+", " ", re.sub("<[^>]+>", "", p.split("</h4>")[0])).strip()
        for tm in re.finditer(r"<table.*?</table>", p, re.S):
            yield title, tm.group(0)

def parse(f):
    meeting = re.search(r"(\d{8})", f.name).group(1); mon = int(meeting[4:6])
    t = f.read_text(errors="ignore"); dots, hist = [], []
    for title, tab in sections(t):
        try: df = pd.read_html(io.StringIO(tab))[0]
        except ValueError: continue
        if title.startswith("Figure 2"):
            df.columns = [str(c[-1] if isinstance(c, tuple) else c) for c in df.columns]
            rc = df.columns[0]
            if not re.search(r"Midpoint|Percent|Target", rc, re.I): continue  # liftoff-timing tables (2012-2015) are skipped
            for c in df.columns[1:]:
                yr = "LR" if "onger" in c else re.sub(r"\D", "", c)
                for _, r in df.iterrows():
                    try: rate = float(r[rc])
                    except (TypeError, ValueError): continue
                    if pd.notna(r[c]) and float(r[c]) > 0:
                        dots.append(dict(meeting=meeting, year=yr, rate=rate, count=int(r[c])))
        var = "u" if title.startswith("Figure 3.B") else "core" if title.startswith("Figure 3.D") else None
        if var:
            cols = list(df.columns)
            for c in cols[1:]:
                top, sub = (c if isinstance(c, tuple) else (c, ""))
                # keep only the current meeting's column: the one whose label is NOT the earlier projection
                label = str(sub).lower()
                if label and not label.startswith(pd.Timestamp(int(meeting[:4]), mon, 1).strftime("%B").lower()):
                    continue
                yr = "LR" if "onger" in str(top) else re.sub(r"\D", "", str(top))
                for _, r in df.iterrows():
                    rng = str(r[cols[0]]); m = re.findall(r"-?\d+\.\d+", rng)
                    if len(m) >= 2 and pd.notna(r[c]) and float(r[c]) > 0:
                        hist.append(dict(meeting=meeting, variable=var, year=yr, lo=float(m[0]), hi=float(m[1]), count=int(r[c])))
    return dots, hist

if __name__ == "__main__":
    D, H = [], []
    for f in sorted(RAW.glob("fomcprojtabl*.htm")):
        d, h = parse(f); D += d; H += h
        print(f.name, "dots", sum(x["count"] for x in d), "hist rows", len(h), file=sys.stderr)
    # Dec 2012: rebuild from the individual compilation (no accessible page)
    ind = pd.read_csv(ST / "data/sep_individual.csv", dtype={"year": str, "meeting": str})
    x = ind[ind.meeting == "20121212"]
    for (yr, rate), n in x.groupby(["year", "ff"]).size().items():
        D.append(dict(meeting="20121212", year=yr, rate=rate, count=int(n), source="individual_compilation"))
    for var in ["u", "core"]:
        for yr, g in x.groupby("year"):
            for v, n in g[var].dropna().value_counts().items():
                lo = round(v - ((round(v * 10) % 2) * 0.1) if var == "u" else v - ((round(v * 10) - 1) % 2) * 0.1, 1)
                H.append(dict(meeting="20121212", variable=var, year=yr, lo=lo, hi=round(lo + 0.1, 1), count=int(n), source="individual_compilation"))
    pd.DataFrame(D).to_csv(ST / "data/agg_dots.csv", index=False); pd.DataFrame(H).to_csv(ST / "data/agg_hist.csv", index=False)
