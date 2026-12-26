# SBIR / STTR & Open Federal Grants Feed (`2026-12-26`)

Open-source keyless Python harvester and verified 50-opportunity sample dataset of active U.S. federal **SBIR/STTR non-dilutive grants**, **Broad Agency Announcements (BAAs)**, and **small-business-eligible solicitations** sourced directly from the official `api.grants.gov` and `api.usaspending.gov` REST APIs.

- **Live interactive search & filter:** [https://bm17-bidpulse.pages.dev/](https://bm17-bidpulse.pages.dev/)
- **Free 50-opportunity sample CSV:** [`data/open_grants_sample_50_2026-12-26.csv`](data/open_grants_sample_50_2026-12-26.csv)
- **Open-source stdlib harvester:** [`grants_gov_harvester.py`](grants_gov_harvester.py) (zero API keys, zero pip dependencies)

## Verified `2026-12-26` Snapshot Coverage

| Metric | Live Count |
| :--- | ---: |
| Active federal opportunities indexed (`open_grants_2026-12-26.json`) | **240** |
| Active SBIR & STTR opportunities | **8** |
| Broad Agency Announcements (BAA / RFP) | **80** |
| Distinct top-level federal agencies | **12** |
| 2026 USAspending SBIR/STTR contract awards tracked | **40** (`$2,307,011,091`) |
| Curated free sample CSV in this repo | **50 rows** |

## Live Preview (Top Curated Opportunities)

| Opportunity ID | Agency | Tags | Ceiling / Pool | Close Date | Title |
| :--- | :--- | :--- | ---: | :--- | :--- |
| [`364409`](https://www.grants.gov/search-results-detail/364409) | DOE | SBIR , STTR , BAA / RFP , Small Business , Tech & R&D , Energy | $4,815,093 | 2027-01-19 | Solid fuel Oxidation Leveraging Increased power and energy Density by... |
| [`359669`](https://www.grants.gov/search-results-detail/359669) | HHS | SBIR , STTR , Small Business , Health & Bio | See NOFO | 2029-04-05 | SBIR/STTR Commercialization Readiness Pilot (CRP) Program (Parent SB1... |
| [`359671`](https://www.grants.gov/search-results-detail/359671) | HHS | SBIR , STTR , Small Business , Tech & R&D , Health & Bio | See NOFO | 2027-04-05 | NIH, CDC and FDA Small Business Innovation Research Grant (Parent SBIR... |
| [`359757`](https://www.grants.gov/search-results-detail/359757) | HHS | SBIR , STTR , Small Business , Tech & R&D , Health & Bio | See NOFO | 2027-04-05 | NIH Small Business Technology Transfer Grant (Parent STTR [R41/R42]... |
| [`359758`](https://www.grants.gov/search-results-detail/359758) | HHS | SBIR , STTR , Small Business , Tech & R&D , Health & Bio | See NOFO | 2029-04-05 | NIH Small Business Innovation Research (SBIR) Phase IIB Strategic... |
| [`362576`](https://www.grants.gov/search-results-detail/362576) | HHS | SBIR , STTR , Small Business , Health & Bio | See NOFO | 2029-09-05 | Small Business Transition Grant for New Entrepreneurs (Parent R43/R44... |
| [`362577`](https://www.grants.gov/search-results-detail/362577) | HHS | SBIR , STTR , Small Business , Health & Bio | See NOFO | 2029-09-05 | Small Business Transition Grant for New Entrepreneurs (Parent R41/R42... |
| [`363967`](https://www.grants.gov/search-results-detail/363967) | HHS | SBIR , Small Business , Tech & R&D , Health & Bio | $287,500 | 2027-02-01 | Small Business Innovation Research Program (SBIR) Phase II |
| [`356612`](https://www.grants.gov/search-results-detail/356612) | DOD | Small Business , Tech & R&D , Defense | $500,000,000 pool | 2034-09-30 | Fundamental Research to Counter Weapons of Mass Destruction |
| [`339594`](https://www.grants.gov/search-results-detail/339594) | NSF | BAA / RFP , Tech & R&D | $250,000,000 pool | 2027-07-28 | Faculty Early Career Development Program (CAREER) |
| [`356561`](https://www.grants.gov/search-results-detail/356561) | TREAS | BAA / RFP | $120,153,261 | 2027-10-31 | RESTORE Act Direct Component - Non-Construction Activities |
| [`356562`](https://www.grants.gov/search-results-detail/356562) | TREAS | BAA / RFP | $120,153,261 | 2027-10-31 | RESTORE Act Direct Component – Construction and Real Property... |

## Quickstart: Run the Keyless Harvester Yourself

Requires only Python 3.9+ (standard library only, no API keys required):

```bash
python3 grants_gov_harvester.py --keyword SBIR --rows 50 --out sbir_open.csv
python3 grants_gov_harvester.py --eligibilities 23 --statuses posted --rows 100 --out small_biz_grants.json
```

## Full Q1 Non-Dilutive Grant Pack & Weekly Agency Bid Alerts

Need the full `240`-row enriched CSV/JSON pack (with agency contacts, funding ceilings, CFDA/ALN codes, cost-sharing flags, and USAspending small-business benchmark awards) or weekly filtered Monday agency delta alerts?

- **Interactive Search + Full Q1 Pack (`$79` one-time) & Weekly Bid Alerts (`$99/mo`, 1-click cancel):** [https://bm17-bidpulse.pages.dev/](https://bm17-bidpulse.pages.dev/)

## Non-Government Disclosure (`FTC 16 CFR 461.2`)

BidPulse Intelligence is an independent commercial data aggregator operated by **Silent Directive LLC**. It is **not** affiliated with, endorsed by, sponsored by, or acting on behalf of Grants.gov, the U.S. Small Business Administration (SBA), USAspending.gov, or any federal, state, or local government agency. All underlying federal solicitations and award notices are publicly available free of charge directly at [Grants.gov](https://www.grants.gov/) and [USAspending.gov](https://www.usaspending.gov/).
