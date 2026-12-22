# Incident losses

What large incidents have cost, on one consistent basis: cyberattacks, software failures, blackouts, transport and industrial accidents,
nuclear accidents, financial crises, fraud, epidemics, harmful products and terrorism. It was compiled as a reference for estimating
losses from AI incidents, which have little history of their own.

Version 1.1, December 2026: **430 records, 903 published loss figures with quotes and links, and our own build-up of each loss** in 2025 US dollars.

- Published totals are stored as published and never used directly. Each is compared with a total built from its parts.
- Deaths are counted separately. No price on lives is hidden inside a loss figure; one adjustable model prices them.
- Prevention spending is kept apart from losses.
- Feared events that turned out small are included, with what was forecast and what was spent.

## What the data show

![How often losses of each size happened](output/charts/exceedance.png)

**How rare the biggest ones are.** Incidents worldwide that started in 2000 to 2025, economic loss without a price on lives:

| | $1B or more | $10B or more | $100B or more | $1T or more |
|---|---|---|---|---|
| Accidents, failures and attacks | 63 (2.4 a year) | 13 (1 every 2 years) | 2 (1 every 13 years) | 0 |
| Fraud, misconduct and harmful products | 31 (1.2 a year) | 7 (1 every 4 years) | 0 | 0 |
| Financial crises and trading failures | 26 (1 a year) | 22 (1 every 1.2 years) | 6 (1 every 4 years) | 1 |
| Epidemics | 11 (1 every 2.4 years) | 4 (1 every 6.5 years) | 1 | 1 |

Counts of $1B to $10B are a floor, because smaller incidents are easier to miss.

**The tail is heavy.** Above $10B, each tenfold increase in size makes an accident, attack, fraud or product harm roughly nine times rarer
(Pareto exponent 0.96, 90% interval 0.72 to 1.32, 20 incidents). Outside lists that are close to complete give
similar exponents: 0.99 for US weather disasters, 1.18 for natural disasters worldwide, 0.80 for nuclear accidents, 1.0 for cryptocurrency thefts. At an exponent near 1 the
average loss depends mostly on the largest event that can happen, so a past average says little about the future.

**Losses with a physical limit have a thinner tail.** Damage to trains and track in US rail accidents has an exponent of about 2: ten times larger is a hundred times rarer.
Losses that spread through a network, a market or a population do not have that limit.

**Trillion-dollar losses came from contagion.** Covid-19 ($14.6T) and the 2007-09 financial crisis ($13.4T) are 90 percent of
everything recorded since 2000. No single accident or attack passed $200B on our central estimate.

**Cyber is smaller than its reputation.** The largest cyberattack is NotPetya at $6.3B ($1.8B to $15.3B). No cyber or software incident reaches $10B.

**No AI incident of $1B or more was mainly caused by AI.** Two that large involved it: the Dutch childcare benefits scandal ($8.9B), where a model chose which families to check, and the
Binance theft of October 2026 ($3.3B after recoveries), where attackers used an internal AI tool in one step. The largest loss from an AI system's own error is Zillow's house-buying model, about $0.5B.

![The largest losses](output/charts/largest.png)

## Where familiar incidents fall

Rank is among the 94 accidents, attacks, frauds and harmful products of $1B or more that started in 2000 to 2025. Deaths are not priced in the loss.

| Incident | Loss | Rank |
|---|---|---|
| Texas blackout, 2021 | $33.3B | 7 |
| US and Canada blackout, 2003 | $11.2B | 20 |
| CrowdStrike outage, 2024 | $8.2B | 24 |
| NotPetya cyberattack, 2017 | $6.3B | 30 |
| National blackout of about a day (Italy 2003, Spain and Portugal 2025, Türkiye 2015, Chile 2025) | $0.5B to $1.3B | 85 or below |
| Costliest single airliner crash in the set (Pan Am 103, 1988) | $0.7B | below $1B |
| Typical airliner crash with 100 or more deaths (median of five drawn at even steps from a list of 46) | $36M | below $1B |

Airliner crashes look much larger in insurance figures, because most of the insured amount is payment for deaths. With lives priced at $5.0M, the typical crash is about $0.7B.
The two Boeing 737 MAX crashes cost about $0.2B; the grounding that followed cost about $25B and is recorded separately as a response.

## Losses in AI incidents

[docs/ai-losses.md](docs/ai-losses.md) covers AI in detail. We read the reports behind all 1,899 entries in the [AI Incident Database](https://incidentdatabase.ai), which holds no loss amounts, and searched for large losses it does not list.

| | Losses |
|---|---|
| Single losses with an amount, where AI use is more than a suspicion | 140 |
| $1M or more | 36 |
| $10M or more | 22 |
| $100M or more | 7 |
| $1B or more | 2 |

Only 9% of the database's incidents have a known loss amount. Each loss in `data/ai/` says what the AI did, how well that is supported, and whether about the same loss was likely without it.

## Published figures against ours

![Published totals against ours](output/charts/external_vs_ours.png)

For incidents of $100M or more there are 147 published total-cost figures. The median is 1.4 times our total, and 1.8 times when the figure
contains a price on lives. The spread matters more than the median: 25 of the 147 are more than ten times ours.
Common reasons:

| Reason | Example |
|---|---|
| Pricing deaths and quality of life | US opioids: $504B for 2015, then $2.7T for 2023. In constant dollars, 65% of the growth comes from newly pricing lost quality of life, 23% from more deaths, 9% from market costs and 3% from a higher price per life |
| Priced deaths that were not recorded deaths | Ebola 2014: $53B published, about $6B measured. The priced deaths imply about 64,000 people; 11,310 deaths were recorded |
| Forecasts that were never replaced by a count | MyDoom worm: $38.5B from an unpublished vendor model |
| Multiplying records by an average cost per record | MOVEit: $15.8B |
| Adding fines, settlements or falls in market value | Transfers, or expectations about the future |
| Broad output multipliers | Texas blackout 2021: $80B to $130B published, about $28B here in the same dollars |

[docs/method.md](docs/method.md) has the cost model, including why the central value of an average adult death is $5.0M when the US Department of Transportation uses $14.2M.
Every total is given at $2.1M, $5.0M and $14.2M. The choice adds up to 35 incidents to the $1B count and hardly changes the shape of the tail.

## Feared events and prevention

[docs/nonevents.md](docs/nonevents.md) covers Y2K and others: what was forecast, what was spent, what happened, and whether prevention
or a wrong forecast explains the gap.

## Limits

- **Coverage.** The aim is every incident of $1B or more since 2000 and $10B or more since 1970. It is not reached. `data/known_missing.csv` lists 141 known
  omissions. The weakest areas are fraud in Asia, Latin America, Africa and the Gulf, animal disease, failed IT projects, medical product claims, and ransomware at organisations that do not publish costs.
- **Do not estimate frequency below $1B.** Smaller incidents are here because they are well known or useful comparisons.
- **Judgement.** Close to half of the 717 loss components rest partly on an assumption. The `basis` column says which. Low and high are judgements, not statistical intervals.
- **Sources.** 862 of the 903 published figures were read in the source. The other 41 were seen only in a search extract and are marked `snippet`; check them before quoting.
- **Banking crises** use output lost against trend, from one IMF database. Not all of that loss was caused by the crisis.
- The research and most of the writing were done by AI agents (Claude) with scripted checks. The main error found in review was counting insurers' payments for deaths as part of the loss in transport and building accidents. The affected records were corrected in this version.

## Use

```
data/       source tables: incidents, components, external_estimates, mitigation_programs, predicted_outcomes, known_missing, existing_datasets
            data/ai: AI losses, their published amounts, and the result for each AI Incident Database entry
output/     computed: incident_losses.csv, reconciliation.csv, incidents.sqlite, analysis.md, ai_losses_2025usd.csv, ai_analysis.md, charts
scripts/    validate, build, analyze, ai_losses, external_tails, charts, import_jsonl
docs/       method, table definitions, AI losses, non-events, how to update
```

Start with `output/incident_losses.csv`. To recompute after a change (Python 3.11 or later; charts and outside data need [uv](https://docs.astral.sh/uv/)):

```
python3 scripts/validate.py && python3 scripts/build.py && python3 scripts/analyze.py && python3 scripts/ai_losses.py
uv run scripts/external_tails.py --fetch
uv run scripts/charts.py
python3 -m unittest discover tests
```

To use another value of life, edit `data/cost_model.toml` and rebuild.

Corrections and missing incidents are welcome as issues or pull requests. See [docs/updating.md](docs/updating.md).

## Other data sets

No public data set covers these fields with comparable losses. `data/existing_datasets.csv` reviews 49 of them, with licences. The most useful are
[EM-DAT](https://www.emdat.be) (disasters; only 3% of technological events have a loss), Wheatley and others' nuclear accidents,
[NOAA billion-dollar disasters](https://www.ncei.noaa.gov/access/billions/), PHMSA pipeline incidents, Laeven and Valencia's banking crises, and [DefiLlama](https://defillama.com/hacks) crypto thefts.

## Licence

Code: MIT. Data and documents: CC BY 4.0, except third-party files. See [LICENSE-data.md](LICENSE-data.md).
