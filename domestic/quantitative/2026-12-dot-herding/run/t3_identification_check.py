"""Can T3 tell a pull toward the median from plain mean reversion? No.

T3 regresses each participant's revision on (target - own previous dot) with a fixed effect per
transition. The previous median is one number per transition, so the fixed effect absorbs it and the
slope is the coefficient on minus the own previous dot, whatever the target is. This script shows it by
swapping the target, explains the placebo gap, and re-ranks BH without the T3 tests.

Adapted from the research desk's check (24 Dec 2026). Reads data/ and outputs/tests.csv; writes
outputs/t3_identification_check.json. Not a hypothesis test: nothing here enters the BH family.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests

ST = Path(__file__).resolve().parents[1]; D = ST / "data"; O = ST / "outputs"
ind = pd.read_csv(D / "sep_individual.csv", dtype={"year": str, "meeting": str})
keys = pd.read_csv(D / "sep_keys.csv", dtype={"meeting": str})
ind = ind.merge(keys[["meeting", "participant", "person"]], on=["meeting", "participant"], how="left")
meetings = sorted(ind.meeting.unique())


def proj(meeting, year):
    return ind[(ind.meeting == meeting) & (ind.year == year)].set_index("person")


zlb = {m: float((proj(m, str(int(m[:4]) + 1)).ff <= 0.13 + 1e-9).mean()) >= 0.5 for m in meetings}
rows = []
for a, c in zip(meetings[:-1], meetings[1:]):  # same transitions as run/analysis.py
    y = str(int(a[:4]) + 1); A, C, LA, LC = proj(a, y), proj(c, y), proj(a, "LR").ff, proj(c, "LR").ff
    for p in sorted(set(A.index) & set(C.index)):
        rows.append(dict(trans=f"{a}-{c}", prev=a, person=p, d_dot=C.ff[p] - A.ff[p], d_core=C.core[p] - A.core[p],
                         d_u=C.u[p] - A.u[p], d_lrff=LC.get(p, np.nan) - LA.get(p, np.nan), median=float(A.ff.median()),
                         own=A.ff[p], zlb=zlb[a] or zlb[c]))
T3 = pd.DataFrame(rows).dropna().reset_index(drop=True)


def slope(z, target):
    X = pd.get_dummies(z.trans, drop_first=True, dtype=float)
    X[["d_core", "d_u", "d_lrff"]] = z[["d_core", "d_u", "d_lrff"]]
    X["g"] = np.asarray(target, dtype=float) - z.own.values
    return float(sm.OLS(z.d_dot.values, sm.add_constant(X)).fit().params["g"])


rng = np.random.default_rng(0)
rand = {m: rng.normal(0, 5) for m in T3.prev.unique()}
out = {"targets": {}}
for name, z in (("T3a_all", T3), ("T3c_no_zero_bound", T3[~T3.zlb])):
    out["targets"][name] = dict(
        n=len(z), previous_median=slope(z, z["median"]), zero=slope(z, np.zeros(len(z))),
        one_hundred=slope(z, np.full(len(z), 100.0)), random_number_per_meeting=slope(z, z.prev.map(rand)))

# Placebo: a random peer's dot is the meeting mean plus noise. Noise in the regressor shrinks the slope.
g = out["targets"]["T3a_all"]["previous_median"]
fake = [slope(T3, T3["median"] + rng.normal(0, 1, len(T3)) * T3.groupby("trans").own.transform("std").values) for _ in range(200)]
out["placebo"] = dict(
    study_mean=float(pd.read_csv(O / "t3_placebo.csv").g_placebo.mean()),
    median_plus_pure_noise_mean=float(np.mean(fake)), draws=len(fake), g_halved=g / 2,
    note="noise with the same spread as one peer's dot, added to the median, gives the placebo's slope")

# Overall verdict: BH re-ranked on the 13 tests left after T3a, T3b and T3c are withdrawn.
t = pd.read_csv(O / "tests.csv"); fam = t[(t.family == "BH16") & ~t.test_id.isin(["T3a", "T3b", "T3c"])]
bh = dict(zip(fam.test_id, multipletests(fam.p, alpha=0.10, method="fdr_bh")[1]))
out["bh_without_t3"] = dict(n_tests=len(fam), smallest_bh_p=float(min(bh.values())), T1a=float(bh["T1a"]),
                            T1b=float(bh["T1b"]), T1h=float(bh["T1h"]), n_reject=int(sum(v < 0.10 for v in bh.values())))
json.dump(out, open(O / "t3_identification_check.json", "w"), indent=1)
print(json.dumps(out, indent=1))
