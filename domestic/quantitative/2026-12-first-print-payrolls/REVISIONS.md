# Revisions: how much is a first payroll print worth

Follows the repo rule in [`docs/REVISIONS.md`](../../../docs/REVISIONS.md).
- `PREREGISTRATION.md` and every file under `versions/` are frozen.
- `RESULT.md` is always the current version.

## Versions

| Version | Date | Who challenged | What was challenged | What changed | Verdict before -> after | Deviation from pre-registration |
|---|---|---|---|---|---|---|
| v1 | 2026-12-06 | n/a (first issue) | n/a | First issue; P1 to P4 blocked | n/a -> P5 WEAK, P6 INCONCLUSIVE, P7 WEAK | Listed in `RESULT.md`, "Deviations" |
| v2 | 2026-12-25 | Research desk check (Claude checking Claude's work), relayed by Nigel; for Cora to review | The fat-tail fit's p-values were too small (see hike-and-equities v3) | Reproduced first. P5 tail-audit lines: payrolls at t+3 goes from p 0.018 to 0.090, so it no longer crosses 0.05; three other p-values updated. 4 ledger rows added. No published output file changed | P5: WEAK -> WEAK. All others: unchanged | Post-hoc random-sign p-values. No smallest effect that matters was needed, because no verdict was judged against one |

## Not edited

- `outputs/p5_p7_results.json` keeps the old t-fit p-values and tail labels. P5's rule only asks that the t+3 payrolls label is not KILLED, which is still true.
