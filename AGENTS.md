# AGENTS.md: fed-watchers

Fed-watching and macro research: quantitative studies, qualitative notes, international economics, and the weekly "data catch" of US release first prints, revisions, consensus and market reactions.

## Where this repo sits

Part of Nigel's research stack. **Map of every repo and how they connect: [ATLAS.md](https://github.com/nigelcc-bit/octopus-brain/blob/main/ATLAS.md).**

- **Reads from:** methods in [llm-skills](https://github.com/nigelcc-bit/llm-skills) (the `fedwatchers/` skills).
- **Read by:** [octopus-brain](https://github.com/nigelcc-bit/octopus-brain) (via `exports/` and `FINDINGS.md`) and Nigel's bots (read only).
- **Sibling:** market-as-subject studies live in [useless-data](https://github.com/nigelcc-bit/useless-data); Fed-as-cause studies live here.

## Start here

1. `FINDINGS.md`: one machine-readable section per study or note (ids `fw-...`).
2. `README.md`: study table with verdicts and next check dates.
3. `catch/README.md`: the weekly data catch.

## Layout

| Path | What |
|---|---|
| `domestic/quantitative/YYYY-MM-<slug>/` | US studies: `PREREGISTRATION.md`, `run/`, `RESULT.md` |
| `domestic/qualitative/` | Notes (camps in a debate, what would settle it) |
| `international/` | Non-US work, same layout |
| `catch/`, `data/catch/` | Weekly collector (GitHub Action `data-catch.yml`) and its tables; `catch/consensus/consensus.csv` is filled by hand by Nigel |
| `data/` | `raw/`, `processed/`, `DATA_DICTIONARY.md` |
| `lib/` | Shared data pulls and event-study harness |
| `exports/` | Indicator YAMLs and `catch_manifest.json` for Octopus Brain |
| `tools/explorer/` | Local read-only Streamlit explorer |


## Rules for agents

- Work on a branch and open a PR. Never push to `main`. Merge with a merge commit, not squash.
- This repo is **public**: no secrets, API keys, licensed raw data (Financial Datasets, FactSet, Bloomberg) or private-repo contents.
- Never invent numbers. Every number in a finding is copied from its source file.
- Style: verdict first, numbers in bold, no em dashes, no emojis.
- Never edit a `PREREGISTRATION.md` after it is committed; append results only. Never edit Nigel's rows in `consensus.csv`. Run `python scripts/check_findings.py` and the tests before opening a PR.
- A challenge to a finished study (for example from Cora) either changes nothing (log it) or makes a new version: copy the old result to `versions/vN/`, keep the result file as the current version, and add a row to the study's `REVISIONS.md`. Never overwrite silently. Full rule: [`docs/REVISIONS.md`](docs/REVISIONS.md).
