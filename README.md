# fed-watchers

> **Part of Nigel's research stack.** Map of every repo: [ATLAS.md](https://github.com/nigelcc-bit/octopus-brain/blob/main/ATLAS.md). AI agents: read [AGENTS.md](AGENTS.md) first.

Research archive for Fed-watching and macro work: bot reports,
quantitative studies, economic data, and international economics.

## Where this fits

Public. Never put licensed, private or raw vendor data here. The full map is in [ATLAS.md](https://github.com/nigelcc-bit/octopus-brain/blob/main/ATLAS.md). This repo is the highlighted box.

```mermaid
flowchart LR
    subgraph M["Methods"]
        SK["llm-skills<br/>methods as skills"]
        EV["octopus-evolve<br/>gates for edits"]
    end
    subgraph R["Research repos (public, frozen claims)"]
        UD["useless-data<br/>studies and lookups"]
        FW["fed-watchers<br/>Fed and macro"]
        CL["cipher-lab<br/>cryptography labs"]
    end
    subgraph P["Private"]
        VA["octopus-vault<br/>private reports"]
        FD["octopus-fd-cache<br/>private raw data"]
        TR["octopus-trades<br/>advisory agents"]
    end
    subgraph B["Readers"]
        OB["octopus-brain<br/>daily monitor and site"]
        DB["weird-discord-bots<br/>Discord bots"]
        GB["Grok bots<br/>Iris and roster"]
    end
    SK --> UD & FW & CL
    UD & FW & CL -- "exports and FINDINGS.md, read only" --> OB
    UD & FW & CL -- "FINDINGS.md raw URLs" --> DB & GB
    OB -- "api JSON" --> DB & GB
    OB --> VA
    FD -- "derived results only" --> VA
    VA -- "archive lookups, read only" --> TR
    EV -. "gates edits" .-> DB & TR & GB
    classDef here fill:#1f6feb,color:#ffffff,stroke:#0b3d91,stroke-width:3px
    class FW here
    JKS501(["JKS-501<br/>Fed surprises"]) --> FW
    MPS504(["MPS-504<br/>Fed tone scores"]) -.-> FW
    classDef cat fill:#fff3cd,color:#000000,stroke:#d39e00,stroke-width:2px
    class JKS501,MPS504 cat
```

Solid arrows are data flowing one way. Dotted arrows are checks. Grok bots are a separate bot team in the Grok app; their roster is drafted in `octopus-evolve/bots/` and they only read.

Yellow pills are outside open-source tools saved in an offline archive for this repo. A solid line is the main fit, a dotted line is an idea or support. None is wired in yet. What each codename is: [ATLAS toolbox](https://github.com/nigelcc-bit/octopus-brain/blob/main/ATLAS.md#toolbox).

### Who uses this repo

| Who | How |
|---|---|
| Claude Code | Builds studies on a branch, opens a PR. The weekly data-catch Action opens its own PR for review. |
| Nigel | Reviews and merges with a merge commit. |
| Octopus Brain | Reads `exports/` and `FINDINGS.md`. Read only. |
| Grok bots, Discord bots | Read `FINDINGS.md` through raw GitHub URLs. The Fed Watcher bot (Iris) is the main Grok consumer. Read only. |
| octopus-vault | Receives the long economics reports built on these studies. |

### Start here

`FINDINGS.md`, then the study list below. Weekly first prints land in `catch/`.

## Structure
- domestic/        US / Federal Reserve research (qualitative/, quantitative/)
- international/    non-US economies (qualitative/, quantitative/); no studies yet, only the note template
- data/            raw/ and processed/ + DATA_DICTIONARY.md
- lib/             reserved for shared code; empty for now (collector code is in catch/catchlib/)
- docs/            REVISIONS.md: how a finished study is re-versioned after a challenge
- FINDINGS.md      machine-readable summary of every study and note (see below)
- scripts/         repo tooling (check_findings.py)
- catch/           data catch: weekly collector of first prints, revisions, manual consensus and market reactions (see catch/README.md; tables in data/catch/, exports in exports/)
- tools/explorer/  local read-only data explorer (Streamlit + Plotly; see tools/explorer/README.md)
- exports/         machine-readable exports for downstream readers (indicator YAMLs, catch_manifest.json)

## Studies

Every study lives in its own folder, named `YYYY-MM-<slug>`. Each one follows the same steps:
1. `PREREGISTRATION.md` is committed before any outcome is computed.
2. Scripts in `run/` rerun the study end to end.
3. `RESULT.md` opens with one verdict card per hypothesis (HOLDS, WEAK, KILLED or INCONCLUSIVE, with a confidence figure).
   - KILLED needs the 90% range to rule out the smallest effect that matters. If the range still contains it, the claim is not killed, however good the test was at finding it. Not significant is not killed. State the smallest effect that matters in the pre-registration, before any outcome is computed.
   - This applies to new studies, from 26 Dec 2026. Each killed finding carries one line in its result file: `Kill basis: <finding id> | smallest effect that matters <x> | 90% range <a> to <b> | chance of finding it <p>`, or `Kill basis: <finding id> | fact` for a plain factual check. `scripts/check_findings.py` enforces it.
4. The study gets a section in `FINDINGS.md`.

Killed results are reported as prominently as survivors.

| Study | Question | Status | Verdicts | Next check |
|---|---|---|---|---|
| [2026-11-peak-hawk-or-2018](domestic/quantitative/2026-11-peak-hawk-or-2018/RESULT.md) | Was Waller's 50bp talk peak hawkishness, is the Fed behind the curve, does the Dec 2018 analogy hold, is credit confirming? | Complete, **v2** (25 Dec 2026; changes in the study's `REVISIONS.md`) | H1 peak hawkishness **KILLED**; H2 behind the curve **INCONCLUSIVE**; H3 2018 analogy **INCONCLUSIVE** (was KILLED: 5 of 13 cases are too few to rule out a modest edge; a bounce came 4 of 5 times when the Fed later reversed, 1 of 8 when it did not); H4 credit **WEAK** | 27 Jan 2027 statement (reversal check for H3) |
| [2026-12-hike-and-equities](domestic/quantitative/2026-12-hike-and-equities/RESULT.md) | Does a Fed hike hurt stocks, and through which channel? | Interim, **v4** (25 Dec 2026; changes in the study's `REVISIONS.md`) | H5 surprise, not the hike **INCONCLUSIVE** (was WEAK: its one significant p, 0.039, becomes 0.05 to 0.12 when neighbouring meetings can be related); H6 real yields hurt, breakevens do not **WEAK** (was HOLDS: ordinary days show the same gap, and with a calibrated p no test in the H5 to H8 family survives the false-discovery check); H7 earnings offset **INCONCLUSIVE**; H8 credit transmission **INCONCLUSIVE** (was WEAK: with the fat-tail p-value fixed, neither fit is significant, 0.12 and 0.064). 9 Dec reads: (a), (b), (e) **MISS**, (c) growth scare **HIT**, prior-only evidence (HY +31bp by 15 Dec, breakeven -2bp, curve -4bp; the rule fires on 4.5% of days since Nov 2023 and 8.5% since 2003), falsifier not triggered; reviewer note: the day itself was substantively priced in; 10 Dec CPI recorded as context (zero surprise) | FactSet earnings checks around 8 Jan and 5 Feb 2027 |
| [2026-12-first-print-payrolls](domestic/quantitative/2026-12-first-print-payrolls/RESULT.md) | How much is a first payroll print worth, and is unemployment the better slack gauge? | Interim, **v2** (25 Dec 2026, one line in P5; run 6 Dec; changes in the study's `REVISIONS.md`) | P1-P4 **blocked** (data pack not attached); P5 markets discount the first print **WEAK**; P6 breakeven pace near zero **INCONCLUSIVE**; P7 unemployment fell on exits, not hiring **WEAK** | P1-P4 blocked: payroll-revisions pack not committed. Dec 2026 Employment Situation on **8 Jan 2027**, 08:30 ET (BLS release schedule) |
| [2026-12-hiking-into-supply](domestic/quantitative/2026-12-hiking-into-supply/RESULT.md) | Is the Fed hiking into a supply shock, and does history say that raises financial-stress risk? | Interim, **v4** (25 Dec 2026; live test scored 24 Dec; changes in the study's `REVISIONS.md`) | H1 reading **(b) persistent demand**, prior-only (demand is 52% of the October overshoot, ambiguous 39%, supply 10%; the rule returns this reading in every month with core at 2.75% or more); H2 momentum **WEAK**; H3 Shapiro on stocks **INCONCLUSIVE** (was KILLED: the plain fit rules out stocks being hurt twice as much, the fat-tail fit does not); H4 stress after hikes **KILLED** on the NFCI (7 hiking cycles; credit spreads not settled); H5 wages descriptive; live test: Nov demand-driven core **1.45pp**, rising 4 months, **hawks' case strengthens** (Oct revised 1.27 to 1.33) | Dec core PCE on 28 Jan 2027 (BEA schedule) and the SF Fed update after it; pull BEA 2.4.4U/2.4.3U for (e) |
| [2026-12-data-lost-its-grip](domestic/quantitative/2026-12-data-lost-its-grip/RESULT.md) | After the Fed commits to a hawkish path, does the 2y respond less to data, and does soft data stop buying relief? | Interim, **v2** (25 Dec 2026; live test scored 18 Dec; changes in the study's `REVISIONS.md`) | H1a dampening **KILLED**, meaning the response does not halve (d +0.47, 90% range -0.10 to +1.03; a smaller drop is not ruled out); H1b core CPI **KILLED**; H1c payrolls **WEAK**; H2 asymmetry **KILLED**, meaning soft data does not stop working (whether it weakens is not settled); H3 speakers vs data **INCONCLUSIVE** (was KILLED: its data mixed 2008 speech days with no 2008 release days); H4 rolling sensitivity 0.92, 50th percentile. Live test (weak by design): core PPI closer to normal, core retail closer to POST by 0.09bp, H2 points 0; no verdict change | Next payrolls and core CPI as further out-of-sample checks (dates to verify on the BLS calendar) |
| [2026-12-dot-herding](domestic/quantitative/2026-12-dot-herding/RESULT.md) | Is the Dec 2026 dot cluster (8 at 4.875, 9 at 4.625, 1 at 3.625) herding, or a shared reaction function and shared data? | Complete, **v6** (25 Dec 2026; earlier versions frozen in `versions/`, changes in the study's `REVISIONS.md`) | **H0 not rejected; the study has low power at N=14** (rate SD 0.29, 50th percentile; T1h 90% interval 0.09-0.50). H1 herding **INCONCLUSIVE** (was KILLED: it did not clear the bar, T1b 36th percentile, but the test had about a 15% chance of seeing a 30% squeeze, and the rule could never have returned H1). Herding is unproven, not disproved. The revision pull toward the median is **withdrawn** in v4 (inconclusive: the test gives g 0.24 whatever the target); H3 common information **INCONCLUSIVE** (was KILLED: SPF ratio 1.56, but three of five spread measures cannot rule out the Fed's squeeze) | DH-C5 (defined in the study's `RESULT.md`) resolves when the Dec 2021 SEP compilation is published (about Jan 2027); it also extends T2. T3 and the H4 signalling test need new pre-registrations first |

Qualitative notes:
- [2026-11-25-peak-hawk-debate](domestic/qualitative/2026-11-25-peak-hawk-debate.md): each camp's argument in the November hawkishness debate, and which test above checked it.

Moved out:
- **Token pricing quick-lookup (27 Nov 2026):** now in [useless-data](https://github.com/nigelcc-bit/useless-data/tree/main/quick-lookups/2026-11-27-token-pricing).

### Data packs

Some inputs come from hand-collected packs (zips) that sessions cannot download themselves: FactSet Earnings Insight, consensus history, ICE BofA OAS and BLS payroll revisions. Unzip each pack to `data/raw/<pack-name>/`, which is gitignored, and follow the README inside it. A study that needs a pack says so in its `PREREGISTRATION.md`. If the pack is missing, the study marks those tests as blocked and does not fill them from memory.

## Conventions
- Store tabular data as Parquet where possible.
- Any single file over ~50 MB needs Git LFS - ask first.
- No secrets, API keys, or live trading parameters (repo is public).

## Findings
`FINDINGS.md` is the single, machine-readable summary of every research output in this repo. Owners are bot IDs, never names: every fed-watchers finding has `owner: fx-115`.

- **One section per study or note.** The heading is the study folder or note path. The next line is `Status: complete | interim | Run: YYYY-MM-DD | Source: <RESULT.md or note path>`, followed by one ```yaml block holding a list of 3-8 findings.
- **Replace on re-run.** Re-running a study replaces its whole section; it never adds a second one. Keep each finding's `id` (`fw-<study-slug>-<short-key>`) stable across re-runs.
- **Schema.** Every field is required; use `null` (or `[]` for lists) where a field does not apply:
  `id`, `study`, `type` (quant | qual), `region` (US | country | global), `topic`, `hypothesis`, `verdict` (supported | killed | weak | prior-only | inconclusive | interim), `finding`, `key_stats`, `confidence` (the study's own figure, quoted, e.g. `"55%"`, else null), `numbers`, `source_file`, `run_date`, `valid_until`, `owner` (`fx-NNN` or `cx-NNN`), `links_to`, `people`.
- **Hypothesis, verdict, finding.** These three are read together and must make sense aloud.
  - `hypothesis` is the statement that was tested, phrased positively (max 30 words). For a qualitative note it is the camp's argument.
  - `verdict` always refers to the hypothesis.
  - `finding` is one plain-English sentence (max 30 words) saying what was actually concluded, written for a non-expert. It is the only text a consumer will speak. For a qualitative note it says what the linked quantitative test concluded about the argument.
  - Killed and weak results are recorded too: "we tested it and it failed" is a finding. Nothing carries buy/sell/hold language.
- **Key stats.** `key_stats` holds 1-3 short, labelled, speakable stats, such as "about 41bp of a possible 50bp priced by January" or "5 of 13 past cases". A bare number like "+2" or "0.40" with no label is not allowed.
- **Numbers.** Each string in `numbers` must appear verbatim in `source_file`; do not round, convert or recompute. Every numeric token in `finding` and `key_stats` (digits with any decimals and a %, bp or pp unit) must also appear as a token in `numbers`. A leading +/- sign is ignored, so "139bp" matches "+139bp". Matching is by whole token, so "9" does not match "40.9bp".
- **Staleness.** Set `valid_until` for anything market-priced or time-sensitive (e.g. the next pricing re-run date). Otherwise use null.
- **Links and people.** Qualitative findings point via `links_to` to the quantitative finding that tested them, and vice versa. `people` lists only public officials named for on-record statements. Commentators and private individuals are never named; hypotheses and findings describe them as "one camp".
- **Moved studies.** When a study moves to another repo, its section keeps its heading and its body becomes the single line `Moved to <https://github.com/... URL>`. The check then skips the yaml and path checks for that section; findings for it live in the destination repo.

`scripts/check_findings.py` enforces all of this and runs in CI (`.github/workflows/findings.yml`) with its tests. It fails on bad yaml, missing fields or bad values (including an owner that is not a bot ID, a hypothesis or finding over 30 words, or unlabelled key stats), duplicate ids or sections, numbers not found verbatim, numbers spoken in `finding` or `key_stats` that are missing from `numbers`, unknown links, and complete studies or notes with no section (any folder under `domestic/` or `international/` with a `RESULT.md`, or any non-template `.md` under `*/qualitative/`). It only warns when `valid_until` has passed. Run it locally with:

```bash
python3 scripts/check_findings.py && python3 -m pytest -q tests/
```

