# Incident losses

What large incidents have cost, on one consistent basis: cyberattacks, software failures, blackouts, transport and industrial accidents,
nuclear accidents, financial crises, fraud, epidemics, harmful products and terrorism. It was compiled as a reference for estimating
losses from AI incidents, which have little history of their own.

Version 1.2, December 2026: **430 records, 1,132 published figures with quotes and links, and our own build-up of each loss** in 2025 US dollars.

- Every record follows the same cost rules, whatever the field. They are on one page in [docs/method.md](docs/method.md).
- Each incident has two totals: what it cost **those harmed**, and what it cost **society** after leaving out what somebody else gained.
- Deaths are counted separately, and one adjustable model prices them. No other price on lives is hidden inside a loss.
- Published totals are stored as published and compared with ours. Where a published figure measures one cost directly, we use it for that cost and say so.
- Prevention spending is kept apart from losses. Feared events that turned out small are included.

## What the numbers include

| | Air France 447 (2009) | Texas blackout (2021) | California electricity crisis (2000) |
|---|---|---|---|
| **Loss to those harmed** | $0.36B: aircraft, search, lawyers | $26.7B: freeze damage, lost output, price rises | $45.2B: nearly all overcharging |
| **Loss to society** | $0.36B | $18.7B, without the price rises | $1.6B, because sellers gained the rest |
| Deaths | 228 | 210 | unknown |
| **Those harmed, with lives at $5.0M** | $1.5B | $27.7B | $45.2B |
| Shown beside the loss | $0.9B paid to families | | |

Payments to victims and families are never counted, because the deaths are priced separately. Insurance totals for air crashes consist mostly of such payments.

## What the data show

![How often losses of each size happened](output/charts/exceedance.png)

**How rare the biggest ones are.** Recorded incidents worldwide that started in 2000 to 2025. Nobody has listed every loss of $1B, so the counts are too low.

| Loss to those harmed | $1B or more | $10B or more | $100B or more | $1T or more |
|---|---|---|---|---|
| Accidents, failures and attacks | 63 (2.4 a year) | 13 (1 every 2 years) | 2 (1 every 13 years) | 0 |
| Fraud, misconduct and harmful products | 30 (1.2 a year) | 7 (1 every 4 years) | 0 | 0 |
| Financial crises and trading failures | 25 (1 a year) | 21 (1 every 1.2 years) | 6 (1 every 4 years) | 1 |
| Epidemics | 12 (1 every 2 years) | 6 (1 every 4 years) | 2 | 1 |

**What moves the answer.** The first two rows together, under other choices:

| Choice | $1B or more | $10B or more | $100B or more |
|---|---|---|---|
| Loss to those harmed | 93 | 20 | 2 |
| Loss to society | 71 | 12 | 2 |
| Loss to those harmed, with lives at $5.0M | 113 | 24 | 2 |
| Every cost at its low value | 75 | 12 | 1 |
| Every cost at its high value | 116 | 32 | 2 |
| Without failures that weather or an earthquake set off or drove | 81 | 14 | 1 |
| Without payments by banks and advisers to victims of fraud | 92 | 19 | 2 |
| Long-running frauds dated by their start, not by their discovery | 88 | 16 | 2 |
| September 11 without the wider loss of output | 93 | 20 | 1 |

The two of $100B or more are Fukushima and September 11. September 11 is that large only because of lost output, mostly from fear of flying and travelling; its direct costs were about $64B. So the count above $100B is one or two, depending on a single choice.

**The tail is heavy.** Above $10B, each tenfold increase in size makes an accident, attack, fraud or product harm about ten times rarer
(Pareto exponent 1.00, 90% interval 0.75 to 1.39, 20 incidents; 0.92 to 1.06 under the other choices for single disputed amounts and dates). Outside lists that are close to complete give
similar exponents: 0.99 for US weather disasters, 1.18 for natural disasters worldwide, 0.80 for nuclear accidents, 1.0 for cryptocurrency thefts. At an exponent near 1 the
average loss depends mostly on the largest event that can happen, so a past average says little about the future.

**Losses with a physical limit have a thinner tail.** Damage to trains and track in US rail accidents has an exponent of about 2: ten times larger is a hundred times rarer.

**Trillion-dollar losses came from contagion.** Covid-19 ($15.2T) and the 2007-09 financial crisis ($13.4T) are 90 percent of
everything recorded since 2000. Both figures are shortfalls of national output against a forecast, which is a wider measure than the repair and interruption costs of most other records.

**No recorded cyberattack is well above $10B.** The largest is NotPetya at $12.4B ($3.0B to $22.3B). 78 percent of that is profit lost by customers of the companies hit, from one study with a wide error; a quarter less there puts it below $10B.
Its cost to society, about $4.4B, rests on our assumption that rivals gained three quarters of what those customers lost. No other cyber or software incident reaches $10B.

**No AI incident with a central estimate above $1B is shown to have depended mainly on AI.** Two that large involved it: the Binance theft of October 2026 ($6.1B), where a tampered copy of an internal AI tool was one step,
and the Dutch childcare benefits scandal ($2.8B), where a model had picked at most 12 percent of the victims. The largest loss from an AI system's own error is Zillow's house-buying model, about $0.7B, part of which home sellers gained.

![The largest losses](output/charts/largest.png)

## Where familiar incidents fall

Rank is among the 93 accidents, attacks, frauds and harmful products of $1B or more that started in 2000 to 2025.

| Incident | Those harmed | Society | Those harmed, with lives at $5.0M | Rank |
|---|---|---|---|---|
| Texas blackout, 2021 | $26.7B | $18.7B | $27.7B | 7 |
| Boeing 737 MAX, two crashes and the grounding | $22.6B | $16.9B | $24.4B | 8 |
| NotPetya cyberattack, 2017 | $12.4B | $4.4B | $12.4B | 19 |
| US and Canada blackout, 2003 | $12.1B | $12.1B | $12.5B | 20 |
| CrowdStrike outage, 2024 | $8.2B | $5.5B | $8.2B | 26 |
| National blackout of about a day (Italy 2003, Türkiye 2015, Spain and Portugal 2025, Chile 2025) | $0.5B to $1.0B | the same | $0.5B to $1.0B | below $1B |
| Air France 447, 2009 | $0.36B | $0.36B | $1.5B | below $1B |
| Typical airliner crash with 100 or more deaths (median of five drawn at even steps from a list of 46) | $0.02B | $0.02B | $0.7B | below $1B |

## Losses in AI incidents

[docs/ai-losses.md](docs/ai-losses.md) covers AI in detail. We read the reports behind all 1,899 entries in the [AI Incident Database](https://incidentdatabase.ai), which holds no loss amounts, and searched for large losses it does not list.

| | Losses |
|---|---|
| Single losses with an amount, where a court, the police, the company or a technical analysis says that AI was used | 88 |
| $1M or more | 35 |
| $10M or more | 23 |
| $100M or more | 8 |
| $1B or more | 2 |

Only 9% of the database's incidents have a known loss amount. Each loss in `data/ai/` says what the AI did, how well that is supported, and whether more than half of the money depended on it.

## Published figures against ours

![Published totals against ours](output/charts/external_vs_ours.png)

For 18 incidents the published total and ours share no source. The published one is more than ten times ours for 10 of them, 8 of which are cyber incidents, mostly worms priced by vendors without a published method.
This shows how weak those estimates are. It does not show that published losses are inflated in general. For the other 73 incidents our figure uses the published one or its sources, or we have not checked, so the agreement there (median 1.1) proves little. Common reasons for a gap:

| Reason | Example |
|---|---|
| Pricing deaths and quality of life | US opioids: $504B for 2015, then $2.7T for 2023. In constant dollars, 65% of the growth comes from newly pricing lost quality of life, 23% from more deaths, 9% from market costs and 3% from a higher price per life |
| Priced deaths that were not recorded deaths | Ebola 2014: $53B published, about $7.9B measured. The priced deaths imply about 64,000 people; 11,310 deaths were recorded |
| Forecasts that were never replaced by a count | MyDoom worm: $38.5B from an unpublished vendor model |
| Multiplying records by an average cost per record | MOVEit: $15.8B |
| Adding fines, settlements or falls in market value | Transfers, or expectations about the future |
| Broad output multipliers | Texas blackout 2021: $80B to $130B published, $26.7B here |

[docs/method.md](docs/method.md) explains why the central value of an average adult death is $5.0M when the US Department of Transportation uses $14.2M. Every total is given at $2.1M, $5.0M and $14.2M.

## Feared events and prevention

[docs/nonevents.md](docs/nonevents.md) covers Y2K and others: what was forecast, what was spent, what happened, and whether prevention
or a wrong forecast explains the gap.

## Limits

- **Coverage.** The aim is every incident of $1B or more since 2000 and $10B or more since 1970. It is not reached. `data/known_missing.csv` lists 141 known
  omissions. The weakest areas are fraud in Asia, Latin America, Africa and the Gulf, animal disease, failed IT projects, medical product claims, and ransomware at organisations that do not publish costs.
- **Do not estimate frequency below $1B.** Smaller incidents are here because they are well known or useful comparisons.
- **Incidents near a threshold can fall on either side.** 18 of the 93 above $1B have a low estimate below it, and 23 below it have a high estimate above it.
- **Unmeasured costs.** 71 records have a cost that surely exists and that nobody measured. `missing_parts` names it. The list is not complete: the cost of fighting some fires, for example, is only mentioned in the notes. For talc, Roundup, JUUL and social media only the legal cost is counted, because the harm is disputed or unmeasured.
- **Judgement.** Of the 854 amounts inside the losses, 121 are assumptions and 163 adjust a published figure. Many of the 352 marked `calculated` also contain an assumed quantity, such as a margin. `origin` and `basis` say which. Low and high are judgements, not statistical intervals.
- **Sources.** 163 of the 1,132 published figures were seen only in a search extract and are marked `snippet`; check them before quoting. For incidents of $8B or more, all but a few of the figures added in this version were then opened at the source.
- **Banking crises** use output lost against trend, from one IMF database. Not all of that loss was caused by the crisis.
- The research and most of the writing were done by AI agents (Claude) with scripted checks, and reviewed by a second AI model (GPT-6.3-Astra). No outside expert has reviewed it.

## What changed in version 1.2

Version 1.1 used different rules in different fields: it left out payments for deaths in air crashes but used settlements to measure illness, and it counted some lost sales as loss. All records were rebuilt.
Totals changed by more than a factor of two for 46 records. The counts hardly moved: 94, 20 and 2 before, 93, 20 and 2 now. That hides changes in both directions: 10 incidents entered the group above $1B and 11 left it. The largest changes:

| Incident | 1.1 | 1.2 | Why |
|---|---|---|---|
| Boeing 737 MAX | $0.2B | $22.6B | The grounding of the faulty type counts, as a recall does |
| UK payment protection insurance | $81.2B | $22.0B | Refunded money is no longer a loss |
| China peer-to-peer lending | $144B | $91.6B | Uses what was still owed in 2021, not the first figure |
| African swine fever, China | $73.0B | $167B | Adds what shoppers overpaid, which surviving farms gained |
| Enron | $58.1B | $28.5B | Final payments to creditors found, and claims for the same debt counted once |
| Social media and youth harm | $17.4B | $0.5B | Settlements do not measure the harm, so only the legal cost is left |

## Use

```
data/       source tables: incidents, components, external_estimates, scope_tests, mitigation_programs, predicted_outcomes, known_missing, existing_datasets
            data/ai: AI losses, their published amounts, and the result for each AI Incident Database entry
output/     computed: incident_losses.csv, reconciliation.csv, incidents.sqlite, analysis.md, ai_losses_2025usd.csv, ai_analysis.md, charts
scripts/    validate, build, analyze, ai_losses, external_tails, charts, import_jsonl
docs/       method, table definitions, AI losses, non-events, how to update
```

Start with `output/incident_losses.csv`: `economic_central` is the loss to those harmed, `society_central` the loss to society, and `total_central` and `society_total_central` add lives. To recompute after a change (Python 3.11 or later; charts and outside data need [uv](https://docs.astral.sh/uv/)):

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
