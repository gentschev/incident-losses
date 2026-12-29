# Melissa e-mail virus

`melissa-virus-1999` · cyber · started 1999-03-26 · confidence low

A Word macro virus mailed itself to the first 50 entries in each victim's address book and overloaded corporate e-mail servers.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $155M | $290M | $744M |
| Loss to society | $155M | $290M | $744M |
| Loss to those harmed, lives and injuries priced | $155M | $290M | $744M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Cleaning e-mail computers: response_cleanup | 155.0 | 290.0 | 744.0 | 1 | calculated |

### 1. Cleaning e-mail computers

About one million e-mail accounts disrupted (FBI). Central: one million office PCs at $290 each, staff time per machine measured at four universities after the Blaster worm (Chronicle of Higher Education, March 2004), in 2025 dollars. Low: the $80 million of 1999 agreed in the plea bargain, which met the top step of the sentencing scale and is therefore a floor. High: $385 million of 1999, the upper end of the ICSA.net estimate of $93 million to $385 million.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `plea * cpi(1999, 2025)` | 154,617,680 | 155,000,000 |
| central | `accounts * machine_office_pc_central` | 290,000,000 | 290,000,000 |
| high | `icsa_high * cpi(1999, 2025)` | 744,097,584 | 744,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `plea` | 80,000,000 | USD | [US Department of Justice, plea agreement](https://www.justice.gov/archive/criminal/cybercrime/press-releases/2002/melissaSent.htm) “Melissa virus caused more than $80 million in damage by disrupting personal computers and computer networks” Agreed in a plea bargain; a floor. |
| `accounts` | 1,000,000 | accounts | [FBI, Melissa virus 20th anniversary](https://www.fbi.gov/news/stories/melissa-virus-20th-anniversary-032519) About one million e-mail accounts disrupted. |
| `icsa_high` | 385,000,000 | USD | [ICSA.net, via Security Wire Digest](https://www.garykessler.net/library/loveletter_sp.html) “the actual worldwide monetary damage of Melissa was somewhere between $93 million and $385 million, according to ICSA.net” Upper end of the range. |

Standard values from `data/cost_model.toml`: `machine_office_pc_central` = 290.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Cleaning e-mail computers | One account is taken as one office PC. | No reason on record. | Use the plea figure. | −$135M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The commercial estimates are about 14 times the figure the prosecution and defence agreed on.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Department of Justice, plea agreement](https://www.justice.gov/archive/criminal/cybercrime/press-releases/2002/melissaSent.htm) | total_economic | USD 80,000,000 (1999) | A figure agreed in a plea bargain. It met the top step of the sentencing scale, so it is a floor agreed for legal purposes and not a measured total. |
| [mi2g, as tabulated by the Congressional Research Service (CRS)](https://www.everycrsreport.com/files/20040401_RL32331_4fd3e8be4b806f3b09cbd898fa5e80cc2d94c94d.pdf) | total_economic | USD 1,110,000,000 (1999) | mi2g was a London vendor of security services. Its model is proprietary and unpublished; it says it includes help desk time, overtime, lost business, lost bandwidth and lost productivity. The table averages its upper and lower figures. No independent check exists. |
| [Computer Economics (CEI), as tabulated by the Congressional Research Service (CRS)](https://www.everycrsreport.com/files/20040401_RL32331_4fd3e8be4b806f3b09cbd898fa5e80cc2d94c94d.pdf) | total_economic | USD 1,100,000,000 (1999) | Computer Economics is a consultancy. It extrapolates from a small set of client data and judgement to a worldwide total covering cleanup and lost productivity. Method unpublished. |
| [ICSA.net, via Security Wire Digest](https://www.garykessler.net/library/loveletter_sp.html) | total_economic | USD 93,000,000 to 385,000,000 (1999) | Range from a security research company that also ran a yearly virus survey of large organisations. Method not described in the article. |
