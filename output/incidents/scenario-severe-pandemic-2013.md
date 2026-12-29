# Modelled: influenza pandemic risk, expected yearly loss (Fan, Jamison and Summers)

`scenario-severe-pandemic-2013` · biological · started 2013 · confidence medium

Expected annual loss from moderate and severe influenza pandemics, with deaths priced.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $66.3B | $111B | $188B |
| Loss to society | $66.3B | $111B | $188B |
| Loss to those harmed, lives and injuries priced | $1.57T | $3.74T | $10.4T |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Expected loss of income in a year: output_loss | 66,335.3 | 110,558.8 | 187,949.9 | 1 | adopted |

### 1. Expected loss of income in a year

Fan, Jamison and Summers: expected loss of income per year, $16B for moderate and $64B for severe pandemics. Low and high are the standard range for a published estimate. This is a yearly average over many years, not the size of one event; a severe event is about $3T to $4T.

| | Formula | Gives | Stored, USD of 2013 |
|---|---|---|---|
| low | `(moderate + severe) * range_estimate_low` | 48,000,000,000 | 48,000,000,000 |
| central | `moderate + severe` | 80,000,000,000 | 80,000,000,000 |
| high | `(moderate + severe) * range_estimate_high` | 136,000,000,000 | 136,000,000,000 |

To 2025 US dollars: multiply by 1.3820 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `moderate` | 16,000,000,000 | USD a year | [Fan, Jamison and Summers, Bulletin of the World Health Organization, 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5791779/) Moderate pandemics: a loss of 1 percent of world income when one happens. |
| `severe` | 64,000,000,000 | USD a year | [Fan, Jamison and Summers, Bulletin of the World Health Organization, 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5791779/) Severe pandemics: a loss of 4 percent of world income when one happens, with a chance of about 1.6 percent a year. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Expected loss of income in a year | Lost income is used and not the $500B headline. | About 85 percent of the headline is a price for lives. |  |  |
| Expected loss of income in a year | It is a yearly average and not the size of one event. | That is how the study gives it. A severe event would cost about $3T to $4T. |  |  |

## Lives and injuries

Deaths: not known / 720000 / not known (low / central / high). Expected deaths per year, averaged over many years without a pandemic.

Serious injuries: not known (low / central / high). No count compiled.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Covid-19 cost far more income than this model expects from a pandemic with its death rate, mainly through distancing.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Fan, Jamison and Summers, Bulletin of the World Health Organization](https://pmc.ncbi.nlm.nih.gov/articles/PMC5791779/) | total_economic | USD 500,000,000,000 (2013) | Per year. Income loss is only $80B; the rest (about 85%) prices deaths at roughly $0.6-0.7M each on average, scaled to national income. A severe pandemic has a chance of about 1.6% a year and would cost about 60 times the yearly figure. Income loss is assumed at about 4% of world income for a severe and 1% for a moderate pandemic. |
| [World Bank, Burns, van der Mensbrugghe and Timmer](https://documents1.worldbank.org/curated/en/977141468158986545/pdf/474170WP0Evalu101PUBLIC10Box334133B.pdf) | gdp_output | USD 1,526,000,000,000 (2006) | First-year output loss of a 1918-type pandemic, 3.1% of world output in this table; the companion model gives 4.8% with 71 million deaths. 60% of it comes from people avoiding infection. No probability, no deaths priced. |
