# Revisions and challenges

How a finished study changes after a challenge, so a revision is visible as `v2`, `v3` and never a silent overwrite. Mirrors the versioning that `octopus-vault` already uses for reports (`reports/YYYY-MM-<slug>/vN/`).

## Who challenges

Cora (the critic bot in the Grok team), Nigel, Claude, or the research reports project can challenge a finished study. A challenge is a specific claim: "this number is wrong", "this test was not counted", "this result flips on other data". Claude Code does the work on a branch and a PR; Nigel merges.

## What stays frozen

- `PREREGISTRATION.md` (or `PREREG.md`): never edited after it is committed. A deviation is written in the study's `REVISIONS.md`, not into the pre-registration.
- Every file under `versions/vN/`: never edited after it is written.

## Two outcomes

| Outcome | What to do |
|---|---|
| **The challenge changes nothing** (claim, number, verdict or kill result stand) | Add a dated line to the study's `REVISIONS.md` under "Challenges that did not change the result", naming what was checked. No new version. |
| **The result changes** (a number, a verdict, a test count, a corrected error, new data, a re-run) | Make a new version, steps below. |

## Making a new version

1. Copy the current result file (`RESULT.md` or `RESULTS.md`) to `versions/vN/` where `N` is its current version. Version 1 is whatever was first issued. Never edit that copy.
2. Edit the result file in place so it is always the **current** version. Its first line is `Version: v(N+1), YYYY-MM-DD`.
3. Add a row to `REVISIONS.md` in the study folder: version, date, who challenged, what was challenged, what changed, **verdict before and after**, and any deviation from the pre-registration.
4. Update the study's section in `FINDINGS.md` as usual: the section is replaced, ids stay the same, and `run_date` is the new date. A changed verdict is stated in the `finding` text.
5. Run `python scripts/check_findings.py` and the tests before opening the PR. The checker skips `versions/` folders: a frozen `versions/vN/RESULT.md` is covered by its study's own FINDINGS section.

Study folder after a revision:

```
YYYY-MM-<slug>/
  PREREGISTRATION.md      frozen
  RESULT.md               current version, first line "Version: v2, <date>"
  REVISIONS.md            one row per version and per challenge
  versions/
    v1/RESULT.md          as first issued, frozen
```

A qualitative note that made a falsifiable call follows the same steps. Its frozen copies and its `REVISIONS.md` live in a folder named after the note, beside it: `domestic/qualitative/<note>/versions/vN/<note>.md`.

## Reports that cite a study

A report in `octopus-vault` that relies on a study names the study version it used (for example "fed-watchers 2026-12-first-print-payrolls v2"). When a study moves to a new version and a call in an issued report depended on the old one, the vault report gets its own new `vN/` and a `CHANGELOG.md` line. See `octopus-vault/reports/FILING_GUIDE.md`.

## Not covered

Studies already issued count as `v1`. Nothing is back-filled. Weekly data-catch tables are data, not studies; they follow the catch rules.
