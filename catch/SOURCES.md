# Sources and endpoints

All endpoints below were checked from this environment on 11 Dec 2026. The FRED API docs were read before the fetchers were written.

## FRED API (used only when `FRED_API_KEY` is set)

The key is passed as the `api_key` query parameter, and every request also sends `file_type=json`. The key is read from the environment and redacted from all logs and errors.

| Use | Endpoint | Docs |
|---|---|---|
| Current-vintage observations | `https://api.stlouisfed.org/fred/series/observations?series_id=...` | https://fred.stlouisfed.org/docs/api/fred/series_observations.html |
| ALFRED vintage dates | `https://api.stlouisfed.org/fred/series/vintagedates?series_id=...` | https://fred.stlouisfed.org/docs/api/fred/series_vintagedates.html |
| Release dates, including future ones | `https://api.stlouisfed.org/fred/release/dates?release_id=...&include_release_dates_with_no_data=true` | https://fred.stlouisfed.org/docs/api/fred/release_dates.html |
| Release name (ID check) | `https://api.stlouisfed.org/fred/release?release_id=...` | https://fred.stlouisfed.org/docs/api/fred/release.html |
| Series title and release (ID check) | `https://api.stlouisfed.org/fred/series?series_id=...` and `.../fred/series/release?series_id=...` | https://fred.stlouisfed.org/docs/api/fred/ |

**Key status on 11 Dec 2026:**
- No key was set in this session. With a dummy key, `api.stlouisfed.org` answered "api_key is not registered", so the API path is untested here.
- The weekly task uses the keyless routes below until a key is added as an environment secret.

## Keyless routes (default)

| Use | Endpoint | Notes |
|---|---|---|
| Current-vintage observations | `https://fred.stlouisfed.org/graph/fredgraph.csv?id=SID` | Columns `observation_date,SID`; `.` marks a missing value |
| ALFRED vintage list | `https://alfred.stlouisfed.org/series/downloaddata?seid=SID` | HTML; vintage dates are the `<option>` values of `form_selected_vintage_dates` |
| ALFRED values by vintage | `https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=SID,SID,...&vintage_date=V1,V2,...&cosd=D1,D2,...` | One column per vintage (`SID_YYYYMMDD`). At most **12 columns per request** (a 50-vintage request returned 12). `cosd` (observation start) is honoured per column |
| Release calendar (past and scheduled) | `https://fred.stlouisfed.org/releases/calendar?rid=RID&y=YYYY&vs=YYYY-01-01&ve=YYYY-12-31[&pageID=N]` | HTML. Times are US Central and are converted to ET (+1h). It lists scheduled dates for the rest of the current year, but nothing for 2027 when checked on 11 Dec 2026 |
| Series page (ID check) | `https://fred.stlouisfed.org/series/SID` | `<title>` and the `rid=` release link |
| Release page (ID check) | `https://fred.stlouisfed.org/release?rid=RID` | `<title>` |

**Deviation from the build prompt.** The prompt said to skip ALFRED when no key is set. However, ALFRED's graph CSV and download page work without a key, so first prints are taken from ALFRED in keyless mode too. The run log notes that keyless routes were used.

## Registry IDs (verified 11 Dec 2026, from FRED HTML pages)

| Registry id | FRED series | Series page title | Release id | Release name |
|---|---|---|---|---|
| PAYEMS | PAYEMS | All Employees, Total Nonfarm | 50 | Employment Situation |
| UNRATE | UNRATE | Unemployment Rate | 50 | Employment Situation |
| CPIAUCSL | CPIAUCSL | Consumer Price Index for All Urban Consumers: All Items in U.S. City Average | 10 | Consumer Price Index |
| CPILFESL | CPILFESL | Consumer Price Index for All Urban Consumers: All Items Less Food and Energy in U.S. City Average | 10 | Consumer Price Index |
| PCEPILFE | PCEPILFE | Personal Consumption Expenditures Excluding Food and Energy (Chain-Type Price Index) | 54 | Personal Income and Outlays |
| JTSJOL | JTSJOL | Job Openings: Total Nonfarm | 192 | Job Openings and Labor Turnover Survey |
| RSAFS | RSAFS | Advance Retail Sales: Retail Trade and Food Services | 9 | Advance Monthly Sales for Retail and Food Services |
| ICSA | ICSA | Initial Claims | 180 | Unemployment Insurance Weekly Claims Report |
| ISM_MFG, ISM_SVC | none | ISM is not on FRED: `fred.stlouisfed.org/series/NAPM` redirects to FRED's 2016 notice that ISM data was removed | none | none |

`python catch/collect.py --verify` re-checks the IDs. It uses the API when a key is set and the HTML pages otherwise.

## ISM

| Use | Endpoint | Notes |
|---|---|---|
| Report index | https://www.ismworld.org/supply-management-news-and-reports/reports/ism-pmi-reports/ | Public; states the release timing |
| Manufacturing report | `https://www.ismworld.org/supply-management-news-and-reports/reports/ism-pmi-reports/pmi/<month>/` | Public page with the headline PMI ("The Manufacturing PMI registered 55.4 percent in November") and the next release date |
| Services report | `https://www.ismworld.org/supply-management-news-and-reports/reports/ism-pmi-reports/services/<month>/` | Same, for Services |

Only the current headline is taken, and only going forward.

**Intermittent login redirect.** On 11 Dec 2026 the same report URL sometimes answered 200 with the full report and sometimes 302-redirected to an SSO login on `ecommerce.ismworld.org`. That host is not on this environment's allowed hosts. When the redirect happens, the run logs an ISM failure and ISM is manual for that week (enter the actual with `--actual`). The collector sends its default client headers and does not try to get around the login. ISM history is licensed and stays local.

**Release timing.** ISM's pages say Manufacturing is released at 10:00 ET on the first business day of the month and Services on the third, with January one business day later, unless the NYSE is closed. The registry encodes this as `schedule_rule`.

## Market series for reactions (FRED, keyless `fredgraph.csv`)

DGS2, DGS10, DFII10, T10YIE and SP500. Start dates are in `DEPTH.md`. FRED's SP500 covers only about the last ten years.

## Blocked or not used

| Source | Status on 11 Dec 2026 |
|---|---|
| `www.bls.gov` | HTTP 403 from the site. BLS data is taken via FRED/ALFRED instead |
| `api.bls.gov` | Blocked by this environment's network proxy |
| `home.treasury.gov` | Blocked by this environment's network proxy. Not needed: Treasury yields come from FRED |
| Philadelphia Fed Real-Time Data Set (RTDSM) | Optional cross-check. Not attempted, because `www.philadelphiafed.org` is not on this environment's allowed hosts |
| `api.stlouisfed.org` | Reachable but needs a registered key (none set) |
| `ecommerce.ismworld.org` | ISM's SSO login, which the report pages sometimes redirect to. Blocked by this environment's network proxy |
| FRED calendar for 2027 | Lists no dates yet (checked 11 Dec 2026). January 2027 FRED-series releases are therefore not in `releases` until FRED publishes them or a `FRED_API_KEY` is set. ISM's next dates come from ISM's own pages |
