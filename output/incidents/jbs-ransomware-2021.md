# JBS meatpacking ransomware

`jbs-ransomware-2021` · cyber · started 2021-05-30 · confidence medium

Ransomware stopped plants that process about a fifth of US meat for a few days. The company paid $11 million even though most plants were already running.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $20.6M | $31.8M | $60.1M |
| Loss to society | $7.53M | $18.8M | $47M |
| Loss to those harmed, lives and injuries priced | $20.6M | $31.8M | $60.1M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Ransom paid: victim_financial_loss | 13.1 | 13.1 | 13.1 | 0 | adopted |
| 2 | Idle labour and overtime: business_interruption | 7.5 | 18.8 | 47.0 | 1 | calculated |

### 1. Ransom paid

Ransom paid. No recovery reported.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `ransom` | 11,000,000 | 11,000,000 |
| central | `ransom` | 11,000,000 | 11,000,000 |
| high | `ransom` | 11,000,000 | 11,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 2. Idle labour and overtime

Idle labour and overtime. The company says it lost less than one day of production and made it up within two weeks, so no sales are counted. One paid shift for about 66,000 US workers at an assumed $30 an hour. Low and high are the standard range for an amount that rests on our own assumption (0.4 and 2.5 times). Idle labour and overtime are a resource loss, so the share is 1.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `(workers * hours_lost * wage) * range_allowance_low` | 6,336,000 | 6,340,000 |
| central | `workers * hours_lost * wage` | 15,840,000 | 15,800,000 |
| high | `(workers * hours_lost * wage) * range_allowance_high` | 39,600,000 | 39,600,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `ransom` | 11,000,000 | USD | [JBS USA statement](https://jbsfoodsgroup.com/articles/jbs-usa-cyberattack-media-statement-june-9) “it paid the equivalent of $11 million in ransom” |
| `workers` | 66,000 | workers | **Our judgement.** People employed by the US company, rounded. No page kept. |
| `hours_lost` | 8 | hours a worker | **Our judgement.** One shift. The company says it lost less than one day of production; the hours were paid and then worked again. |
| `wage` | 30 | USD an hour | **Our judgement.** Meat plant wage of about $20 with benefits and part of the overtime premium. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Idle labour and overtime | No lost sales are counted. | The company says it lost less than one day of production and made it up within two weeks. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Often listed as a major infrastructure attack; the realised loss was small because production was made up.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [JBS USA statement](https://jbsfoodsgroup.com/articles/jbs-usa-cyberattack-media-statement-june-9) | victim_financial_loss | USD 11,000,000 (2021) | Ransom only. |
