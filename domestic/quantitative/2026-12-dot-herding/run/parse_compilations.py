"""Parse Table 2 (participants' projections) from every released SEP compilation PDF into a long table.
Input: data/raw/sep_compilations/FOMC<date>SEPcompilation.pdf (federalreserve.gov, 5-year lag).
Output: data/sep_individual.csv with meeting, participant, year ('LR' for longer run), gdp, u, pce, core, ff.
Values are copied as printed (fed funds to 2 dp = 1/8-point midpoints rounded). Missing fields stay blank."""
import re, subprocess, sys
from pathlib import Path
import pandas as pd
ST = Path(__file__).resolve().parents[1]; RAW = ST / "data/raw/sep_compilations"
COLS = ["gdp", "u", "pce", "core", "ff"]
NUM = re.compile(r"(?<![\w.])-?\d+\.\d+(?![\w.])")
ROW = re.compile(r"^\s*(\d{1,2})\s+(\d{4}|LR)\b")

def parse(pdf):
    """Column positions are learned per file from complete rows (5 numbers: gdp, u, pce, core, ff);
    each number in any row is then assigned to the nearest learned column. Appendix tables are skipped."""
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True).stdout
    meeting = re.search(r"FOMC(\d{8})", pdf.name).group(1)
    raw, in_t2 = [], False
    for line in txt.splitlines():
        if re.search(r"Table 2\b", line): in_t2 = "Appendix" not in line
        if re.search(r"Table (2\.?[A-Z]|[3-9])\b|Figure \d|Scatter", line): in_t2 = False
        if not in_t2: continue
        m = ROW.match(line)
        if not m: continue
        nums = [((m.end() + x.start() + m.end() + x.end()) / 2, float(x.group())) for x in NUM.finditer(line[m.end():])]
        raw.append((int(m.group(1)), m.group(2), nums))
    full = [n for _, _, n in raw if len(n) == 5]
    if not full: return []
    centers = {c: float(pd.Series([n[i][0] for n in full]).median()) for i, c in enumerate(COLS)}
    rows = []
    for part, yr, nums in raw:
        rec = dict(meeting=meeting, participant=part, year=yr)
        for pos, v in nums:
            rec[min(centers, key=lambda c: abs(centers[c] - pos))] = v
        rows.append(rec)
    return rows

if __name__ == "__main__":
    allrows = []
    for pdf in sorted(RAW.glob("FOMC*SEPcompilation.pdf")):
        r = parse(pdf); allrows += r
        print(pdf.name, len(r), "rows", len({x['participant'] for x in r}), "participants", file=sys.stderr)
    df = pd.DataFrame(allrows)[["meeting", "participant", "year"] + COLS]
    df = df.drop_duplicates(["meeting", "participant", "year"], keep="first")
    df.to_csv(ST / "data/sep_individual.csv", index=False)
    print(df.groupby("meeting").agg(n=("participant", "nunique"), rows=("year", "size"), ff_missing=("ff", lambda s: s.isna().sum())).to_string())
