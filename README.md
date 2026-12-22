# Incident losses

What large incidents have cost, on one consistent basis: cyberattacks, software failures, blackouts, transport and industrial accidents,
nuclear accidents, financial crises, fraud, epidemics, harmful products and terrorism. It was compiled as a reference for estimating
losses from AI incidents, which have little history of their own.

Version 1, December 2026: **423 records, 778 published loss figures with quotes and links, and our own build-up of each loss** in 2025 US dollars.

- Published totals are stored as published and never used directly. Each is compared with a total built from its parts.
- Deaths are counted separately. No price on lives is hidden inside a loss figure; one adjustable model prices them.
- Prevention spending is kept apart from losses.
- Feared events that turned out small are included, with what was forecast and what was spent.

## What the data show

![How often losses of each size happened](output/charts/exceedance.png)

**How rare the biggest ones are.** Incidents worldwide that started in 2000 to 2025, economic loss without a price on lives:

| | $1B or more | $10B or more | $100B or more | $1T or more |
|---|---|---|---|---|
| Accidents, failures and attacks | 67 (2.6 a year) | 13 (1 every 2 years) | 2 (1 every 13 years) | 0 |
| Fraud, misconduct and harmful products | 31 (1.2 a year) | 7 (1 every 4 years) | 0 | 0 |
| Financial crises and trading failures | 26 (1 a year) | 22 (1 every 1.2 years) | 6 (1 every 4 years) | 1 |
| Epidemics | 11 (1 every 2.4 years) | 4 (1 every 6.5 years) | 1 | 1 |

Counts of $1B to $10B are a floor, because smaller incidents are easier to miss.

**The tail is heavy.** Above $10B, each tenfold increase in size makes an accident, attack, fraud or product harm roughly nine times rarer
(Pareto exponent 0.96, 90% interval 0.73 to 1.31, 20 incidents). Outside lists that are close to complete give
similar exponents: 0.99 for US weather disasters, 1.18 for natural disasters worldwide, 0.80 for nuclear accidents, 1.0 for cryptocurrency thefts. At an exponent near 1 the
average loss depends mostly on the largest event that can happen, so a past average says little about the future.

**Losses with a physical limit have a thinner tail.** Damage to trains and track in US rail accidents has an exponent of about 2: ten times larger is a hundred times rarer.
Losses that spread through a network, a market or a population do not have that limit.

**Trillion-dollar losses came from contagion.** Covid-19 ($14.6T) and the 2007-09 financial crisis ($13.4T) are 90 percent of
everything recorded since 2000. No single accident or attack passed $200B on our central estimate.

**Cyber is smaller than its reputation.** The largest cyberattack is NotPetya at $6.3B ($1.8B to $15.3B). No cyber or software incident reaches $10B.

**No AI incident reaches $1B.** The largest loss tied to one automated decision system is Zillow's house-buying programme, about
$0.5B, which was a conventional pricing model. US victims reported $0.9B of AI-related fraud to the FBI in 2025, spread over 22,364 complaints.
The Binance theft of October 2026 ($3.3B after recoveries) is recorded as cyber. The attackers used an internal AI tool in one step of the intrusion.

![The largest losses](output/charts/largest.png)

## Published figures against ours

![Published totals against ours](output/charts/external_vs_ours.png)

For incidents of $100M or more there are 143 published total-cost figures. The median is 1.4 times our total, and 1.8 times when the figure
contains a price on lives. The spread matters more than the median: 24 of the 143 are more than ten times ours.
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
Every total is given at $2.1M, $5.0M and $14.2M. The choice adds up to 23 incidents to the $1B count and hardly changes the shape of the tail.

## Feared events and prevention

[docs/nonevents.md](docs/nonevents.md) covers Y2K and others: what was forecast, what was spent, what happened, and whether prevention
or a wrong forecast explains the gap.

## Limits

- **Coverage.** The aim is every incident of $1B or more since 2000 and $10B or more since 1970. It is not reached. `data/known_missing.csv` lists 141 known
  omissions. The weakest areas are fraud in Asia, Latin America, Africa and the Gulf, animal disease, failed IT projects, medical product claims, and ransomware at organisations that do not publish costs.
- **Do not estimate frequency below $1B.** Smaller incidents are here because they are well known or useful comparisons.
- **Judgement.** About a third of the 617 loss components rest partly on an assumption. The `basis` column says which. Low and high are judgements, not statistical intervals.
- **Sources.** 622 of the 778 published figures were read in the source. The other 156 were seen only in a search extract and are marked `snippet`; check them before quoting.
- **Banking crises** use output lost against trend, from one IMF database. Not all of that loss was caused by the crisis.
- The research and most of the writing were done by AI agents (Claude) with scripted checks. A random sample of 36 published figures was checked again: 24 sources could be read and all 24 contained the figure. The other 12 refused an automated request.

## Use

```
data/       source tables: incidents, components, external_estimates, mitigation_programs, predicted_outcomes, known_missing, existing_datasets
output/     computed: incident_losses.csv, reconciliation.csv, incidents.sqlite, analysis.md, charts
scripts/    validate, build, analyze, external_tails, charts, import_jsonl
docs/       method, table definitions, non-events, how to update
```

Start with `output/incident_losses.csv`. To recompute after a change (Python 3.11 or later; charts and outside data need [uv](https://docs.astral.sh/uv/)):

```
python3 scripts/validate.py && python3 scripts/build.py && python3 scripts/analyze.py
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
