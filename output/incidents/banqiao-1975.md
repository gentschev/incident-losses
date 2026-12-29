# Banqiao and Shimantan dam failures

`banqiao-1975` · industrial · started 1975-08-08 · confidence low

Extreme typhoon rain overtopped dams with inadequate spillways, causing cascading failures.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $11.3B | $32.2B | $32.2B |
| Loss to society | $11.3B | $32.2B | $32.2B |
| Loss to those harmed, lives and injuries priced | $65.4B | $163B | $3.44T |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Total economic loss: other_loss | 11,257.9 | 32,165.3 | 32,165.3 | 1 | adopted |

### 1. Total economic loss

More than 10bn yuan, taken at the prices of 1975. The figure is from a conference paper of 2008 (Xu and others), which blames the breaching of the dams and does not state the year of the prices. A paper in the Journal of Hydrometeorology (2017) reads the same 10bn as money of 1975, lost in property and crops in the flood of August 1975. That is our reason for 1975. Against it, the 3.5bn yuan for Zhumadian prefecture is given on Wikipedia as $513M, which is the exchange rate of about 2010. At 2008 prices the total would be about 7 percent of this amount. Low is the 3.5bn for Zhumadian. The sources differ on whether the storm is inside, so the figure may be too high for the dams alone.

| | Formula | Gives | Stored, CNY of 1975 |
|---|---|---|---|
| low | `zhumadian_damage` | 3,500,000,000 | 3,500,000,000 |
| central | `total_loss` | 10,000,000,000 | 10,000,000,000 |
| high | `total_loss` | 10,000,000,000 | 10,000,000,000 |

To 2025 US dollars: divide by 1.86 CNY for a dollar, then multiply by 5.9822 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `total_loss` | 10,000,000,000 | CNY | [Xu and others, conference paper, American Society of Civil Engineers, 2008](https://researchportal.hkust.edu.hk/en/publications/lessons-from-catastrophic-dam-failures-in-august-1975-in-zhumadia) “economic loss of more than RMB10 billion” The source says more than this amount. It does not state the year of the prices or what is included. |
| `zhumadian_damage` | 3,500,000,000 | CNY | [Wikipedia, 1975 Banqiao Dam failure](https://en.wikipedia.org/wiki/1975_Banqiao_Dam_failure) “The damage to the Zhumadian area was estimated to be about CN¥3.5 billion” The page converts the figure to $513 million, which is the exchange rate of about 2010 and not of 1975. No other source was found. |
| `flood_loss_dollars` | 6,700,000,000 | USD | [Journal of Hydrometeorology, 2017, citing Wang 2006 and Ding 2015](https://doi.org/10.1175/jhm-d-16-0152.1) “a financial loss of 10 billion CNY [about $6.7 billion (1975 U.S. dollars)] in property and crop damages” Used only for the alternative. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Total economic loss | Use the total for the whole disaster | No source separates the dam failures from the storm. The figure may be too high for the dams alone. | Use the damage in Zhumadian prefecture, where the dams failed | −$20.9B |
| Total economic loss | Leave out the published conversion to $6.7 billion at 1975 prices | The note says that it looks too high. At the exchange rate of the data set 10 billion yuan of 1975 is $5.4 billion. | Use $6.7 billion | +$7.92B |
| Total economic loss | Take the 10 billion yuan as prices of 1975 | The first paper does not state the year. A paper of 2017 gives the same 10 billion as money of 1975. | Take it as prices of 2008, the year of the first paper *Disputed:* The Zhumadian figure on Wikipedia is converted at a rate of about 2010, which points to later prices. The other reading is about 7 percent of this amount. | −$30B |
| Total economic loss | Give the high value no margin above the published total | The source says more than 10 billion yuan and names no larger figure. The only larger one, $6.7 billion, comes from an exchange rate that does not fit 1975. |  |  |

## Lives and injuries

Deaths: 26000 / 26000 / 240000 (low / central / high). 26,000 direct; about 100,000 more from famine and disease; higher claims up to 240,000

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Storm and design failure together. A published conversion to US$6.7B (1975) looks too high.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Xu et al, ASCE conference paper](https://api.openalex.org/works/doi:10.1061/40971(310)20) | total_economic | CNY 10,000,000,000 (1975) | Economic loss, price basis not stated |
