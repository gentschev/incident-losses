# Alexander L. Kielland accommodation rig capsize

`alexander-kielland-1980` · industrial · started 1980-03-27 · confidence low

A fatigue crack led to the loss of a leg and the capsize of an accommodation platform.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $89.5M | $89.5M | $89.5M |
| Loss to society | $89.5M | $89.5M | $89.5M |
| Loss to those harmed, lives and injuries priced | $346M | $709M | $1.83B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Loss of the platform: property_damage | 89.5 | 89.5 | 89.5 | 1 | adopted |

### 1. Loss of the platform

Insurance claim for the platform as brought to 2025 dollars by the source. The platform was four years old. Lost use of the field it served is not measured.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `adjusted_claim` | 89,500,000 | 89,500,000 |
| central | `adjusted_claim` | 89,500,000 | 89,500,000 |
| high | `adjusted_claim` | 89,500,000 | 89,500,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `adjusted_claim` | 89,500,000 | USD | [Lloyd's Market Association, Joint Rig Committee, 2025](https://lmalloyds.com/wp-content/uploads/2025/06/LON-003-Alexander-L-Kielland-1.pdf) “USD $89.5 million” Insurance claim for the platform, adjusted by the source. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Loss of the platform | Take the adjusted claim as 2025 prices | The source does not state the year. It is an assumption, because the document is of 2025. |  |  |
| Loss of the platform | Use the insured value without a deduction for age | The platform was four years old. |  |  |

## Lives and injuries

Deaths: 123 / 123 / 123 (low / central / high). official

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Price year of the adjusted claim is an assumption.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Lloyd's Market Association / Joint Rig Committee](https://lmalloyds.com/wp-content/uploads/2025/06/LON-003-Alexander-L-Kielland-1.pdf) | insured | USD 89,500,000 (2025) | Adjusted asset claim; adjustment year assumed |
