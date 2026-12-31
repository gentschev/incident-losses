# Incident losses

What large incidents have cost, on one consistent basis: cyberattacks, software failures, blackouts, transport and industrial accidents,
nuclear accidents, financial crises, fraud, epidemics, harmful products and terrorism. It was compiled as a reference for estimating
losses from AI incidents, which have little history of their own.

Version 1.4, December 2026: **430 records, 1,132 published figures with quotes and links, and our own build-up of each loss** in 2025 US dollars.

- Every record follows the same cost rules, whatever the field. They are on one page in [docs/method.md](docs/method.md).
- Each incident has two totals: what it cost **those harmed**, and what it cost **society** after leaving out what somebody else gained.
- Deaths are counted separately, and one adjustable model prices them. No other price on lives is hidden inside a loss.
- Published totals are stored as published and compared with ours. Where a published figure measures one cost directly, we use it for that cost and say so.
- Every amount can be recomputed. Each incident has a sheet in [output/incidents](output/incidents/README.md) with its formulas, inputs, sources and judgement calls.
- Prevention spending is kept apart from losses. Feared events that turned out small are included.

## What the numbers include

| | Air France 447 (2009) | Texas blackout (2021) | California electricity crisis (2000) |
|---|---|---|---|
| **Loss to those harmed** | $0.36B: aircraft, search, lawyers | $26.7B: freeze damage, lost output, price rises | $45.0B: nearly all overcharging |
| **Loss to society** | $0.36B | $18.7B, without the price rises | $1.6B, because sellers gained the rest |
| Deaths | 228 | 210 | unknown |
| **Those harmed, with lives at $5.0M** | $1.5B | $27.7B | $45.0B |
| Shown beside the loss | $0.9B paid to families | | |

Payments to victims and families are never counted, because the deaths are priced separately. Insurance totals for air crashes consist mostly of such payments.

## What the data show

**Read the counts as "at least this many that we found".** AI searches found these incidents, and no complete list exists to check them against. Do not use the counts as frequencies or to set a price for insurance. The estimates for single incidents are the more useful part.

![Losses found, by size](output/charts/exceedance.png)

**Events found, by size.** Single events worldwide that started in 2000 to 2025.

| Loss to those harmed | $1B or more | $10B or more | $100B or more | $1T or more |
|---|---|---|---|---|
| Accidents, failures and attacks | 64 (2.5 a year) | 13 (1 every 2 years) | 2 (1 every 13 years) | 0 |
| Fraud, misconduct and harmful products | 19 (1 every 1.4 years) | 5 (1 every 5 years) | 0 | 0 |
| Financial crises and trading failures | 25 (1 a year) | 21 (1 every 1.2 years) | 6 (1 every 4 years) | 1 |
| Epidemics | 12 (1 every 2 years) | 5 (1 every 5 years) | 2 | 1 |

**Harms that ran for years are not in these counts**, because they have no one date. The largest are the US opioid epidemic ($1.6T, 1999 to 2023), asbestos in the United States ($146B), payment protection insurance in the UK ($24B) and Volkswagen's diesel engines ($22B).
[output/analysis.md](output/analysis.md) lists all 21 of $1B or more.

**What moves the answer.** The first two rows together, under other choices:

| Choice | $1B or more | $10B or more | $100B or more |
|---|---|---|---|
| Loss to those harmed | 83 | 18 | 2 |
| Loss to society | 66 | 12 | 2 |
| Loss to those harmed, with lives at $5.0M | 102 | 21 | 2 |
| Every cost at its low value | 66 | 11 | 1 |
| Every cost at its high value | 103 | 30 | 2 |
| Scaled to the size of the world economy in 2025 | 88 | 25 | 2 |
| With harms that ran for years and are dated 2000 to 2025 | 94 | 20 | 2 |
| Without failures that weather or an earthquake set off or drove | 71 | 12 | 1 |
| Without payments by banks and advisers to victims of fraud | 83 | 17 | 2 |
| Long-running frauds dated by their start, not by their discovery | 78 | 14 | 2 |
| September 11 without the wider loss of output | 83 | 18 | 1 |

The two of $100B or more are Fukushima and September 11. September 11 is that large only because of lost output, mostly from fear of flying and travelling; its direct costs were about $64B. So the count above $100B is one or two, depending on a single choice.

**A rough shape.** Among the 18 events of $10B or more, ten times larger is about nine times rarer (Pareto exponent 0.94, 90% interval 0.68 to 1.36; 0.84 to 1.08 under the other choices). Take this as a description of what we found and not as a forecast:
the interval covers chance alone. It leaves out incidents we never found, errors in single estimates, and assumptions that several estimates share. The exponent also depends on where the fit starts: 0.66 above $1B and 0.72 above $3B.
Outside lists that are close to complete are better evidence, and give 0.99 for US weather disasters, 1.18 for natural disasters worldwide, 0.80 for nuclear accidents and 1.0 for cryptocurrency thefts.
At an exponent near 1 the average loss depends mostly on the largest event that can happen, so a past average says little about the future.

**Losses with a physical limit have a thinner tail.** Damage to trains and track in US rail accidents has an exponent of about 2: ten times larger is a hundred times rarer.

**Trillion-dollar losses came from contagion.** Covid-19 ($15.2T) and the 2007-09 financial crisis ($13.5T) are 90 percent of
everything recorded in events since 2000. Both figures are shortfalls of national output against a forecast, which is a wider measure than the repair and interruption costs of most other records.

**No recorded cyberattack is well above $10B.** The largest is NotPetya at $12.3B ($3.1B to $22.4B). 78 percent of that is profit lost by customers of the companies hit, from one study with a wide error; a quarter less there puts it below $10B.
Its cost to society, about $4.3B, rests on our assumption that rivals gained three quarters of what those customers lost. No other cyber or software incident reaches $10B.
Three of the nine cyberattacks of $1B or more in 2000 to 2025 are worms (ILOVEYOU, Conficker and Blaster) whose loss is an assumed cost of cleaning one computer times a rough count. If that cost were 35 percent lower, all three would fall below $1B.

**No AI incident with a central estimate above $1B is shown to have depended mainly on AI.** Two that large involved it: the Binance theft of October 2026 ($6.1B), where a tampered copy of an internal AI tool was one step,
and the Dutch childcare benefits scandal ($2.8B), where a model had picked at most 12 percent of the victims. The largest loss from an AI system's own error is Zillow's house-buying model, about $0.7B, part of which home sellers gained.

![The largest losses](output/charts/largest.png)

## Where familiar incidents fall

Rank is among the 83 accidents, attacks, frauds and harmful products of $1B or more that started in 2000 to 2025.

| Incident | Those harmed | Society | Those harmed, with lives at $5.0M | Rank |
|---|---|---|---|---|
| Texas blackout, 2021 | $26.7B | $18.7B | $27.7B | 8 |
| Boeing 737 MAX, two crashes and the grounding | $23.3B | $17.6B | $25.1B | 9 |
| NotPetya cyberattack, 2017 | $12.3B | $4.3B | $12.3B | 16 |
| US and Canada blackout, 2003 | $12.1B | $12.1B | $12.5B | 17 |
| CrowdStrike outage, 2024 | $8.2B | $5.5B | $8.2B | 24 |
| National blackout of about a day (Italy 2003, Türkiye 2015, Spain and Portugal 2025, Chile 2025) | $0.2B to $1.3B | the same | $0.2B to $1.3B | only Italy is above $1B |
| Air France 447, 2009 | $0.36B | $0.36B | $1.5B | below $1B |
| Typical airliner crash with 100 or more deaths (median of five drawn at even steps from a list of 46) | $0.03B | $0.03B | $0.7B | below $1B |

## Losses in AI incidents

[docs/ai-losses.md](docs/ai-losses.md) covers AI in detail. We read the reports behind all 1,899 entries in the [AI Incident Database](https://incidentdatabase.ai), which has a loss amount for only three of them, and searched for large losses it does not list.

| | Losses |
|---|---|
| Single losses with an amount, where a court, the police, the company or a technical analysis says that AI was used | 86 |
| $1M or more | 34 |
| $10M or more | 22 |
| $100M or more | 8 |
| $1B or more | 2 |

Only 9% of the database's incidents have a known loss amount. Each loss in `data/ai/` says what the AI did, how well that is supported, and whether more than half of the money depended on it.

## Published figures against ours

![Published totals against ours](output/charts/external_vs_ours.png)

For 18 incidents the published total and ours share no source. The published one is more than ten times ours for 10 of them, 8 of which are cyber incidents, mostly worms priced by vendors without a published method.
This shows how weak those estimates are. It does not show that published losses are inflated in general. For the other 73 incidents our figure uses the published one or its sources, or we have not checked, so the agreement there (median 1.2) proves little. Common reasons for a gap:

| Reason | Example |
|---|---|
| Pricing deaths and quality of life | US opioids: $504B for 2015, then $2.7T for 2023. In constant dollars, 65% of the growth comes from newly pricing lost quality of life, 23% from more deaths, 9% from market costs and 3% from a higher price per life |
| Priced deaths that were not recorded deaths | Ebola 2014: $53B published, about $7.7B measured. The priced deaths imply about 64,000 people; 11,310 deaths were recorded |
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
- **Incidents near a threshold can fall on either side.** 17 of the 83 above $1B have a low estimate below it, and 20 below it have a high estimate above it.
- **Unmeasured costs.** 87 records have a cost that surely exists and that nobody measured. `missing_parts` names it. The list is not complete: the cost of fighting some fires, for example, is only mentioned in the notes. For talc, Roundup, JUUL and social media only the legal cost is counted, because the harm is disputed or unmeasured.
- **Judgement.** Of the 856 amounts inside the losses, 83 are assumptions and 135 adjust a published figure. Many of the 419 marked `calculated` also contain an assumed quantity, such as a margin. `origin` and `basis` say which. Of the 3,431 inputs behind the amounts, 2,553 have a source, 654 are our judgement and 224 are calculation steps. Low and high are judgements, not statistical intervals. Where neither a source nor a specific reason gave a range, a standard one is used.
- **Sources.** 163 of the 1,132 published figures and 572 of the 2,553 sourced inputs were seen only in a search extract and are marked `snippet`; check them before quoting. 64 sourced inputs have no link. Large incidents are no exception: 12 of the 18 events of $10B or more, and 52 of the 83 of $1B or more, use at least one such input in the central estimate. A check of 40 sourced inputs drawn at random from incidents of $1B or more found 39 that match the source and none that differ; one source could not be opened. That tests the copying, not the choice of inputs.
- **Banking crises** use output lost against trend, from one IMF database. Not all of that loss was caused by the crisis.
- The research and most of the writing were done by AI agents (Claude) with scripted checks, and reviewed by two other AI models (GPT-6.3-Astra and Gemini 4 Neon). No outside expert has reviewed it.

## What changed in version 1.4

After two outside AI models reviewed version 1.3:

- **The counts now hold single events only.** Harms that ran for years, such as opioid marketing or a defective drug, are listed separately. Before, some were dated by their start and others by a recall or lawsuit, so the $1.6T US opioid epidemic was left out of the counts by its date (1999) and nothing here said so. The main counts go from 94, 20 and 2 to 83, 18 and 2.
- **The "effect on the central loss" of each alternative was read again, all 551 of them, and 87 were corrected.** The old calculation changed one component and left the others as they were. CrowdStrike's total is divided between lost income and extra spending, so counting all of it as lost income seemed to add $2.8B when it adds nothing. The headline estimates did not depend on this.
- Loss to society is now marked "at least" for the six records in which a part of it is unknown.
- AI losses: Air Canada's chatbot is no longer coded as generative AI, because the tribunal had no information on its type. A Tesla crash whose only amount is our own allowance is no longer counted. Two Medicare frauds that may overlap are flagged, with the total without one of them.
- The Covid-19 sheet wrongly said that the central estimate includes the war in Ukraine. The forecast behind it is older than the war.
- Names of private people were removed from two records. One record has a new id for that reason: `tesla-autopilot-key-largo-2019`.
- No loss estimate changed.

Version 1.3 gave every amount a recorded formula and inputs. Version 1.2 rebuilt all records on one set of cost rules. The history of the repository has the details.

## How to redo an estimate

Open the sheet of the incident, for example [Grasberg](output/incidents/grasberg-mud-rush-2025.md) or [Fukushima](output/incidents/fukushima-daiichi-2011.md), or print it with `python3 scripts/workings.py fukushima-daiichi-2011`. It gives each formula, each input with its source, and each judgement call with what the other choice would do to the loss to those harmed.
To change an input, edit `data/inputs.csv`. If the amount then no longer follows from its formula, `python3 scripts/validate.py` says so and gives the new value for `data/components.csv`. Reasons for the rules that hold everywhere are in [docs/decisions.md](docs/decisions.md). Yearly series behind the Covid-19, opioid and asbestos records are in `data/workings/`.

## Use

```
data/       source tables: incidents, components (with formulas), inputs, judgements, external_estimates, scope_tests, mitigation_programs, predicted_outcomes, known_missing, existing_datasets
            data/workings: yearly series behind a few totals, each with its script
            data/ai: AI losses, their published amounts, and the result for each AI Incident Database entry
output/     computed: one sheet per incident in incidents/, incident_losses.csv, reconciliation.csv, incidents.sqlite, analysis.md, ai_losses_2025usd.csv, ai_analysis.md, charts
scripts/    validate, build, workings, analyze, ai_losses, external_tails, charts, import_jsonl
docs/       method, reasons for the rules (decisions), unit costs, table definitions, AI losses, non-events, how to update
```

Start with `output/incident_losses.csv`: `economic_central` is the loss to those harmed, `society_central` the loss to society, and `total_central` and `society_total_central` add lives. To recompute after a change (Python 3.11 or later; charts and outside data need [uv](https://docs.astral.sh/uv/)):

```
python3 scripts/validate.py && python3 scripts/build.py && python3 scripts/workings.py && python3 scripts/analyze.py && python3 scripts/ai_losses.py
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
