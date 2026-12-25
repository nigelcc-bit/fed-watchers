# Findings: fed-watchers
Last updated: 2026-12-25

## domestic/quantitative/2026-11-peak-hawk-or-2018
Status: complete | Run: 2026-12-25 | Source: domestic/quantitative/2026-11-peak-hawk-or-2018/RESULT.md
```yaml
- id: fw-2026-11-peak-hawk-or-2018-h1-peak-hawk
  study: domestic/quantitative/2026-11-peak-hawk-or-2018
  type: quant
  region: US
  topic: fed-policy
  hypothesis: "Governor Waller's openness to a half-point hike and the October Fed minutes mark the peak of the Fed's tough stance on rates."
  verdict: killed
  finding: "Not the peak: the Fed hiked again on 9 Dec and lifted its median 2027 rate projection to 4.625% from 4.125%, after the October minutes had already sounded tougher."
  key_stats:
    - "median 2027 dot raised to 4.625% from 4.125%"
    - "October minutes scored 2 points tougher than September's"
  confidence: "60%"
  numbers: ["4.625%", "4.125%", "2027", "9", "+2"]
  source_file: domestic/quantitative/2026-11-peak-hawk-or-2018/RESULT.md
  run_date: 2026-12-25
  valid_until: 2027-01-27
  owner: fx-115
  links_to: [fw-2026-11-25-peak-hawk-debate-peak-camp]
  people: ["Christopher J. Waller"]
- id: fw-2026-11-peak-hawk-or-2018-h2-behind-curve
  study: domestic/quantitative/2026-11-peak-hawk-or-2018
  type: quant
  region: US
  topic: fed-policy
  hypothesis: "The Fed's policy rate is below what standard policy rules say it should be, so the Fed is behind the curve."
  verdict: inconclusive
  finding: "Can't tell: policy rules disagree too widely to judge, and after the December hike only 58% of rule versions point above the new 4.125% rate, down from 90%."
  key_stats:
    - "policy rate midpoint now 4.125%"
    - "rule estimates range from 3.18 to 7.38 percent"
    - "56 of 96 rule versions (58%) point higher than the new rate"
  confidence: "55%"
  numbers: ["4.125%", "3.18 / 4.20 / 7.38", "56 of 96", "58%", "90%"]
  source_file: domestic/quantitative/2026-11-peak-hawk-or-2018/RESULT.md
  run_date: 2026-12-25
  valid_until: 2027-01-27
  owner: fx-115
  links_to: [fw-2026-11-25-peak-hawk-debate-not-tight-enough-camp, fw-2026-11-25-peak-hawk-debate-credit-camp]
  people: []
- id: fw-2026-11-peak-hawk-or-2018-h3-2018-analogy
  study: domestic/quantitative/2026-11-peak-hawk-or-2018
  type: quant
  region: US
  topic: equities
  hypothesis: "When the Fed raises rates while stocks are down 10% or more, a quick bottom and a rebound usually follow, as in December 2018."
  verdict: inconclusive
  finding: "Was killed, now inconclusive: 5 of 13 such hikes brought a quick bottom and rebound. That rules out about two in three, not a bit more than half."
  key_stats:
    - "90% range for the true rate: 21% to 61%, against a 45% base rate"
    - "a true rate of 60% would be found 35% of the time"
    - "rebound in 4 of 5 cases when the Fed reversed, 1 of 8 when it did not"
  confidence: null
  numbers: ["5 of 13", "21% to 61%", "45%", "60%", "35%", "4 of 5", "1 of 8", "90%", "10%", "2018"]
  source_file: domestic/quantitative/2026-11-peak-hawk-or-2018/RESULT.md
  run_date: 2026-12-25
  valid_until: null
  owner: fx-115
  links_to: [fw-2026-11-25-peak-hawk-debate-2018-camp]
  people: []
- id: fw-2026-11-peak-hawk-or-2018-h4-credit-confirms
  study: domestic/quantitative/2026-11-peak-hawk-or-2018
  type: quant
  region: US
  topic: credit
  hypothesis: "Higher rates are cooling the economy through falling asset prices, and credit markets confirm the stock market's weakness."
  verdict: weak
  finding: "Only partly: stress shows up in the riskiest company bonds and AI stocks, but broad borrowing conditions remain loose and the average stock has barely fallen."
  key_stats:
    - "riskiest junk bonds widened 116bp versus safer junk bonds since the October high"
    - "typical corporate bond spread up only 10bp"
    - "equal-weight S&P up 2.8% while the main index is down 7.2%"
  confidence: "50%"
  numbers: ["+116bp", "+10bp", "+2.8%", "-7.2%"]
  source_file: domestic/quantitative/2026-11-peak-hawk-or-2018/RESULT.md
  run_date: 2026-12-25
  valid_until: 2027-01-27
  owner: fx-115
  links_to: [fw-2026-11-25-peak-hawk-debate-credit-camp]
  people: []
```

## domestic/qualitative/2026-11-25-peak-hawk-debate.md
Status: complete | Run: 2026-12-25 | Source: domestic/qualitative/2026-11-25-peak-hawk-debate.md
```yaml
- id: fw-2026-11-25-peak-hawk-debate-2018-camp
  study: domestic/qualitative/2026-11-25-peak-hawk-debate.md
  type: qual
  region: US
  topic: equities
  hypothesis: "Hiking into falling stocks rhymes with December 2018, when a sharp low and strong rebound followed once the Fed turned."
  verdict: inconclusive
  finding: "Was killed, now inconclusive: this rests on the same 13 cases as the study's own test, not on separate evidence, and 5 of 13 is too few to settle it."
  key_stats:
    - "quick bottom and rebound in 5 of 13 past cases, 90% range 21% to 61%"
    - "rebound in 4/5 cases with a Fed reversal versus 1/8 without"
  confidence: null
  numbers: ["5 of 13", "21% to 61%", "90%", "4/5", "1/8"]
  source_file: domestic/qualitative/2026-11-25-peak-hawk-debate.md
  run_date: 2026-12-25
  valid_until: null
  owner: fx-115
  links_to: [fw-2026-11-peak-hawk-or-2018-h3-2018-analogy]
  people: []
- id: fw-2026-11-25-peak-hawk-debate-credit-camp
  study: domestic/qualitative/2026-11-25-peak-hawk-debate.md
  type: qual
  region: US
  topic: credit
  hypothesis: "Credit markets, not stocks, show whether tighter policy is working, and they show financial conditions are still loose."
  verdict: weak
  finding: "Partly backed: credit shows stress only in the riskiest bonds, while overall borrowing conditions stay loose, which fits this camp's view that policy is not yet biting."
  key_stats:
    - "riskiest junk bonds widened 116bp versus safer junk bonds since the October high"
    - "broad corporate bond spreads still near historic lows"
  confidence: null
  numbers: ["+116bp"]
  source_file: domestic/qualitative/2026-11-25-peak-hawk-debate.md
  run_date: 2026-12-25
  valid_until: 2027-01-27
  owner: fx-115
  links_to: [fw-2026-11-peak-hawk-or-2018-h4-credit-confirms, fw-2026-11-peak-hawk-or-2018-h2-behind-curve]
  people: []
- id: fw-2026-11-25-peak-hawk-debate-peak-camp
  study: domestic/qualitative/2026-11-25-peak-hawk-debate.md
  type: qual
  region: US
  topic: fed-policy
  hypothesis: "The October minutes and recent Fed speeches mark the peak of the Fed's tough stance on rates."
  verdict: killed
  finding: "Not the peak: the Fed hiked to 4.00-4.25% on 9 Dec and raised its median 2027 rate projection to 4.625% from 4.125%."
  key_stats:
    - "median 2027 dot raised to 4.625% from 4.125%"
    - "policy rate now 4.00-4.25%"
  confidence: null
  numbers: ["4.00-4.25%", "4.625%", "4.125%", "2027", "9"]
  source_file: domestic/qualitative/2026-11-25-peak-hawk-debate.md
  run_date: 2026-12-25
  valid_until: 2027-01-27
  owner: fx-115
  links_to: [fw-2026-11-peak-hawk-or-2018-h1-peak-hawk]
  people: []
- id: fw-2026-11-25-peak-hawk-debate-not-tight-enough-camp
  study: domestic/qualitative/2026-11-25-peak-hawk-debate.md
  type: qual
  region: US
  topic: fed-policy
  hypothesis: "The Fed is still not tight enough to bring inflation down."
  verdict: inconclusive
  finding: "Unproven: policy rules disagree too widely to settle it, and after the December hike only 58% of rule versions point above the new 4.125% rate."
  key_stats:
    - "56 of 96 rule versions (58%) point above the new 4.125% midpoint"
    - "down from 90% before the hike"
  confidence: null
  numbers: ["3.18 / 4.20 / 7.38", "56 of 96", "58%", "4.125%", "90%"]
  source_file: domestic/qualitative/2026-11-25-peak-hawk-debate.md
  run_date: 2026-12-25
  valid_until: 2027-01-27
  owner: fx-115
  links_to: [fw-2026-11-peak-hawk-or-2018-h2-behind-curve]
  people: []
```

## quick-lookups/2026-11-27-token-pricing
Moved to https://github.com/nigelcc-bit/useless-data/tree/main/quick-lookups/2026-11-27-token-pricing

## domestic/quantitative/2026-12-hike-and-equities
Status: interim | Run: 2026-12-25 | Source: domestic/quantitative/2026-12-hike-and-equities/RESULT.md
```yaml
- id: fw-2026-12-hike-and-equities-h5-surprise-not-hike
  study: domestic/quantitative/2026-12-hike-and-equities
  type: quant
  region: US
  topic: fed-policy
  hypothesis: "On Fed decision days, stocks react to the surprise in the expected rate path, and the rate hike itself adds nothing."
  verdict: inconclusive
  finding: "Was weak, now inconclusive: stocks fell about 0.16% to 0.34% per 10bp surprise, but no fit is clearly significant once neighbouring Fed meetings can be related."
  key_stats:
    - "about 0.16% lower stocks per 10bp of surprise"
    - "slope p: 0.46 in the plain fit, 0.039 in the fat-tailed fit"
    - "fat-tailed p with neighbouring meetings linked: 0.051, 0.083 or 0.116"
  confidence: null
  numbers: ["-0.16%", "-0.34%", "+10bp", "0.46", "0.039", "0.051", "0.083", "0.116"]
  source_file: domestic/quantitative/2026-12-hike-and-equities/RESULT.md
  run_date: 2026-12-25
  valid_until: null
  owner: fx-115
  links_to: [fw-2026-12-hike-and-equities-h6-real-vs-breakeven]
  people: []
- id: fw-2026-12-hike-and-equities-h6-real-vs-breakeven
  study: domestic/quantitative/2026-12-hike-and-equities
  type: quant
  region: US
  topic: rates
  hypothesis: "Stocks fall more on Fed days when a rise in the 10-year yield comes from real yields rather than from inflation expectations."
  verdict: weak
  finding: "Was supported, now weak: the gap is not a Fed-day effect. Ordinary days show it too, and the calibrated p, 0.019 to 0.026, misses the 0.0167 bar."
  key_stats:
    - "gap on Fed days -0.083, on 5,738 ordinary days -0.068"
    - "extra gap on Fed days: -0.015, p 0.69"
  confidence: null
  numbers: ["0.019 to 0.026", "0.0167", "-0.083", "5,738", "-0.068", "-0.015", "0.69", "+10bp"]
  source_file: domestic/quantitative/2026-12-hike-and-equities/RESULT.md
  run_date: 2026-12-25
  valid_until: null
  owner: fx-115
  links_to: [fw-2026-12-hike-and-equities-h5-surprise-not-hike]
  people: []
- id: fw-2026-12-hike-and-equities-h7-earnings-offset
  study: domestic/quantitative/2026-12-hike-and-equities
  type: quant
  region: US
  topic: equities
  hypothesis: "After hawkish Fed surprises, stocks do better over the next quarter when earnings forecasts are rising faster."
  verdict: inconclusive
  finding: "Too few cases to test: there were 17 hawkish surprises since 2014, and stocks rose over the next quarter in most of them either way."
  key_stats:
    - "stocks up after 8 of 10 strong-earnings cases"
    - "stocks up after 5 of 7 weaker-earnings cases"
  confidence: "50%"
  numbers: ["17 events 2014-03-19 to 2026-06-17", "8/10", "5/7"]
  source_file: domestic/quantitative/2026-12-hike-and-equities/RESULT.md
  run_date: 2026-12-25
  valid_until: 2027-02-05
  owner: fx-115
  links_to: [fw-2026-11-peak-hawk-or-2018-h3-2018-analogy]
  people: []
- id: fw-2026-12-hike-and-equities-h8-credit
  study: domestic/quantitative/2026-12-hike-and-equities
  type: quant
  region: US
  topic: credit
  hypothesis: "Hawkish Fed surprises widen high-yield credit spreads over the following month."
  verdict: inconclusive
  finding: "Was weak, now inconclusive: a 10bp hawkish surprise went with about 9bp to 16bp wider junk spreads, but neither fit is significant once the fat-tail p-value is fixed."
  key_stats:
    - "p 0.12 in the plain fit, 0.064 in the fat-tailed fit (was 0.004)"
    - "90% ranges, bp per bp: -0.09 to +3.33 and +0.13 to +1.56, against 1.5 that would matter"
    - "chance the main test finds that: 41%"
  confidence: null
  numbers: ["+9bp to +16bp", "+10bp", "0.12", "0.064", "0.004", "90%", "-0.09 to +3.33", "+0.13 to +1.56", "1.5", "41%"]
  source_file: domestic/quantitative/2026-12-hike-and-equities/RESULT.md
  run_date: 2026-12-25
  valid_until: null
  owner: fx-115
  links_to: [fw-2026-12-hike-and-equities-h5-surprise-not-hike]
  people: []
- id: fw-2026-12-hike-and-equities-payrolls-matter-more
  study: domestic/quantitative/2026-12-hike-and-equities
  type: quant
  region: US
  topic: rates
  hypothesis: "Payroll surprises move two-year Treasury yields more now than in the prior three years."
  verdict: killed
  finding: "No: the unemployment rate now moves two-year yields most, about 6.8bp per typical surprise, while payrolls move them about a third as much as before."
  key_stats:
    - "unemployment rate: 6.8bp per typical surprise"
    - "payrolls: 5.0 basis points per typical surprise, down from 14.9"
    - "both fits rule out a rise of 3bp: 90% ranges end at -0.9 and -2.4"
  confidence: null
  numbers: ["-6.8bp", "+5.0", "+14.9", "+3bp", "90%", "-0.9", "-2.4"]
  source_file: domestic/quantitative/2026-12-hike-and-equities/RESULT.md
  run_date: 2026-12-25
  valid_until: 2027-01-08
  owner: fx-115
  links_to: [fw-2026-12-hike-and-equities-h5-surprise-not-hike]
  people: []
- id: fw-2026-12-hike-and-equities-dec9-reads
  study: domestic/quantitative/2026-12-hike-and-equities
  type: quant
  region: US
  topic: fed-policy
  hypothesis: "The 9 Dec market reaction matches one of the pre-registered reads: priced in, guidance shock, growth scare or misattribution."
  verdict: prior-only
  finding: "Was supported, now prior-only: the growth-scare read hit, but its rule fires on 4.5% to 8.5% of all days, and the deciding earnings check is due around 5 Feb 2027."
  key_stats:
    - "HY spread +31bp by 15 Dec, breakeven -2bp, curve -4bp"
    - "rule fires on 34 of 756 days since late 2023, 506 of 5,978 since 2003"
    - "after a similar earlier widening: 9.3% and 13.8% of days"
  confidence: null
  numbers: ["4.5%", "8.5%", "5 Feb 2027", "+31bp", "15 Dec", "-2bp", "-4bp", "34 of 756", "2023", "506 of 5,978", "2003", "9.3%", "13.8%"]
  source_file: domestic/quantitative/2026-12-hike-and-equities/RESULT.md
  run_date: 2026-12-25
  valid_until: 2027-02-05
  owner: fx-115
  links_to: [fw-2026-11-peak-hawk-or-2018-h1-peak-hawk, fw-2026-12-hike-and-equities-h5-surprise-not-hike]
  people: []
```

## domestic/quantitative/2026-12-first-print-payrolls
Status: interim | Run: 2026-12-25 | Source: domestic/quantitative/2026-12-first-print-payrolls/RESULT.md
```yaml
- id: fw-2026-12-first-print-payrolls-p5-market-fade
  study: domestic/quantitative/2026-12-first-print-payrolls
  type: quant
  region: US
  topic: labour
  hypothesis: "The 2y yield's response to a payroll surprise fades by t+3 more than its response to an unemployment surprise."
  verdict: weak
  finding: "Barely: the payroll effect keeps 0.86 of its release-day size by t+3 vs 1.17 for unemployment, not significant; since 2023 it grows to 1.41."
  key_stats:
    - "fade ratio 0.86 payrolls vs 1.17 unemployment"
    - "chance the payroll effect fades less than unemployment: 0.19"
  confidence: "55%"
  numbers: ["0.86", "1.17", "1.41", "0.19", "2023", "3"]
  source_file: domestic/quantitative/2026-12-first-print-payrolls/RESULT.md
  run_date: 2026-12-25
  valid_until: 2027-01-08
  owner: fx-115
  links_to: [fw-2026-12-first-print-payrolls-p6-breakeven]
  people: []
- id: fw-2026-12-first-print-payrolls-p6-breakeven
  study: domestic/quantitative/2026-12-first-print-payrolls
  type: quant
  region: US
  topic: labour
  hypothesis: "The payroll pace that holds unemployment flat is near zero, as the Dallas Fed estimates."
  verdict: inconclusive
  finding: "Cannot tell: a 24-month fit gives about -23k a month, close to the Dallas Fed, but the 90% range runs from -265k to +196k."
  key_stats:
    - "breakeven -23k, 90% range -265k to +196k"
    - "link between payrolls and unemployment not significant, p 0.29"
  confidence: "60%"
  numbers: ["-23k", "-265k", "+196k", "90%", "0.29", "24"]
  source_file: domestic/quantitative/2026-12-first-print-payrolls/RESULT.md
  run_date: 2026-12-25
  valid_until: 2027-02-06
  owner: fx-115
  links_to: [fw-2026-12-first-print-payrolls-p5-market-fade]
  people: []
- id: fw-2026-12-first-print-payrolls-p7-exits
  study: domestic/quantitative/2026-12-first-print-payrolls
  type: quant
  region: US
  topic: labour
  hypothesis: "Unemployment falls driven by people leaving the labour force reverse within 6 months more often than other falls."
  verdict: weak
  finding: "Not clearly: they reversed in 25% of 74 past cases vs 22% for other falls, and wage growth held up better afterwards."
  key_stats:
    - "reversal 25% vs 22%"
    - "P(exit higher) 0.68"
  confidence: "60%"
  numbers: ["25%", "22%", "74", "0.68", "6"]
  source_file: domestic/quantitative/2026-12-first-print-payrolls/RESULT.md
  run_date: 2026-12-25
  valid_until: 2027-01-08
  owner: fx-115
  links_to: []
  people: []
```

## domestic/quantitative/2026-12-hiking-into-supply
Status: interim | Run: 2026-12-25 | Source: domestic/quantitative/2026-12-hiking-into-supply/RESULT.md
```yaml
- id: fw-2026-12-hiking-into-supply-h1-where-we-are
  study: domestic/quantitative/2026-12-hiking-into-supply
  type: quant
  region: US
  topic: inflation
  hypothesis: "Demand-driven core PCE inflation is at or above the level consistent with 2% inflation, so the Fed is not hiking into a supply shock."
  verdict: prior-only
  finding: "Was supported, now prior-only: demand is 52% of October's overshoot, ambiguous 39%, supply 10%. But the rule gives this answer in all 339 months with core at 2.75% or more."
  key_stats:
    - "demand-driven core: 1.27pp against a 0.62pp on-target average, up 3 months in a row"
    - "supply share of core: 33%, 13th percentile"
    - "November live test: demand-driven core 1.45pp, 59% of the overshoot"
  confidence: null
  numbers: ["52%", "39%", "10%", "339 of 339", "2.75%", "1.27pp", "0.62pp", "3 months in a row", "33%", "13th percentile", "1.45pp", "59%"]
  source_file: domestic/quantitative/2026-12-hiking-into-supply/RESULT.md
  run_date: 2026-12-25
  valid_until: 2027-01-28
  owner: fx-115
  links_to: [fw-2026-12-hiking-into-supply-h4-stress-after-hikes]
  people: []
- id: fw-2026-12-hiking-into-supply-h2-momentum
  study: domestic/quantitative/2026-12-hiking-into-supply
  type: quant
  region: US
  topic: inflation
  hypothesis: "When inflation is supply-heavy and 3-month core runs below the annual rate, core inflation is more likely to fall 0.3pp within 6 months."
  verdict: weak
  finding: "Slightly: falls followed 22/50 such episodes against a 32.6% base rate, which fails the false-discovery check; today meets neither condition."
  key_stats:
    - "22/50 episodes vs 32.6% base"
    - "posterior range 33.1% to 55.6%"
  confidence: "55%"
  numbers: ["22/50", "32.6%", "33.1% to 55.6%"]
  source_file: domestic/quantitative/2026-12-hiking-into-supply/RESULT.md
  run_date: 2026-12-25
  valid_until: null
  owner: fx-115
  links_to: []
  people: []
- id: fw-2026-12-hiking-into-supply-h3-markets
  study: domestic/quantitative/2026-12-hiking-into-supply
  type: quant
  region: US
  topic: equities
  hypothesis: "Hawkish rate surprises hurt stocks more on Fed days when inflation is supply-driven."
  verdict: inconclusive
  finding: "Was killed, now inconclusive: the plain fit rules out stocks being hurt twice as much when inflation is supply-driven, but the fat-tailed fit does not."
  key_stats:
    - "interaction +0.041, 90% range -0.084 to +0.165, against -0.113 for a doubling"
    - "fat-tailed fit: 90% range -0.127 to +0.124"
    - "neither fit finds an effect: estimates +0.041 and -0.010"
  confidence: null
  numbers: ["+0.041", "-0.010", "90%", "-0.084 to +0.165", "-0.113", "-0.127 to +0.124"]
  source_file: domestic/quantitative/2026-12-hiking-into-supply/RESULT.md
  run_date: 2026-12-25
  valid_until: null
  owner: fx-115
  links_to: [fw-2026-12-hike-and-equities-h6-real-vs-breakeven]
  people: []
- id: fw-2026-12-hiking-into-supply-h4-stress-after-hikes
  study: domestic/quantitative/2026-12-hiking-into-supply
  type: quant
  region: US
  topic: financial-conditions
  hypothesis: "Financial stress rises more after Fed hikes when inflation is supply-driven."
  verdict: killed
  finding: "Still killed, but narrower: financial conditions did not tighten much more after hikes in supply-driven periods. This rests on 7 hiking cycles; credit spreads are not settled."
  key_stats:
    - "NFCI gap at 8 weeks: -0.029, 90% range -0.060 to +0.002"
    - "grouped by hiking cycle: -0.082 to +0.024, against the +0.05 that would matter"
    - "52 hikes since 1994 in 7 cycles"
  confidence: "70%"
  numbers: ["7 cycles", "52 hikes", "since 1994", "8 weeks", "-0.029", "90%", "-0.060 to +0.002", "-0.082 to +0.024", "+0.05"]
  source_file: domestic/quantitative/2026-12-hiking-into-supply/RESULT.md
  run_date: 2026-12-25
  valid_until: null
  owner: fx-115
  links_to: [fw-2026-12-hiking-into-supply-h1-where-we-are]
  people: []
```

## domestic/quantitative/2026-12-data-lost-its-grip
Status: interim | Run: 2026-12-25 | Source: domestic/quantitative/2026-12-data-lost-its-grip/RESULT.md
```yaml
- id: fw-2026-12-data-lost-its-grip-h1-dampening
  study: domestic/quantitative/2026-12-data-lost-its-grip
  type: quant
  region: US
  topic: rates
  hypothesis: "After a Fed hike or hawkish FOMC day, the two-year yield responds less to economic data surprises."
  verdict: killed
  finding: "Still killed, but narrower: the two-year yield's response to data does not halve after a hike. A smaller drop is not ruled out."
  key_stats:
    - "change in response +0.47, 90% range -0.10 to +1.03, against -0.50 for a halving"
    - "letting 2022-23 differ: +0.14, range -0.35 to +0.62"
    - "without 2022-23 after-hike days the range reaches -0.53, just past a halving"
  confidence: "70%"
  numbers: ["+0.47", "90%", "-0.10 to +1.03", "-0.50", "2022-23", "+0.14", "-0.35 to +0.62", "-0.53"]
  source_file: domestic/quantitative/2026-12-data-lost-its-grip/RESULT.md
  run_date: 2026-12-25
  valid_until: null
  owner: fx-115
  links_to: [fw-2026-12-data-lost-its-grip-h2-asymmetry]
  people: []
- id: fw-2026-12-data-lost-its-grip-h2-asymmetry
  study: domestic/quantitative/2026-12-data-lost-its-grip
  type: quant
  region: US
  topic: rates
  hypothesis: "After the Fed commits to a hawkish path, dovish data surprises stop pulling the two-year yield down."
  verdict: killed
  finding: "Still killed, but narrower: soft data still pulls the two-year yield down after a hike. Whether the pull weakens is not settled."
  key_stats:
    - "response to soft data after a hike: 1.53, 90% range 0.89 to 2.17"
    - "without 2022-23: 1.09, range 0.51 to 1.67"
    - "chance of finding a halving of the pull: 25%"
  confidence: "70%"
  numbers: ["1.53", "90%", "0.89 to 2.17", "2022-23", "1.09", "0.51 to 1.67", "25%"]
  source_file: domestic/quantitative/2026-12-data-lost-its-grip/RESULT.md
  run_date: 2026-12-25
  valid_until: null
  owner: fx-115
  links_to: [fw-2026-12-data-lost-its-grip-h1-dampening]
  people: []
- id: fw-2026-12-data-lost-its-grip-h3-speakers
  study: domestic/quantitative/2026-12-data-lost-its-grip
  type: quant
  region: US
  topic: fed-policy
  hypothesis: "After the Fed commits, Fed speeches move the two-year yield more relative to data releases than in normal times."
  verdict: inconclusive
  finding: "Was killed, now inconclusive: the normal group mixed 2008 speech days with no 2008 release days. From 2016 the gap is -0.05, range -0.20 to +0.10."
  key_stats:
    - "speech-to-release ratio from 2016: 0.73 after a hike, 0.77 normally"
    - "as first published: gap -0.13, range -0.33 to +0.07"
  confidence: null
  numbers: ["2008", "2016", "-0.05", "-0.20 to +0.10", "0.73", "0.77", "-0.13", "-0.33 to +0.07"]
  source_file: domestic/quantitative/2026-12-data-lost-its-grip/RESULT.md
  run_date: 2026-12-25
  valid_until: null
  owner: fx-115
  links_to: []
  people: []
```

## domestic/quantitative/2026-12-dot-herding
Status: complete | Run: 2026-12-25 | Source: domestic/quantitative/2026-12-dot-herding/RESULT.md
```yaml
- id: fw-2026-12-dot-herding-h1-compression
  study: domestic/quantitative/2026-12-dot-herding
  type: quant
  region: US
  topic: fed-policy
  hypothesis: "The December 2026 cluster of Fed rate projections is tighter than participants' own economic forecasts imply, a sign of herding."
  verdict: inconclusive
  finding: "Was killed, now inconclusive: the test could never have passed, and dots 30% tighter than normal had about a 15% chance of being seen. Herding is unproven, not disproved."
  key_stats:
    - "2026 ratio at the 36th percentile of past Decembers"
    - "a 70% squeeze would be caught 62% of the time"
    - "rate dispersion 0.29pp, 50th percentile"
  confidence: null
  numbers: ["30%", "15%", "36th percentile", "2026", "70%", "62%", "0.29pp", "50th percentile"]
  source_file: domestic/quantitative/2026-12-dot-herding/RESULT.md
  run_date: 2026-12-25
  valid_until: null
  owner: fx-115
  links_to: [fw-2026-12-dot-herding-revision-pull, fw-2026-12-data-lost-its-grip-h1-dampening]
  people: []
- id: fw-2026-12-dot-herding-revision-pull
  study: domestic/quantitative/2026-12-dot-herding
  type: quant
  region: US
  topic: fed-policy
  hypothesis: "Fed participants revise their rate projections toward the previous median by more than their own forecast changes explain."
  verdict: inconclusive
  finding: "Withdrawn: the test cannot show it. It gives 0.24 whatever the target is, so it measures ordinary mean reversion. A pull toward the median is unproven, not disproved."
  key_stats:
    - "slope 0.242221 with the median, 0, 100 or random numbers as target"
    - "placebo 0.12 is lower only because of noise"
  confidence: null
  numbers: ["**g = 0.24**", "g is **0.242221** with the median as the target, and also with 0, with 100", "**0.12** toward a random peer"]
  source_file: domestic/quantitative/2026-12-dot-herding/RESULT.md
  run_date: 2026-12-25
  valid_until: null
  owner: fx-115
  links_to: [fw-2026-12-dot-herding-h1-compression]
  people: []
- id: fw-2026-12-dot-herding-h3-common-information
  study: domestic/quantitative/2026-12-dot-herding
  type: quant
  region: US
  topic: fed-policy
  hypothesis: "Private forecasters show the same 2026 rate compression as Fed participants, pointing to common information."
  verdict: inconclusive
  finding: "Was killed, now inconclusive: private forecasters look no tighter than usual this year, but three of five ways to measure spread cannot rule out the Fed's squeeze."
  key_stats:
    - "SPF ratio 1.56 versus median 1.24; the same squeeze as the Fed's would be 0.93"
    - "90% range 1.11 to 2.24 with the standard deviation, 0.81 to 4.17 with the interquartile range"
  confidence: null
  numbers: ["1.56", "1.24", "0.93", "90%", "1.11 to 2.24", "0.81 to 4.17"]
  source_file: domestic/quantitative/2026-12-dot-herding/RESULT.md
  run_date: 2026-12-25
  valid_until: null
  owner: fx-115
  links_to: [fw-2026-12-dot-herding-h1-compression]
  people: []
```
