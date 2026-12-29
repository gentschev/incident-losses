# Goiania radiological accident

`goiania-1987` · energy_nuclear · started 1987-09 · confidence medium

Scavengers broke open an abandoned caesium-137 teletherapy source, contaminating people and neighbourhoods.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $342M | $364M | $701M |
| Loss to society | $342M | $364M | $701M |
| Loss to those harmed, lives and injuries priced | $354M | $392M | $799M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Clean-up: response_cleanup | 57.0 | 78.8 | 100.5 | 1 | adopted |
| 2 | Lost sales and travel from stigma: output_loss | 285.1 | 285.1 | 600.3 | 1 | adopted |

### 1. Clean-up

Clean-up cost of $38M to $67M in dollars of 2009 (Sandia National Laboratories). Central is the middle, and low and high are the ends of the range.

| | Formula | Gives | Stored, USD of 2009 |
|---|---|---|---|
| low | `cleanup_low` | 38,000,000 | 38,000,000 |
| central | `mean(cleanup_low, cleanup_high)` | 52,500,000 | 52,500,000 |
| high | `cleanup_high` | 67,000,000 | 67,000,000 |

To 2025 US dollars: multiply by 1.5006 (US consumer prices).

### 2. Lost sales and travel from stigma

Sandia National Laboratories: lost output of at least $190M from stigma on goods and travel; high reflects a statement of hundreds of millions. Share 1: a regional shortfall; part moved to other regions.

| | Formula | Gives | Stored, USD of 2009 |
|---|---|---|---|
| low | `stigma_loss` | 190,000,000 | 190,000,000 |
| central | `stigma_loss` | 190,000,000 | 190,000,000 |
| high | `stigma_high` | 400,000,000 | 400,000,000 |

To 2025 US dollars: multiply by 1.5006 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `cleanup_low` | 38,000,000 | USD | [Sandia National Laboratories, slides](https://www.osti.gov/servlets/purl/1497778) “Cost of clean-up: $38 - $67 million (USD)” In 2009 dollars. |
| `cleanup_high` | 67,000,000 | USD | [Sandia National Laboratories, slides](https://www.osti.gov/servlets/purl/1497778) “Cost of clean-up: $38 - $67 million (USD)” In 2009 dollars. |
| `stigma_loss` | 190,000,000 | USD | [Sandia National Laboratories, slides](https://www.osti.gov/servlets/purl/1497778) “Economic losses estimated at $190+ million (USD)” In 2009 dollars. A minimum. |
| `stigma_high` | 400,000,000 | USD | **Our judgement.** Reflects a statement in an exhibit of the US Nuclear Regulatory Commission that losses were in the hundreds of millions. The size is ours. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Clean-up | The middle of the published range is used. | It is the rule for a published range. |  |  |
| Lost sales and travel from stigma | All of it is a loss to society. | It is treated as a shortfall of the region, although part moved to other regions. |  |  |

## Lives and injuries

Deaths: 4 / 4 / 4 (low / central / high). NRC

Serious injuries: 20 / 20 / 28 (low / central / high). 20 sent to hospital (Sandia)

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Stigma losses far exceeded physical damage.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US NRC exhibit](https://www.nrc.gov/docs/ML1100/ML110030911.pdf) | response_cleanup | USD 20,000,000 (1987) | Waste cleanup cost; also says economic losses were in the hundreds of millions |
| [Sandia National Laboratories](https://www.osti.gov/servlets/purl/1497778) | total_economic | USD 190,000,000 (2009) | Economic losses (stigma, output), separate from cleanup of 38-67M |
