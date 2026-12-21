"""Parse the Fed's SEP participant keys (FOMC<date>SEPkey.pdf) into data/sep_keys.csv:
meeting, participant number, name as printed, affiliation, and a person id (normalised surname) used to link
participants across meetings. Names are public (released by the Fed with a 5- or 10-year lag)."""
import re, subprocess
from pathlib import Path
import pandas as pd
ST = Path(__file__).resolve().parents[1]; RAW = ST / "data/raw/sep_keys"
CITY = r"(?:Boston|New York|Philadelphia|Cleveland|Richmond|Atlanta|Chicago|St\. Louis|Minneapolis|Kansas City|Dallas|San Francisco)"
ROW = re.compile(r"^\s*(\d{1,2})\s+(.+?)\s+(" + CITY + r" (?:FRB|Reserve Bank)|Board of Governors|Office of Board Members)\s*$")
def pid(name):
    n = re.sub(r"\b(Chair|Chairman|Vice|Governor|Jr\.?|Sr\.?|III|II)\b", "", name)
    toks = [t for t in re.split(r"[\s.,]+", n) if t]
    return toks[-1].lower() if toks else ""
rows = []
for f in sorted(RAW.glob("FOMC*SEPkey.pdf")):
    m = re.search(r"(\d{8})", f.name).group(1)
    txt = subprocess.run(["pdftotext", "-layout", str(f), "-"], capture_output=True, text=True).stdout
    for line in txt.splitlines():
        r = ROW.match(line)
        if r and re.search(r"Reserve Bank|Board|FRB", r.group(3)):
            rows.append(dict(meeting=m, participant=int(r.group(1)), name=r.group(2).strip(), affiliation=r.group(3).strip(), person=pid(r.group(2))))
k = pd.DataFrame(rows); k.to_csv(ST / "data/sep_keys.csv", index=False)
print(k.groupby("meeting").size().describe()); print(k.groupby("person").agg(n=("meeting", "size"), names=("name", lambda s: "; ".join(sorted(set(s))))).to_string())
