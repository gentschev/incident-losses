# Jilin chemical plant explosion and Songhua River benzene spill

`jilin-river-spill-2005` · environmental · started 2005-11-13 · confidence low

A plant explosion released nitrobenzene into the Songhua River and cut water to Harbin.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $13.9M | $13.9M | $13.9M |
| Loss to society | $13.9M | $13.9M | $13.9M |
| Loss to those harmed, lives and injuries priced | $40.6M | $78.2M | $217M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Damage at the plant: property_damage | 13.9 | 13.9 | 13.9 | 1 | adopted |
| 2 | Water supply of Harbin: response_cleanup | not measured | not measured | not measured | 1 |  |

### 1. Damage at the plant

Official direct loss of 69.08M yuan at the plant.

| | Formula | Gives | Stored, CNY of 2005 |
|---|---|---|---|
| low | `direct_loss` | 69,080,000 | 69,080,000 |
| central | `direct_loss` | 69,080,000 | 69,080,000 |
| high | `direct_loss` | 69,080,000 | 69,080,000 |

To 2025 US dollars: divide by 8.194 CNY for a dollar, then multiply by 1.6485 (US consumer prices).

### 2. Water supply of Harbin

About 100 tons of benzene and nitrobenzene entered the Songhua River, and Harbin had no tap water for four days. Emergency supply, filters and lost trade were surely larger than the plant loss. No total was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `direct_loss` | 69,080,000 | CNY | [China State Administration of Work Safety, 2006](https://www.mem.gov.cn/gk/sgcc/tbzdsgdcbg/2006/200612/t20061221_245275.shtml) “6908万元” The explosion only. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Water supply of Harbin | Not measured. | No total was found. It was surely larger than the loss at the plant. |  |  |

## Lives and injuries

Deaths: 8 / 8 / 8 (low / central / high). official

Serious injuries: 60 / 60 / 60 (low / central / high). official

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [China State Administration of Work Safety report](https://www.mem.gov.cn/gk/sgcc/tbzdsgdcbg/2006/200612/t20061221_245275.shtml) | direct_damage | CNY 69,080,000 (2005) | Explosion direct loss only; water pollution counted separately and not found |
