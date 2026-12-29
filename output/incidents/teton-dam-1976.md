# Teton Dam failure

`teton-dam-1976` · industrial · started 1976-06-05 · confidence medium

A new earth dam failed by internal erosion during first filling.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.82B | $2.38B | $5.66B |
| Loss to society | $1.82B | $2.38B | $5.66B |
| Loss to those harmed, lives and injuries priced | $1.84B | $2.43B | $5.81B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Claims paid and the lost dam: property_damage | 1,821.6 | 2,376.0 | 5,657.3 | 1 | calculated |

### 1. Claims paid and the lost dam

Claims paid by the US Bureau of Reclamation, $322.0M for 7,563 claims by 1987, plus about $100M (Wikipedia) for a dam and works finished months earlier, so nothing is deducted for age. Claims are taken at 1976 prices because losses were set at the time of the flood. Low is the claims alone. High is the $1B in Congressional Research Service report R45981. No method was found for the often repeated $2B, so it is not used.

| | Formula | Gives | Stored, USD of 1976 |
|---|---|---|---|
| low | `claims_paid` | 322,034,250 | 322,000,000 |
| central | `claims_paid+dam_cost` | 422,034,250 | 420,000,000 |
| high | `crs_damage` | 1,000,000,000 | 1,000,000,000 |

To 2025 US dollars: multiply by 5.6573 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `claims_paid` | 322,034,250 | USD | [US Bureau of Reclamation, project history of the Teton dam](https://www.usbr.gov/pn/snakeriver/dams/uppersnake/teton/projhistory.pdf) “$322,034,250” 7,563 claims to January 1987. |
| `dam_cost` | 100,000,000 | USD | [Wikipedia, Teton Dam](https://en.wikipedia.org/wiki/Teton_Dam) “about $100 million” Cost of building the dam. The page is the only source read for it. |
| `crs_damage` | 1,000,000,000 | USD | [Congressional Research Service, R45981, 2019](https://www.congress.gov/crs-product/R45981) “causing $1 billion in property damage” |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Claims paid and the lost dam | Build the loss from claims paid and the cost of the dam | The claims are documented one by one. No method was found for the larger round figures. | Use the figure of the Congressional Research Service | +$3.28B |
| Claims paid and the lost dam | Leave out the often repeated $2 billion | No method for it could be found. |  |  |
| Claims paid and the lost dam | Take the claims at 1976 prices although they were paid up to 1987 | The losses were set at the time of the flood. | Price the claims at 1980 | −$552M |
| Claims paid and the lost dam | Deduct nothing for the age of the dam | The dam and its works were finished months before the failure. |  |  |
| Claims paid and the lost dam | Treat all claims as property | The claims were not split in what was read. They may include lost trade and injuries. | Split the claims by kind | not worked out |

## Lives and injuries

Deaths: 11 / 11 / 11 (low / central / high). US Bureau of Reclamation

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The loss rests on claims paid by the government. The often-repeated estimate of $2 billion has no method that we could find.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Bureau of Reclamation project history](https://www.usbr.gov/pn/snakeriver/dams/uppersnake/teton/projhistory.pdf) | settlement_compensation | USD 322,034,250 (1980) | Claims paid; also reports damage estimates up to 2bn |
| [Congressional Research Service R45981](https://www.congress.gov/crs-product/R45981) | direct_damage | USD 1,000,000,000 (1976) | Property damage |
