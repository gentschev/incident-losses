# Tianjin port explosions

`tianjin-2015` · industrial · started 2015-08-12 · confidence medium

Illegally stored hazardous chemicals exploded at a port warehouse.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $3.4B | $4.07B | $8.15B |
| Loss to society | $3.4B | $4.07B | $8.15B |
| Loss to those harmed, lives and injuries priced | $3.77B | $5.27B | $11.8B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Damage to property: property_damage | 3,395.8 | 4,074.9 | 8,149.9 | 1 | adjusted |

### 1. Damage to property

Insured loss of $2.5B to $3.5B (Swiss Re, sigma 1/2016), mostly cars and cargo, as evidence for property at its value before the blast; central is the middle. High is the top of the $5B to $6B that the International Union of Marine Insurance expected with clean-up. Uninsured property was not measured; the high value leaves room for it. The official direct loss of 6.9bn yuan ($1.1B) covers only losses verified at the time. Insured lost trade is inside and not separated.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `insured_low` | 2,500,000,000 | 2,500,000,000 |
| central | `mean(insured_low,insured_high)` | 3,000,000,000 | 3,000,000,000 |
| high | `insured_iumi` | 6,000,000,000 | 6,000,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `insured_low` | 2,500,000,000 | USD | [Swiss Re, sigma 1/2016](https://www.swissre.com/dam/jcr:b4a158fc-2669-4b70-b817-96db6a8705e9/sigma1_2016_en.pdf) “estimated property loss of USD 2.5 billion to USD 3.5 billion” Insured loss. |
| `insured_high` | 3,500,000,000 | USD | [Swiss Re, sigma 1/2016](https://www.swissre.com/dam/jcr:b4a158fc-2669-4b70-b817-96db6a8705e9/sigma1_2016_en.pdf) “estimated property loss of USD 2.5 billion to USD 3.5 billion” Insured loss. |
| `official_loss` | 6,866,000,000 | CNY | [State Council of China, investigation report, February 2016](https://www.gov.cn/foot/2016-02/05/5039788/files/460731d8cb4c4488be3bb0c218f8b527.pdf) “已核定直接经济损失 68.66 亿元人民币” Verified direct loss only. Used only for the alternative. |
| `insured_iumi` | 6,000,000,000 | USD | [International Union of Marine Insurance, via Artemis, 2016](https://www.artemis.bm/news/tianjin-blasts-insured-loss-could-creep-towards-6bn-iumi) “is expected to result in a cost to the insurance industry of between $5 billion and $6 billion” Insured loss with clean-up. Top of the range. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Damage to property | Use the insured loss, not the official direct loss | The official figure covers only losses verified at the time and is narrower. | Use the official figure | −$2.58B |
| Damage to property | Count all of it as a loss to society | The basis says that insured lost trade is inside and not separated. | Split off the lost trade and give it a share below 1 | not worked out |
| the whole record | Record no lost output of the port and nearby plants | No reason on record beyond the insured lost trade inside the total. | Add uninsured lost output | not worked out |
| Damage to property | Do not raise the central value for uninsured property | No figure for uninsured losses was found. By November 2015 the losses that 26 insurers had reported came to almost $2 billion, which does not point above the range of Swiss Re. | Use the high value | +$4.07B |

## Lives and injuries

Deaths: 173 / 173 / 173 (low / central / high). 165 dead and 8 missing

Serious injuries: 58 / 798 / 798 (low / central / high). 798 in hospital, of whom 58 were severely injured (State Council investigation report).

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [PRC State Council investigation report](https://www.gov.cn/foot/2016-02/05/5039788/files/460731d8cb4c4488be3bb0c218f8b527.pdf) | direct_damage | CNY 6,866,000,000 (2015) | Verified direct economic loss only |
| [Swiss Re sigma 1/2016](https://www.swissre.com/dam/jcr:b4a158fc-2669-4b70-b817-96db6a8705e9/sigma1_2016_en.pdf) | insured | USD 2,500,000,000 to 3,500,000,000 (2015) | Insured loss range |
