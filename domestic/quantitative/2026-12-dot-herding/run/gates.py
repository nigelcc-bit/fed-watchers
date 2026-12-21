"""Data gates G1 (participant linkage) and G2 (coverage) from the parsed compilations. No outcome statistic.
G1 test: for consecutive SEPs, the share of participant numbers k whose longer-run (fed funds, unemployment, GDP)
triple is identical at t-1 and t, against the same share under random relabelling (1,000 permutations, seed 7).
Longer-run values are sticky for a given person; if numbers followed people, the identity share would far exceed
the permutation share."""
import json
from pathlib import Path
import numpy as np, pandas as pd
ST = Path(__file__).resolve().parents[1]
d = pd.read_csv(ST / "data/sep_individual.csv", dtype={"year": str})
lr = d[d.year == "LR"].set_index(["meeting", "participant"])[["ff", "u", "gdp"]]
ms = sorted(d.meeting.unique()); rng = np.random.default_rng(7); rows = []
for a, b in zip(ms[:-1], ms[1:]):
    A, B = lr.loc[a], lr.loc[b]
    common = sorted(set(A.index) & set(B.index))
    key = lambda X, ks: [tuple(X.loc[k].round(2)) for k in ks]
    ka, kb = key(A, common), key(B, common)
    ident = np.mean([x == y for x, y in zip(ka, kb)])
    perm = np.mean([np.mean([x == y for x, y in zip(ka, [kb[i] for i in rng.permutation(len(kb))])]) for _ in range(1000)])
    rows.append(dict(prev=a, curr=b, n_common=len(common), identity_match=round(ident, 3), permutation_match=round(perm, 3)))
G1 = pd.DataFrame(rows); G1.to_csv(ST / "data/gate_g1_linkage.csv", index=False)
cov = d.groupby("meeting").agg(participants=("participant", "nunique"), years=("year", lambda s: ",".join(sorted(set(s)))),
                               lr_ff_missing=("ff", lambda s: int(s[d.loc[s.index, "year"] == "LR"].isna().sum())),
                               lr_u_missing=("u", lambda s: int(s[d.loc[s.index, "year"] == "LR"].isna().sum())))
cov.to_csv(ST / "data/gate_g2_coverage.csv")
print(G1.to_string(index=False)); print(G1[["identity_match", "permutation_match"]].mean().round(3).to_dict())
print(cov.to_string())
