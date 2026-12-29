# Braskem Maceio salt mine subsidence

`maceio-subsidence-2018` · environmental · started 2018 · confidence low

Salt extraction destabilised ground under five neighbourhoods and displaced about 60,000 people.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.05B | $2.57B | $5.19B |
| Loss to society | $2.05B | $2.57B | $5.19B |
| Loss to those harmed, lives and injuries priced | $2.05B | $2.57B | $5.19B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Moving people, demolition and filling the caverns: relocation | 2,053.5 | 2,567.3 | 5,190.0 | 1 | adjusted |
| 2 | Payments for moral damages: death_injury_compensation (beside the loss, not added) | 99.6 | 132.3 | 132.3 | 0 | calculated |

### 1. Moving people, demolition and filling the caverns

Braskem's provisions of 15.6bn reais for moving about 60,000 people, demolition, filling the caverns and compensation. R$0.76bn is taken off for moral damages: R$40,000 a family (UOL, 2024) times the 19,124 payments made by March 2026 (Braskem). High is the upper end of the 20bn to 30bn in a study for the state of Alagoas. Low is the standard range for an amount that the company booked.

| | Formula | Gives | Stored, BRL of 2026 |
|---|---|---|---|
| low | `(provisions - moral_damages_per_family * payments_made) * range_reported_low` | 11,868,032,000 | 11,870,000,000 |
| central | `provisions - moral_damages_per_family * payments_made` | 14,835,040,000 | 14,840,000,000 |
| high | `state_study_high` | 30,000,000,000 | 30,000,000,000 |

To 2025 US dollars: divide by 5.587 BRL for a dollar, then multiply by 0.9666 (US consumer prices).

### 2. Payments for moral damages

Moral damages: R$40,000 a family (UOL, 2024) times 19,124 payments (Braskem, March 2026). Low uses 14,400 homes. Shown beside the loss.

| | Formula | Gives | Stored, BRL of 2026 |
|---|---|---|---|
| low | `moral_damages_per_family * homes_2024` | 576,000,000 | 576,000,000 |
| central | `moral_damages_per_family * payments_made` | 764,960,000 | 765,000,000 |
| high | `moral_damages_per_family * payments_made` | 764,960,000 | 765,000,000 |

To 2025 US dollars: divide by 5.587 BRL for a dollar, then multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `provisions` | 15,600,000,000 | BRL | [Rio Times, 2026](https://www.riotimesonline.com/dpu-braskem-maceio-salt-mines-lawsuit-2026/) “The company already carries R$15.6 billion (US$3.03 billion) of provisions for the Maceió disaster.” An automated newsroom. Not checked against the filings of the company. |
| `state_study_high` | 30,000,000,000 | BRL | [Study for the state of Alagoas, 2023, via Rio Times](https://www.riotimesonline.com/dpu-braskem-maceio-salt-mines-lawsuit-2026/) “Studies commissioned by the Alagoas government in 2023 put total losses at R$20 billion to R$30 billion.” |
| `state_study_low` | 20,000,000,000 | BRL | [Study for the state of Alagoas, 2023, via Rio Times](https://www.riotimesonline.com/dpu-braskem-maceio-salt-mines-lawsuit-2026/) “Studies commissioned by the Alagoas government in 2023 put total losses at R$20 billion to R$30 billion.” |
| `moral_damages_per_family` | 40,000 | BRL | [UOL, 10 April 2024](https://noticias.uol.com.br/colunas/carlos-madeiro/2024/04/10/pela-1-vez-vice-assume-que-braskem-e-a-responsavel-por-danos-em-maceio.htm) “cada família teve direito a uma indenização de R$ 40 mil de indenização por dano moral” |
| `payments_made` | 19,124 | payments | [Braskem, programme to March 2026](https://www.braskem.com.br/detalhe-noticias-alagoas/programa-de-compensacao-financeira-chega-a-19136-indenizacoes-aceitas-ate-marco) “19.124 (99,6%) indenizações já foram pagas” Homes and firms. Taken as families. |
| `homes_2024` | 14,400 | homes | [UOL, 10 April 2024](https://noticias.uol.com.br/colunas/carlos-madeiro/2024/04/10/pela-1-vez-vice-assume-que-braskem-e-a-responsavel-por-danos-em-maceio.htm) “14,4 mil imóveis foram desocupados por moradores ou comerciantes de Maceió” |

Standard values from `data/cost_model.toml`: `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Moving people, demolition and filling the caverns | What the company set aside stands for the loss. | It covers moving about 60,000 people, demolition, filling the caverns and compensation. No survey of the damage was found. | Use the middle of the study for the state. | +$1.76B |
| Moving people, demolition and filling the caverns | Moral damages are taken out. | Payments for distress are never part of the loss. | Leave them in. | +$131M |
| Payments for moral damages | Every payment is taken as one family. | No count of families was found. | Use the homes that had been emptied. | −$32.7M |
| the whole record | A new claim of R$5bn by federal public defenders is not added. | It is a claim and not a result. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Source is an automated newsroom article; verify against Braskem filings in the next update.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Rio Times](https://www.riotimesonline.com/dpu-braskem-maceio-salt-mines-lawsuit-2026/) | settlement_compensation | BRL 15,600,000,000 (2026) | Braskem provisions for the disaster |
| [Braskem, compensation programme to March 2026](https://www.braskem.com.br/detalhe-noticias-alagoas/programa-de-compensacao-financeira-chega-a-19136-indenizacoes-aceitas-ate-marco) | settlement_compensation | BRL 4,240,000,000 (2026) | Paid to residents and firms, with help for moving, since 2019. 19,124 payments. |
