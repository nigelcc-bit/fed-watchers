Version: v2, 2026-12-25

# Result: How much is a first payroll print worth? (INTERIM)

Run 2026-12-06. Pre-registration: `PREREGISTRATION.md` (commit b02ebcb, made before any outcome was computed).

**What v2 changes** (v1 is frozen at [versions/v1/RESULT.md](versions/v1/RESULT.md); reasons in [REVISIONS.md](REVISIONS.md)): one line in P5. At t+3 the fat-tail p for payrolls no longer crosses 0.05. P5 stays WEAK and no verdict changes.

**Status: interim.**

- **P5, P6 and P7 are run** from FRED and the hike-and-equities consensus pack.
- **P1-P4 are blocked.** The user pack `payroll_revisions_q5_pack.zip` (CES revisions, birth-death, collection rates, Philly vintages, Dallas Fed file) was not among the session uploads on 6 Dec, and no copy exists anywhere in the container. P1-P4 are not computed and no number for them comes from memory.
- **Partly interim.** P6 uses current-vintage PAYEMS instead of the 3rd estimate (a declared substitute). The Benjamini-Hochberg adjustment covers only the 5 tests run so far.

## Verdicts at a glance

| | Claim | Verdict | Confidence | Decisive number |
|---|---|---|---|---|
| P1 | Revisions worse and biased down now | **BLOCKED (INCONCLUSIVE)** | n/a | pack missing |
| P2 | Negative first prints get revised up | **BLOCKED (INCONCLUSIVE)** | n/a | pack missing |
| P3 | Birth-death manufactures negatives | **BLOCKED (INCONCLUSIVE)** | n/a | pack missing |
| P4 | First print is the weaker slack signal | **BLOCKED (INCONCLUSIVE)** | n/a | Philly vintages missing |
| P5 | Markets discount the first print | **WEAK** | 55% | fade ratio **0.86** vs **1.17**, bootstrap P = **0.19** |
| P6 | Breakeven near zero | **INCONCLUSIVE** (interim) | 60% | **-23k**, 90% range **-265k to +196k** |
| P7 | Exits, not hiring | **WEAK** | 60% | reversal **25%** vs **22%**, P = **0.68** |

No hypothesis is KILLED. None of the 5 tests survives BH at q = 0.10 (all adjusted p >= **0.39**).

---

## P1 Revisions are worse and biased down now

```
VERDICT: INCONCLUSIVE (blocked) | confidence n/a
Claim: The 2023-26 mean 3rd-minus-1st revision is negative and differs from 2004-19; revisions are autocorrelated; lower collection rates go with larger revisions.
Method: tail-audit (OLS-HAC vs Student-t EM) on revision regressions
Data: pack folders 1 and 3 (not available) | Trials counted: 0
```

- **Conclusion:** not run. The BLS reproduction gate (means 7 / 0 / 7, mean absolute 33 / 34 / 51) cannot be checked without the pack.
- **Would change if:** the pack is re-attached; the script then runs as pre-registered.
- **Rival explanation:** n/a.
- **Next:** re-attach `payroll_revisions_q5_pack.zip`.

## P2 Negative first prints get revised up

```
VERDICT: INCONCLUSIVE (blocked) | confidence n/a
Claim: Among first prints <= 0 outside recessions, P(3rd > 1st) exceeds the unconditional rate.
Method: small-sample-truth (Beta(1,1), Monte Carlo P(A > B))
Data: pack folder 1 (not available) | Trials counted: 0
```

- **Conclusion:** not run. The second test (first prints >= 1 sd below consensus, 2008+) also needs the pack's 3rd estimates.
- **Would change if:** the pack is re-attached.
- **Next:** as P1.

## P3 Birth-death manufactures negatives

```
VERDICT: INCONCLUSIVE (blocked) | confidence n/a
Claim: In negative-print months, NSA birth-death is itself negative or unusually low.
Method: small-sample-truth on NSA first print vs NSA birth-death
Data: pack folders 1 and 2 (not available) | Trials counted: 0
```

- **Conclusion:** not run.
- **Prior evidence quoted in the prompt** (not yet read from the pack) points the other way: in 2025, cumulative birth-death was **+1,102k*** against a **-861k*** benchmark revision. That means the model over-forecast jobs rather than manufacturing negatives.
- **Next:** as P1.

## P4 The first print is the weaker slack signal

```
VERDICT: INCONCLUSIVE (blocked) | confidence n/a
Claim: For the 6-month-ahead UNRATE change, household employment, UNRATE or claims beat the first payroll print out of sample.
Method: indicator-lead-test (point-in-time, expanding window from 2000, Diebold-Mariano, Holm)
Data: Philly RTDSM vintages (pack folder 4, not available) | Trials counted: 0
```

- **Conclusion:** not run. Point-in-time first prints are the binding input.
- **Not used as a stand-in:** ALFRED. Earlier in this project ALFRED was unreachable from this environment.
- **Next:** as P1.

## P5 Markets discount the first print

```
VERDICT: WEAK | confidence 55%
Claim: The 2y yield's response to the payroll surprise shrinks from release day to t+3 by more than its response to the unemployment surprise.
Method: tail-audit (joint OLS-HAC vs Student-t EM), event-resample bootstrap of the fade ratios
Data: FRED DGS2; Investing.com consensus (hike-and-equities pack); 207 jobs reports 2009-08-07 to 2026-11-06; run 2026-12-06 | Trials counted: 1
```

| Window | b payroll (bp per sd) | p | b unemployment | p |
|---|---|---|---|---|
| [t] | **+0.73** | 0.013 | +0.76 | 0.079 |
| [t, t+1] | +0.61 | 0.057 | +0.62 | 0.198 |
| [t, t+3] | +0.63 | 0.093 | +0.89 | 0.120 |

- **Fade ratio (t+3 / t):**
  - payrolls **0.86** (90% bootstrap 0.25 to 1.42);
  - unemployment **1.17** (90% bootstrap -1.56 to 3.37).
- **Bootstrap:** P(payroll ratio >= unemployment ratio) = **0.19**.
- **Why WEAK:** the payroll effect fades a little more than the unemployment effect, but by less than the pre-registered 25% and not reliably.
- **Tail-audit:**
  - Fat tails are strong: nu about 2.1-2.3, LR 48-120 against a critical value of 2.71.
  - Release day, payrolls: HOLDS (t-fit +0.79, p 0.007).
  - t+3, payrolls: no effect found in either fit at 5% (t-fit +0.55, p **0.090**). v1 said WEAK because its p was 0.018, but that p-value was too small (v2).
  - Unemployment (v2): p 0.043 on release day (was 0.0007) and 0.085 at t+3 (was 0.008).
  - v2 p-values come from the random-sign test described in `../2026-12-hike-and-equities/RESULT.md`, last section.
  - Under the t-fit the fade ratios are about 0.70 (payrolls) vs 0.99 (unemployment), which is closer to "discounted".
- **Caveat on the full sample:**
  - The unemployment coefficient has the wrong sign (+0.76; higher unemployment should lower yields).
  - 2020 drives it: excluding 2020 it is -0.94, and the fade ratios are 0.84 vs 0.55. Unemployment then fades more, the opposite of the claim.
  - The 2009-2015 zero-bound years also compress every coefficient.
- **2023-26 window (46 reports):**
  - payroll coefficient +4.50bp on release day and **+6.36bp by t+3** (ratio **1.41**);
  - unemployment -5.74bp to -4.16bp (ratio 0.72).
  - In the current regime, markets have built on the payroll surprise over three days, not faded it.
- **Conclusion:** no evidence that markets wait for revisions. In the current regime the payroll surprise has, if anything, grown after release day.
- **Would change if:** the 8 Jan 2027* (verify) report shows a large 2y reversal of a payroll surprise by t+3; or adding the 4 Dec event (once DGS2 publishes) moves the 2023-26 ratio below 1.
- **Rival explanation:** what persists may be other news in the following days (ISM, CPI, Fedspeak) rather than belief in the print; three-day windows pick that up.
- **Next:** re-run with a control for other releases inside [t, t+3].

## P6 Breakeven near zero

```
VERDICT: INCONCLUSIVE (interim) | confidence 60%
Claim: The payroll pace that holds unemployment flat is near zero, consistent with the Dallas Fed's -3k (30k at constant participation).
Method: tail-audit (OLS-HAC vs Student-t), rolling 24-month regression, moving-block bootstrap (block 3, 2,000 draws)
Data: FRED UNRATE and current-vintage PAYEMS (substitute for the 3rd estimate), Dec 2024 to Nov 2026, 22 months after excluding Oct-Nov 2025; run 2026-12-06 | Trials counted: 1
```

- **Latest 24-month window:**
  - Breakeven = **-23k/month**.
  - Slope -0.00017pp per thousand jobs, **p = 0.29**.
  - 90% bootstrap interval **-265k to +196k**, with **27%** of draws undefined (slope >= 0).
  - Tail label HOLDS.
- **Why INCONCLUSIVE:** the slope is not significant, and more than 10% of draws are undefined.
- **36-month window:** +304k, p = 0.88, also undefined in 41% of draws.
- **Against Dallas Fed:** the point estimate is close to the Dallas Fed's **-3k***, but the data cannot tell -3k from +150k.
- **November restated:**
  - against our point breakeven, -6k is **+17k** above breakeven;
  - against Dallas Fed -3k it is **-3k**, i.e. about at breakeven;
  - against 30k it is -36k.
  - None of these is a large miss. The **-98k** miss against consensus is mostly a miss against expectations, not against the pace that holds unemployment steady.
- **Would change if:** the pack's 3rd estimates replace current-vintage data; the Feb 2027 benchmark revision (with the January report) changes the 2025-26 payroll path.
- **Rival explanation:** over 24 months monthly UNRATE changes are dominated by household-survey noise (about +/-0.1pp rounding), so any breakeven from this regression is weakly identified whatever the truth.
- **Next:** re-run on the 3rd estimate; add a version on 3-month averages, which cuts noise (a deviation, to be logged).

## P7 Exits, not hiring

```
VERDICT: WEAK | confidence 60%
Claim: UNRATE falls driven by labour-force exits (labour force down, household employment <= +50k) reverse within 6 months more often than other UNRATE falls.
Method: small-sample-truth (Beta(1,1), 200,000 Monte Carlo draws)
Data: FRED UNRATE, CLF16OV, CE16OV, UNEMPLOY, CES0500000003, flows LNS17900000/17100000/17400000; 1948 to May 2026 ex January, Mar 2020-Dec 2021, Oct-Nov 2025; run 2026-12-06 | Trials counted: 3
```

- **November 2026:**
  - unemployed **-200k** = labour force **-178k** minus employment **+22k**;
  - so arithmetically **89%** of the fall is labour-force shrinkage.
- **But the flows do not show an exit wave:**
  - unemployed-to-not-in-labour-force was **1,607k**, below its trailing 12-month average of **1,666k**;
  - unemployed-to-employed was 1,484k.
  - Flows do not reconcile exactly with the stock changes.
- **Reversal (decides):**
  - exit episodes **18 of 74** (posterior 25%, 90% 17-34%) vs other declines **57 of 259** (22%);
  - P(exit > other) = **0.68**;
  - mean 6-month UNRATE change -0.12pp vs -0.16pp.
- **Sensitivity (household employment <= 0):** 15 of 58 vs 60 of 275, P = 0.77; still WEAK.
- **Excluding episodes whose window runs into March 2020** (not pre-registered): P = 0.72.
- **Wages (2006+):**
  - wage growth slowed after only **8 of 21** exit episodes (39%) vs **34 of 58** others (58%);
  - P(exit > other) = 0.06.
  - Exit episodes were followed by firmer wages, which fits the "supply-capped" story better than "demand boom". It is a small sample and not pre-registered as the decider.
- **Conclusion:**
  - History does not say exit-driven falls are fake: they reverse about as often as other falls.
  - Wage growth tends to hold up afterwards.
  - November's flows do not show unusual exits from unemployment.
- **Would change if:** the 8 Jan 2027* report revises November's household data, or shows UNRATE back at 4.1% or higher with the labour force still falling.
- **Rival explanation:** the episode definition is noisy because household employment and labour-force changes have standard errors of several hundred thousand. Many "exit" episodes may be sampling noise, which would pull both groups toward the same reversal rate.
- **Next:** a 3-month-smoothed version, and add the Census population-control breaks as explicit exclusions.

---

## Step 0 carry-over (hike-and-equities)

- **DGS2 for 4 Dec 2026 is not on FRED** at the 6 Dec run. The last observation is 3 Dec at 4.86%.
- **No superseding rows were appended** to `surprise_log.csv`, and the Release log is unchanged. The 6 Dec rows stay as "rerun to fill".
- **JOLTS and ISM:** not appended. The earlier primary-source attempts were blocked (BLS 403, ISM member login) and were not retried.

## Bottom line for 9 Dec

**How much weight should the -6k carry?**

- **Measured against breakeven, -6k is not a weak number.** Dallas Fed's -3k* and our weakly identified -23k both put it near breakeven. The **-98k** miss is a miss against consensus.
- **Markets have not historically waited for revisions** (P5). In the current window the payroll surprise effect grew over three days.
- So the -6k deserves normal weight as a surprise, but not the weight of a "jobs are contracting" signal.
- **Whether first prints are unreliable now** (P1-P3) is untested until the pack arrives.

**Is unemployment now the better slack gauge?**

- **Not established.** The test that answers it (P4) is blocked.
- What we can say:
  - November's unemployment fall was arithmetically mostly labour-force shrinkage;
  - flows do not show an exit wave;
  - historically such falls are about as durable as others, with firmer wages afterwards.
- Treat **4.0%** as real but flattered, and read unemployment alongside participation rather than on its own.

## Deviations

1. **P1-P4 not run:** the pack was missing.
2. **P6 input:** current-vintage PAYEMS used as the declared substitute for the 3rd estimate (allowed by the pre-registration; labelled interim).
3. **P7 extra sensitivity** excluding windows into March 2020: not pre-registered, reported only.
4. **BH** covers 5 tests, not the full P1-P7 family. It will be recomputed when P1-P4 run.
5. **P5 sample** starts 2009-08 rather than 2008, because `surprise_z_rolling36` needs 36 prior surprises in the pack.
6. **P5 fat-tail p-values** (v2, 25 Dec 2026, post-hoc) come from a random-sign test, not from the t-fit's standard error.

## Trial ledger

`outputs/ledger.csv` (5 tests, plus 4 post-hoc rows added in v2). Every test's BH-adjusted p is >= 0.39. The wage test (p-equivalent 0.94) points against the direction tested.

## Files

- `run/p5_p7.py`, `run/charts.py`
- `outputs/p5_p7_results.json`, `outputs/p5_events.csv`, `outputs/p6_rolling_breakeven.csv`, `outputs/p7_episodes.csv`, `outputs/ledger.csv`
- `CHARTS.md`: exhibits 6-8; exhibits 1-5 await the pack.

\* Quoted in the study prompt from the user pack; not read from the pack itself. Next jobs report date 8 Jan 2027 is from the prompt; verify against the BLS schedule.
