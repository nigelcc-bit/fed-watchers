"""Build point-in-time inputs for 2026-12-data-lost-its-grip. No outcome statistics are computed here.

Writes (committed, no licensed columns):
  data/daily_panel.csv   one row per business day 2008-01..2026-12-11: d2y, d10y, vol-scaled d2y, z per indicator
                         (0 when not released), release flags, ZLB flag, POST flags (21/42/63d), cycle labels, speech flag
  data/release_z.csv     one row per release: date, indicator, z (trailing-36, signed hawkish), pack z check
  data/commitment_events.csv
  data/live_test_sd.csv  trailing-36 sd of the surprise for the four live-test series, in native units
  outputs/build_log.json counts (placeholders dropped, ZLB days, missing yields, z check)
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

ROOT = Path(__file__).resolve().parents[4]; ST = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "domestic/quantitative/2026-12-hike-and-equities/run"))
from common import fred  # noqa: E402
D = ST / "data"; O = ST / "outputs"; D.mkdir(exist_ok=True); O.mkdir(exist_ok=True)
LOG = {}
PRIMARY = ["Core_CPI_MoM", "Nonfarm_Payrolls", "Unemployment_Rate", "Core_Retail_Sales_MoM", "Core_PPI_MoM", "ISM_Manufacturing_PMI"]
HEADLINE = ["CPI_MoM", "Retail_Sales_MoM", "PPI_MoM"]
INDS = PRIMARY + HEADLINE
START, END = pd.Timestamp("2008-03-01"), pd.Timestamp("2026-12-10")

# ---- surprises ----
L = pd.read_csv(ROOT / "data/raw/factset_consensus_ice_crwv/2_consensus_vs_actual/ALL_consensus_vs_actual_long.csv")
L["dt"] = pd.to_datetime(L["release_datetime_ET"])
ph = (L["dt"].dt.day == 1) & L["dt"].dt.strftime("%H:%M").isin(["04:00", "05:00"])
LOG["placeholder_rows_all"] = int(ph.sum())
LOG["placeholder_rows_in_sample_with_consensus"] = int((ph & L["consensus"].notna() & L["actual"].notna() & L["dt"].between(START, END + pd.Timedelta(days=1)) & L.indicator.isin(INDS)).sum())
LOG["placeholder_by_indicator"] = L[ph].indicator.value_counts().to_dict()
L = L[~ph & L.indicator.isin(INDS)].copy()
L["surprise_c"] = L["actual"] - L["consensus"]
LOG["surprise_col_matches_actual_minus_consensus"] = bool(np.allclose(L["surprise_c"].dropna(), L.loc[L["surprise_c"].notna(), "surprise"].astype(float), atol=1e-9, equal_nan=True))
rows, live_sd = [], []
for ind, g in L.sort_values("dt").groupby("indicator"):
    g = g[g["surprise_c"].notna()].copy()
    s = g["surprise_c"].values
    sd = np.full(len(s), np.nan)
    for i in range(len(s)):
        prev = s[max(0, i - 36):i]
        if len(prev) >= 24: sd[i] = np.std(prev, ddof=1)
    g["sd_trail36"] = sd; g["z"] = g["surprise_c"] / g["sd_trail36"]
    if ind == "Unemployment_Rate": g["z"] = -g["z"]
    pz = g["surprise_z_rolling36"] * (-1 if ind == "Unemployment_Rate" else 1)
    ok = g["z"].notna() & pz.notna()
    rows.append(g)
    LOG.setdefault("pack_rolling36_check", {})[ind] = dict(n=int(ok.sum()), max_abs_diff=float((g.loc[ok, "z"] - pz[ok]).abs().max()) if ok.any() else None)
    last = s[-36:]
    live_sd.append(dict(indicator=ind, sd_trail36_for_next_release=float(np.std(last, ddof=1)), n_prev=len(last), last_release=str(g["dt"].iloc[-1].date())))
R = pd.concat(rows)
R = R[R["dt"].between(START, END + pd.Timedelta(hours=23)) & R["z"].notna()]
R["date"] = R["dt"].dt.normalize()
R[["date", "indicator", "z"]].assign(pack_z_rolling36_signed=np.where(R.indicator == "Unemployment_Rate", -R["surprise_z_rolling36"], R["surprise_z_rolling36"])).to_csv(D / "release_z.csv", index=False)
pd.DataFrame(live_sd).to_csv(D / "live_test_sd.csv", index=False)
LOG["releases_by_indicator"] = R.indicator.value_counts().to_dict()

# ---- yields ----
y2 = fred("DGS2", refresh=True).dropna(); y10 = fred("DGS10", refresh=True).dropna()
LOG["dgs2_last"] = str(y2.index[-1].date()); LOG["dgs2_source"] = "FRED fredgraph.csv, refreshed at build"
bd = y2.index[(y2.index >= "2007-06-01")]
P = pd.DataFrame(index=bd); P.index.name = "date"
P["d2y"] = (y2.diff() * 100).reindex(bd); P["d10y"] = (y10.diff() * 100).reindex(bd)
P["sd60_prior"] = P["d2y"].rolling(60, min_periods=40).std().shift(1)
P["d2y_vs"] = P["d2y"] / P["sd60_prior"]
P = P[P.index >= "2008-01-01"]
# releases onto days; a release on a day with no DGS2 is dropped (logged)
Zw = R.pivot_table(index="date", columns="indicator", values="z", aggfunc="sum")
miss = Zw.index.difference(P.index); LOG["release_days_without_dgs2"] = [str(d.date()) for d in miss]
for ind in INDS:
    P[f"z_{ind}"] = Zw[ind].reindex(P.index).fillna(0.0) if ind in Zw else 0.0
    P[f"r_{ind}"] = Zw[ind].reindex(P.index).notna().astype(int) if ind in Zw else 0
P["primary_day"] = (P[[f"r_{i}" for i in PRIMARY]].sum(axis=1) > 0).astype(int)

# ---- ZLB ----
tg = pd.concat([fred("DFEDTAR")[:"2008-12-15"], fred("DFEDTARU", refresh=True)["2008-12-16":]]).dropna()
P["target_upper"] = tg.reindex(P.index, method="ffill")
P["zlb"] = (P["target_upper"] <= 0.25).astype(int)

# ---- commitment events ----
pan = pd.read_parquet(ROOT / "data/processed/hikeeq_fomc_event_panel.parquet"); pan["date"] = pd.to_datetime(pan["date"])
fomc = sorted(set(pan["date"]) | {pd.Timestamp("2026-12-09")})
dt_ = tg.diff(); hk = dt_[(dt_ > 0) & (dt_.index >= "2007-01-01") & (dt_.index <= END)].index
ev = []
for d in hk:
    near = [f for f in fomc if pd.Timedelta(0) <= d - f <= pd.Timedelta(days=1)]
    ev.append(dict(date=(near[-1] if near else d), type="hike", target_change_date=d))
hw = pd.read_csv(ROOT / "domestic/quantitative/2026-12-hiking-into-supply/outputs/h4_events_hawk.csv", parse_dates=["date"])
for d in hw["date"]: ev.append(dict(date=d, type="hawkish_day", target_change_date=pd.NaT))
d9 = float((y2.get(pd.Timestamp("2026-12-09")) - y2[:"2026-12-08"].iloc[-1]) * 100)
LOG["dec9_d2y_bp"] = d9
if d9 >= 5: ev.append(dict(date=pd.Timestamp("2026-12-09"), type="hawkish_day", target_change_date=pd.NaT))
E = pd.DataFrame(ev).sort_values("date")
def cyc(d):
    if pd.Timestamp("2015-12-01") <= d <= pd.Timestamp("2019-01-31"): return "2015-18"
    if pd.Timestamp("2022-03-01") <= d <= pd.Timestamp("2023-08-31"): return "2022-23"
    if pd.Timestamp("2026-01-01") <= d <= pd.Timestamp("2026-12-31"): return "2026"
    return f"hawk-{d.year}"
E["cycle"] = E["date"].map(cyc)
E.to_csv(D / "commitment_events.csv", index=False)
evd = E.drop_duplicates("date").set_index("date")["cycle"]
for w in (21, 42, 63):
    post, lab = [], []
    for d in P.index:
        prior = evd[(evd.index < d) & (evd.index >= d - pd.Timedelta(days=w))]
        post.append(int(len(prior) > 0)); lab.append(prior.iloc[-1] if len(prior) else "")
    P[f"post{w}"] = post; P[f"cycle{w}"] = lab

# ---- speeches (Board members: Chair, Vice Chair(s), Governors) ----
sp = []
for f in ["ne-speeches", "ne-testimony"]:
    js = json.loads((ROOT / f"data/raw/fed_speeches/{f}.json").read_bytes().decode("utf-8-sig"))
    for x in js:
        if "d" in x: sp.append((x["d"], x["s"], f))
S = pd.DataFrame(sp, columns=["d", "speaker", "kind"]); S["ts"] = pd.to_datetime(S["d"], format="mixed", errors="coerce")
S = S[S["speaker"].str.match(r"^(Chair|Chairman|Vice Chair|Vice Chairman|Governor)\b")]
# a speech at or after 16:00 ET counts on the next business day (after the yield close)
def to_bd(ts):
    d = ts.normalize()
    if ts.hour >= 16: d = d + pd.Timedelta(days=1)
    nxt = P.index[P.index >= d]
    return nxt[0] if len(nxt) else pd.NaT
S["bd"] = S["ts"].map(to_bd)
P["speech"] = P.index.isin(set(S["bd"].dropna())).astype(int)
LOG["speech_events"] = int(len(S)); LOG["speech_days_in_panel"] = int(P["speech"].sum())

LOG["panel_days"] = len(P); LOG["primary_days"] = int(P.primary_day.sum())
LOG["primary_days_zlb_excluded"] = int((P.primary_day.astype(bool) & (P.zlb == 1)).sum())
LOG["primary_days_nonzlb"] = int((P.primary_day.astype(bool) & (P.zlb == 0)).sum())
nz = P[(P.primary_day == 1) & (P.zlb == 0)]
LOG["post42_primary_days_by_cycle"] = nz[nz.post42 == 1]["cycle42"].value_counts().to_dict()
LOG["post21_primary_days"] = int(nz.post21.sum()); LOG["post42_primary_days"] = int(nz.post42.sum()); LOG["post63_primary_days"] = int(nz.post63.sum())
LOG["commitment_events"] = E.groupby("type").size().to_dict()
P.drop(columns=["sd60_prior"]).to_csv(D / "daily_panel.csv")
json.dump(LOG, open(O / "build_log.json", "w"), indent=1, default=str)
print(json.dumps(LOG, indent=1, default=str))
