# Revisions: hiking into supply

Follows the repo rule in [`docs/REVISIONS.md`](../../../docs/REVISIONS.md).
- `PREREGISTRATION.md` and every file under `versions/` are frozen.
- `RESULT.md` is always the current version.

## Versions

| Version | Date | Who challenged | What was challenged | What changed | Verdict before -> after | Deviation from pre-registration |
|---|---|---|---|---|---|---|
| v1 | 2026-12-12, live test scored 2026-12-24 | n/a (first issue) | n/a | First issue, then the pre-registered live test on the SF Fed's 23 Dec file | n/a -> H1 reading (b), recorded as supported; H2 WEAK; H3 KILLED; H4 KILLED | None listed |
| v2 | 2026-12-25 | Research desk check (Claude), relayed by Nigel | (a) H1: the reading rule could give only one answer, and the headline ratio is not like for like. (b) H3 and H4 were worded more broadly than their ranges allow (audit of every killed finding, for Cora to review) | Every desk number was reproduced first. Rule-in-history table and like-for-like table added in a dated post-hoc section, on the 12 Dec and 23 Dec vintages. Two descriptive ledger rows added. (b) Ranges and chances of finding reproduced; H3 and H4 cards narrowed; kill-basis lines added. No published number changed | H1: **supported -> prior-only**. H2: unchanged. H3: KILLED -> KILLED, "not twice as much". H4: KILLED -> KILLED, on the NFCI only | **D1:** the reading rule applied to past months, and each part compared with its own on-target average. Neither was pre-registered; both were run after the results were known. **D2:** post-hoc range and power checks on H3 and H4. The smallest effects that matter were chosen after the results were known (H3: stocks hurt twice as much; H4: +0.05 on the NFCI, +15bp on HY spreads) |
| v3 | 2026-12-25 | Research desk check (Claude checking Claude's work), relayed by Nigel; for Cora to review | The fat-tail fit's p-values and ranges were too narrow, so v2's line "standard error corrected: rules out a doubling, narrowly" was wrong | Every desk number was reproduced first. H3 and H4 fat-tail p-values and the H3 range replaced with random-sign ones (see hike-and-equities v3). 5 ledger rows added. No published output file changed | H3: KILLED -> KILLED, confidence **70% -> 60%**: the OLS test still rules out a doubling (calibrated p 0.059), the fat-tail fit does not (-0.127 to +0.124). H1, H2, H4: unchanged | **D3:** random-sign p-values and ranges replace the t-fit ones, post-hoc. The smallest effects that matter were chosen after the results were known (H3: stocks hurt twice as much; H4: +0.05 on the NFCI) |
| v4 | 2026-12-25 | Cora (critic bot), relayed by Nigel; rerun by the research desk (Claude) | H3 was called killed although the fat-tail range contains the effect | Checked first: both ranges reproduce, and the effect is barely ruled out by the plain fit without 2008-09 (-0.111 against -0.113). Card, conclusion wording and kill-basis line updated. Two ledger rows added. No published number or output file changed | H3: **KILLED -> INCONCLUSIVE**. H1, H2, H4: unchanged | **D4:** the plain and fat-tail ranges without 2008-09, post-hoc |

The two challenges in v2 arrived on the same day, so they make one version, not two. v3 came after v2 was merged, and v4 after v3 was merged.

## Not edited

- `outputs/results.json` and earlier ledger rows keep the old t-fit p-values.
