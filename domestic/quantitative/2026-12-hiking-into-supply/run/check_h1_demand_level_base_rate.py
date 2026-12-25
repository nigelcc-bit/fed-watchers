# POST-HOC desk check (25 Dec 2026). Not pre-registered; decides no pre-registered test. Written by the research desk after the results were known,
# copied here unchanged below this header. Results: outputs/posthoc_h1_demand_level_base_rate.json
"""Desk recheck of fed-watchers hiking-into-supply H1 (descriptive: demand-driven core PCE is at or above its on-target level).
Read-only. Usage: python check_h1_demand_level_base_rate.py <repo_path> <out_json>
A description has no p-value, so the fitting checks are: (1) reproduce, (2) how often the reading rule returns each answer in
history (can it say anything else?), (3) what it says in months the study's own data calls supply-heavy, (4) like-for-like against
supply and ambiguous, (5) sensitivity to the band definition."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

REPO = Path(sys.argv[1]); OUTF = Path(sys.argv[2])
M = pd.read_csv(REPO / "domestic/quantitative/2026-12-hiking-into-supply/outputs/sf_fed_core_monthly.csv")
M["date"] = pd.PeriodIndex(M["date"], freq="M"); M = M.set_index("date")
out = {}
last = M.iloc[-1]; out["latest"] = dict(month=str(M.index[-1]), D=float(last.D), S=float(last.S), A=float(last.A), T=float(last["T"]), s=float(last.s),
                                        sum_check=float(last.D + last.S + last.A - last["T"]))


def band_stats(M_, lo=1.75, hi=2.25):
    B = M_[(M_["T"] >= lo) & (M_["T"] <= hi)]
    return B, dict(n=len(B), first=str(B.index[0]) if len(B) else None, last=str(B.index[-1]) if len(B) else None,
                   D_mean=float(B.D.mean()), D_p10=float(B.D.quantile(.10)), D_p90=float(B.D.quantile(.90)), D_median=float(B.D.median()),
                   S_mean=float(B.S.mean()), A_mean=float(B.A.mean()), T_mean=float(B["T"].mean()),
                   D_share_mean=float((B.D / B["T"]).mean()), S_share_mean=float((B.S / B["T"]).mean()), A_share_mean=float((B.A / B["T"]).mean()))


B, bs = band_stats(M); out["1_reproduce"] = dict(band=bs, study_reported=dict(D_mean=0.62, n=123, p10=0.25, p90=0.93),
                                                 pct_D_1969=float((M.D <= last.D).mean() * 100), pct_D_1994=float((M.loc["1994-01":].D <= last.D).mean() * 100),
                                                 pct_s_1969=float((M.s <= last.s).mean() * 100), pct_s_1994=float((M.loc["1994-01":].s <= last.s).mean() * 100),
                                                 pct_s_in_band_months=float((B.s <= last.s).mean() * 100),
                                                 band_months_by_decade={str(k): int(v) for k, v in B.groupby((B.index.year // 10) * 10).size().items()})
tm = bs["D_mean"]
# (2) the reading rule applied to every month
up3 = (M.D.diff() > 0) & (M.D.diff().shift(1) > 0) & (M.D.diff().shift(2) > 0)
ge = M.D >= tm
d3 = M.D - M.D.shift(3)
read_b = ge | up3; read_a = (~read_b) & (M.D < tm) & (d3 < 0); mixed = ~(read_b | read_a)
V = M.iloc[3:]
def shares(mask):
    Z = V[mask.reindex(V.index).fillna(False).values] if mask is not None else V
    n = len(Z)
    return dict(n=n, b_persistent_demand=float(read_b.reindex(Z.index).mean()), a_supply_fading=float(read_a.reindex(Z.index).mean()), mixed=float(mixed.reindex(Z.index).mean()),
                trigger_level_only=float(ge.reindex(Z.index).mean()), trigger_up3_only=float(up3.reindex(Z.index).mean()))
out["2_rule_in_history"] = dict(all_months=shares(None), since_1994=shares(pd.Series(V.index >= pd.Period("1994-01"), index=V.index)),
                                core_3pct_or_more=shares(V["T"] >= 3.0), core_2p75_or_more=shares(V["T"] >= 2.75),
                                core_3pct_or_more_since_1994=shares((V["T"] >= 3.0) & (V.index >= pd.Period("1994-01"))),
                                core_on_target_band=shares((V["T"] >= 1.75) & (V["T"] <= 2.25)), core_below_1p75=shares(V["T"] < 1.75))
# (3) months the study's own data calls supply-heavy
q75 = M.s.quantile(.75); med = M.s.median()
out["3_supply_heavy_months"] = dict(s_median=float(med), s_q75=float(q75), top_quartile_supply_share=shares(V.s >= q75), above_median_supply_share=shares(V.s > med),
                                    top_quartile_and_core_3pct=shares((V.s >= q75) & (V["T"] >= 3.0)),
                                    y2021_2022=shares(pd.Series((V.index.year >= 2021) & (V.index.year <= 2022), index=V.index)),
                                    y2021_2022_detail=dict(mean_s=float(M.loc["2021-01":"2022-12"].s.mean()), mean_D=float(M.loc["2021-01":"2022-12"].D.mean()),
                                                           mean_S=float(M.loc["2021-01":"2022-12"].S.mean()), mean_T=float(M.loc["2021-01":"2022-12"]["T"].mean())))
# (4) like for like: every component against its own on-target mean
out["4_like_for_like"] = dict(now_over_on_target=dict(D=float(last.D / bs["D_mean"]), S=float(last.S / bs["S_mean"]), A=float(last.A / bs["A_mean"]), T=float(last["T"] / bs["T_mean"])),
                              excess_pp=dict(D=float(last.D - bs["D_mean"]), S=float(last.S - bs["S_mean"]), A=float(last.A - bs["A_mean"]), T=float(last["T"] - bs["T_mean"])),
                              share_of_core_now=dict(D=float(last.D / last["T"]), S=float(last.S / last["T"]), A=float(last.A / last["T"])),
                              share_of_core_on_target=dict(D=bs["D_share_mean"], S=bs["S_share_mean"], A=bs["A_share_mean"]),
                              D_if_core_scaled_to_on_target=float(last.D * bs["T_mean"] / last["T"]))
ex = out["4_like_for_like"]["excess_pp"]; out["4_like_for_like"]["share_of_excess"] = {k: ex[k] / ex["T"] for k in ("D", "S", "A")}
# is D's share of core unusual? percentile of D/T
ds = M.D / M["T"]; out["4_like_for_like"]["pct_D_share_1969"] = float((ds <= ds.iloc[-1]).mean() * 100); out["4_like_for_like"]["pct_D_share_1994"] = float((ds.loc["1994-01":] <= ds.iloc[-1]).mean() * 100)
out["4_like_for_like"]["pct_D_share_in_band_months"] = float(((B.D / B["T"]) <= ds.iloc[-1]).mean() * 100)
# (5) sensitivity of the on-target level
sens = {}
for nm, lo, hi, start in [("prereg 1.75-2.25, 1969+", 1.75, 2.25, None), ("1.5-2.5, 1969+", 1.5, 2.5, None), ("1.9-2.1, 1969+", 1.9, 2.1, None), ("1.75-2.25, 1994+", 1.75, 2.25, "1994-01"),
                          ("1.75-2.25, 2012+ (formal 2% target)", 1.75, 2.25, "2012-01"), ("1.5-2.5, 2012+", 1.5, 2.5, "2012-01")]:
    M_ = M if start is None else M.loc[start:]; B_, b_ = band_stats(M_, lo, hi)
    sens[nm] = dict(n=b_["n"], D_mean=b_["D_mean"], D_median=b_["D_median"], D_p90=b_["D_p90"], latest_D_at_or_above_mean=bool(last.D >= b_["D_mean"]), latest_D_above_p90=bool(last.D > b_["D_p90"]),
                    latest_over_mean=float(last.D / b_["D_mean"]))
out["5_band_sensitivity"] = sens
# rounding: published contributions are 2 decimals; path of D in the last 5 months
out["6_path"] = {str(k): float(v) for k, v in M.D.iloc[-6:].items()}
out["6_path_note"] = dict(sep_to_oct_change=float(M.D.iloc[-1] - M.D.iloc[-2]), rounding_step=0.01)
OUTF.write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
