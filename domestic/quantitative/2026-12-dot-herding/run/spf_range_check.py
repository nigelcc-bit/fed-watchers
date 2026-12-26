"""POST-HOC (25 Dec 2026). H3 says private forecasters show the same squeeze as the Fed. T4a killed it on a rank. What does the range rule out?
"The same squeeze" is each measure's own 2012-2025 median times 0.749, the 2026 Fed ratio over its 2012-2025 median. The mark was chosen after the
result was known. The 90% range resamples the 2026 forecasters. The standard deviation leans on a few far-out forecasts, so four measures that
lean on them less are shown beside it. Reads data/raw/spf and outputs/t4_spf.csv. Writes outputs/posthoc_h3_range.json (about 10 seconds)."""
import json, warnings
from pathlib import Path
import numpy as np, pandas as pd
warnings.filterwarnings("ignore", message="Cannot parse header or footer"); S = Path(__file__).resolve().parents[1]
q = lambda f: pd.read_excel(S / f"data/raw/spf/{f}.xlsx"); s = q("Individual_TBILL").merge(q("Individual_COREPCE"), on=["YEAR", "QUARTER", "ID"], suffixes=("", "_c"))
s = s[(s.QUARTER == 4) & s.YEAR.between(2012, 2026)][["YEAR", "TBILL6", "COREPCEB"]].apply(pd.to_numeric, errors="coerce").dropna()
t = pd.read_csv(S / "outputs/t4_spf.csv"); fed = float(t[t.YEAR == 2026].ratio_fomc.iloc[0] / t[t.YEAR < 2026].ratio_fomc.median())
M = {"standard deviation (as tested)": lambda a: a.std(0, ddof=1), "mean distance from the median": lambda a: np.abs(a - np.median(a, 0)).mean(0), "standard deviation, two highest and two lowest dropped": lambda a: np.sort(a, 0)[2:-2].std(0, ddof=1),
     "interquartile range": lambda a: np.subtract(*np.percentile(a, [75, 25], axis=0)), "median distance from the median": lambda a: np.median(np.abs(a - np.median(a, 0)), 0)}
def ratio(f, a): v = f(a); return v[0] / v[1] if v[1] > 0 else np.nan
G = {y: d[["TBILL6", "COREPCEB"]].values for y, d in s.groupby("YEAR")}; a = G[2026]; out = dict(fed_squeeze=fed, forecasters_2026=len(a))
for nm, f in M.items():
    rng = np.random.default_rng(7); B = [ratio(f, a[rng.integers(0, len(a), len(a))]) for _ in range(5000)]; med = float(np.median([ratio(f, G[y]) for y in G if y < 2026])); lo, hi = np.nanquantile(B, [.05, .95])
    out[nm] = dict(ratio_2026=float(ratio(f, a)), range90=[float(lo), float(hi)], median_2012_2025=med, same_squeeze=med * fed, ruled_out=bool(lo > med * fed))
(S / "outputs/posthoc_h3_range.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
