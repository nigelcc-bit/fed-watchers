# Data depth

Verified from the stored tables on 2026-12-26 (run 2026-12-26T02:36:17Z). Dates are the earliest row actually held in `data/catch/`, not a source's claim.

| Release | Current-vintage history from | First-print history from (period, released) | Release-date history from | Consensus | Reaction coverage |
|---|---|---|---|---|---|
| CPIAUCSL | 1947-01-01 | 1972-07 (released 1972-08-22; source alfred) | 1972-08-22 | packs 2008+ (y/y 2012+) (licensed, local only; pack not present here, unverified); manual rows: 1 | 2y/10y from 1976-06-22; all five from 2016-12-15 |
| CPILFESL | 1957-01-01 | 1996-12 (released 1997-01-14; source alfred) | 1997-01-14 | packs 2008+ (y/y 2012+) (licensed, local only; pack not present here, unverified); manual rows: 1 | 2y/10y from 1997-01-14; all five from 2016-12-15 |
| ICSA | 1967-01-07 | 2009-05 (released 2009-06-04; source alfred) | 2009-06-04 | no pack history; manual entries only; manual rows: 1 | 2y/10y from 2009-06-04; all five from 2016-12-15 |
| ISM_MFG | not held (licensed; local only) | 2026-10 (released 2026-11-02; source ism_web) | 2026-11-02 | packs 2008+ (licensed, local only; pack not present here, unverified); manual rows: 0 | 2y/10y from 2026-11-02; all five from 2026-11-02 |
| ISM_SVC | not held (licensed; local only) | 2026-11 (released 2026-12-03; source ism_web) | 2026-12-03 | packs 2008+ (licensed, local only; pack not present here, unverified); manual rows: 0 | 2y/10y from 2026-12-03; all five from 2026-12-03 |
| JTSJOL | 2000-12-01 | 2010-07 (released 2010-09-08; source alfred) | 2010-09-08 | packs Aug 2013+ (licensed, local only; pack not present here, unverified); manual rows: 0 | 2y/10y from 2010-09-08; all five from 2017-01-10 |
| PAYEMS | 1939-01-01 | 1955-05 (released 1955-06-07; source alfred) | 1955-06-07 | packs 2008+ (licensed, local only; pack not present here, unverified); manual rows: 0 | 2y/10y from 1976-06-04; all five from 2017-01-06 |
| PCEPILFE | 1959-01-01 | 2000-07 (released 2000-08-28; source alfred) | 2000-08-28 | no pack history; manual entries only; manual rows: 0 | 2y/10y from 2000-08-28; all five from 2016-12-22 |
| PPIFIS | 2009-11-01 | 2014-02 (released 2014-03-14; source alfred) | 2014-03-14 | packs Feb 2008+ (licensed, local only; pack not present here, unverified); manual rows: 1 | 2y/10y from 2014-03-14; all five from 2016-12-14 |
| RSAFS | 1992-01-01 | 2001-06 (released 2001-07-13; source alfred) | 2001-07-13 | packs Feb 2008+ (licensed, local only; pack not present here, unverified); manual rows: 1 | 2y/10y from 2001-07-13; all five from 2016-12-14 |
| UNRATE | 1948-01-01 | 1960-03 (released 1960-04-12; source alfred) | 1960-04-12 | packs 2008+ (licensed, local only; pack not present here, unverified); manual rows: 0 | 2y/10y from 1976-06-04; all five from 2017-01-06 |

## Market series used for reactions (FRED, close to close)

| Series | Column | Held from |
|---|---|---|
| DGS2 | d2y_bp | 1976-06-01 |
| DGS10 | d10y_bp | 1962-01-02 |
| DFII10 | dreal10_bp | 2003-01-02 |
| T10YIE | dbe10_bp | 2003-01-02 |
| SP500 | spx_pct | 2016-12-12 |

## Notes

- **First prints** are the value in the first ALFRED vintage that contains the period. The series' own first ALFRED vintage is treated as history, not as a first print, so first-print history starts one release after the ALFRED archive starts.
- **Release dates** before the FRED calendar's coverage are ALFRED vintage dates (the date the value entered FRED/ALFRED). They are not cross-checked against agency calendars and some early vintages may differ from the true publication date: treat pre-1990s dates as unverified.
- **Release times** come from the FRED release calendar (shown there in US Central time, converted to ET) for the years fetched; older rows carry the registry's typical time and are marked `time_basis = typical`.
- **Reactions** are computed only for release dates from 1976-06-01 (DGS2 start). SP500 on FRED covers only about the last ten years, so `spx_pct` is null before that.
- **ISM** history is licensed and is not stored here. Forward ISM actuals come from ISM's public report page (source `ism_web`) or a manual entry in consensus.csv (source `manual`).
- **Consensus** from the packs is licensed and never committed. Only the derived rolling surprise sd (`catch/derived/surprise_sd.csv`) is committed.
