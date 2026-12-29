# Modelled: Lloyd's human pandemic scenario

`scenario-lloyds-pandemic-2024` · biological · started 2024 · confidence low

A hypothetical haemorrhagic-type virus with slow vaccine development, at three levels of severity.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $7.49T | $14T | $42.8T |
| Loss to society | $7.49T | $14T | $42.8T |
| Loss to those harmed, lives and injuries priced | $7.49T | $14T | $42.8T |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | World output below a five-year forecast: output_loss | 7,492,082.6 | 13,957,852.5 | 42,797,239.0 | 1 | adopted |

### 1. World output below a five-year forecast

As published by Lloyd's: a shortfall of world output against a five-year forecast, in a scenario. There is no independent build-up. It is close to the figure of the International Monetary Fund for Covid-19, to which it was probably tuned.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `loss_low` | 7,300,000,000,000 | 7,300,000,000,000 |
| central | `loss_average` | 13,600,000,000,000 | 13,600,000,000,000 |
| high | `loss_high` | 41,700,000,000,000 | 41,700,000,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `loss_low` | 7,300,000,000,000 | USD | [Lloyd's Futureset and Cambridge Centre for Risk Studies, 2024](https://assets.lloyds.com/media/6de9fd98-2074-410d-a97b-a52a80f2a7e9/Lloyds_HumanPandemic_3pp.pdf) Least severe of three cases. |
| `loss_average` | 13,600,000,000,000 | USD | [Lloyd's Futureset and Cambridge Centre for Risk Studies, 2024](https://assets.lloyds.com/media/6de9fd98-2074-410d-a97b-a52a80f2a7e9/Lloyds_HumanPandemic_3pp.pdf) “the global economic impact could reach $13.6trn over a five-year period” Average of the three cases. The growth path is not printed in what was read. |
| `loss_high` | 41,700,000,000,000 | USD | [Lloyd's Futureset and Cambridge Centre for Risk Studies, 2024](https://assets.lloyds.com/media/6de9fd98-2074-410d-a97b-a52a80f2a7e9/Lloyds_HumanPandemic_3pp.pdf) Most severe of three cases. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| World output below a five-year forecast | The published figure is used without a build-up of our own. | Only the results are published. The average is close to the figure of the Monetary Fund for Covid-19, to which it was probably tuned. |  |  |

## Lives and injuries

Deaths: not known (low / central / high). Not stated in what we read.

Serious injuries: not known (low / central / high). No count compiled.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Conditional on the event happening. Multiply by about 2.9% for the five-year expected loss.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Lloyd's Futureset and Cambridge Centre for Risk Studies](https://assets.lloyds.com/media/6de9fd98-2074-410d-a97b-a52a80f2a7e9/Lloyds_HumanPandemic_3pp.pdf) | gdp_output | USD 13,600,000,000,000 (2024) | Output lost over five years, average of three severities ($7.3T to $41.7T). Lloyd's expected loss is $396B, which implies a chance of about 2.9%, apparently over the five years. No deaths priced. Published by an insurance market that sells cover. |
