# Licence for the data and documents

The tables in `data/` (except `data/external/`, `data/reference/` and `data/ai/`), everything in `output/` except `output/ai_*`, and the documents are licensed under
Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/).
The code in `scripts/` and `tests/` is under the MIT licence (`LICENSE`).

Third-party material keeps its own terms:

| File | Source | Terms |
|---|---|---|
| `data/external/noaa_billion_dollar_disasters_1980_2024.csv` | NOAA National Centers for Environmental Information, accession 0209268 | US government work, public domain |
| `data/reference/us_cpi_u.csv` | US Bureau of Labor Statistics, series CPIAUCNS, via FRED | US government work, public domain |
| `data/ai/*.csv`, `output/ai_*` | Our work, keyed to incident numbers and report links from the AI Incident Database (Responsible AI Collaborative) | CC BY-SA 4.0, as the database requires |
| `data/reference/fx_per_usd.csv`, `world_gdp_nominal_usd.csv` | World Bank, series PA.NUS.FCRF and NY.GDP.MKTP.CD. The Taiwan dollar is from the Federal Reserve, series AEXTAUS, via FRED | CC BY 4.0; public domain |

Output losses for national banking crises are taken from Laeven and Valencia, IMF Working Paper 26/94, and converted by us. IMF terms
allow non-commercial use with attribution; check them before using those rows commercially.

Short quotations in the `quote` columns belong to their publishers and are included to show where each number came from.

`output/external_tails.csv` holds summary statistics computed from data sets that are not redistributed here
(EM-DAT, DefiLlama, Wheatley and others' nuclear events, US Federal Railroad Administration). Get them from their
publishers; `scripts/external_tails.py --fetch` has the addresses. EM-DAT is free for non-commercial use only.
