# Machchhu II dam failure

`machchhu-1979` · industrial · started 1979-08-11 · confidence low

Flood exceeded spillway capacity and an earth dam failed, inundating Morbi.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $158M | $294M | $546M |
| Loss to society | $158M | $294M | $546M |
| Loss to those harmed, lives and injuries priced | $3.91B | $10.4B | $355B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Total economic loss: other_loss | 158.3 | 294.2 | 545.9 | 1 | calculated |

### 1. Total economic loss

Two published figures that differ by a factor of 3.4: 290M rupees (29 crore, Edgepedia) and 1bn rupees (100 crore, Wikipedia). Neither says what is included or how it was reached. Central is the geometric mean, low and high are the two figures.

| | Formula | Gives | Stored, INR of 1979 |
|---|---|---|---|
| low | `loss_29_crore` | 290,000,000 | 290,000,000 |
| central | `geomean(loss_29_crore,loss_100_crore)` | 538,516,481 | 539,000,000 |
| high | `loss_100_crore` | 1,000,000,000 | 1,000,000,000 |

To 2025 US dollars: divide by 8.126 INR for a dollar, then multiply by 4.4360 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `loss_29_crore` | 290,000,000 | INR | [Edgepedia, 1979 Machchhu dam failure](https://www.edgepedia.org/1979-machchhu-dam-failure) “economic loss about 290 million (29 crores) of rupees” |
| `loss_100_crore` | 1,000,000,000 | INR | [Wikipedia, 1979 Machchhu dam failure](https://en.wikipedia.org/wiki/1979_Machchhu_dam_failure) “Estimated ₹ 100 crore” The page names no method for this figure. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Total economic loss | Central value is the geometric mean of the two figures | Neither source shows a method, so nothing favours one of them. The rule of the data set for a wide range applies. | Use the lower figure | −$136M |

## Lives and injuries

Deaths: 1800 / 2000 / 25000 (low / central / high). official about 2,000; range 1,800-25,000 (ASDSO)

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Edgepedia](https://www.edgepedia.org/1979-machchhu-dam-failure) | total_economic | INR 290,000,000 (1979) | Reported loss 29 crore rupees |
