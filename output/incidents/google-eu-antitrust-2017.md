# Google European Union antitrust fines (three cases)

`google-eu-antitrust-2017` · misconduct_legal · started 2017-06-27 · confidence low

The European Commission fined Google over shopping search, Android and advertising technology.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $147M | $441M | $1.47B |
| Loss to society | $147M | $441M | $1.47B |
| Loss to those harmed, lives and injuries priced | $147M | $441M | $1.47B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Legal cost of the three fines: legal_admin | 147.0 | 441.1 | 1,470.2 | 1 | assumed |
| 2 | Harm to rivals and advertisers: victim_financial_loss | not measured | not measured | not measured | 0 |  |

### 1. Legal cost of the three fines

Rule of this data set for fines and settlements: 3 percent (1 to 10 percent) of three fines of 9.7bn euros for lawyers, investigations and administration. The fine itself is a transfer and is not counted.

| | Formula | Gives | Stored, EUR of 2018 |
|---|---|---|---|
| low | `(fine_android+fine_shopping+fine_adtech)*legal_other_low` | 97,130,000 | 97,100,000 |
| central | `(fine_android+fine_shopping+fine_adtech)*legal_other_central` | 291,390,000 | 291,300,000 |
| high | `(fine_android+fine_shopping+fine_adtech)*legal_other_high` | 971,300,000 | 971,000,000 |

To 2025 US dollars: divide by 0.8468 EUR for a dollar, then multiply by 1.2821 (US consumer prices).

### 2. Harm to rivals and advertisers

Lost business of rivals and higher prices for advertisers. It is claimed in private suits; no independent figure was read. The fines are set from revenue and do not measure it.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `fine_android` | 4,343,000,000 | EUR | [European Commission, 18 July 2018](https://ec.europa.eu/commission/presscorner/detail/en/ip_18_4581) “Commission fines Google €4.34 billion” Fine as first set. Later court changes are not recorded. |
| `fine_shopping` | 2,420,000,000 | EUR | [European Commission, 27 June 2017](https://ec.europa.eu/commission/presscorner/detail/en/ip_17_1784?r=293C) “Commission fines Google €2.42 billion” |
| `fine_adtech` | 2,950,000,000 | EUR | [European Commission, September 2025](https://ec.europa.eu/commission/presscorner/detail/en/ip_25_1992) “Commission fines Google €2.95 billion” Subject to appeal. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Legal cost of the three fines | Add fines of 2017, 2018 and 2025 as they stand and price all at 2018 | No reason on record. 2018 is the year of the largest of the three fines. | Price each fine in its own year | not worked out |
| the whole record | Cover three Commission cases only | Other Commission cases against Google were not reviewed. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: business misconduct with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Harm to rivals and advertisers is claimed in private lawsuits but no independent figure was read. Other Commission cases against Google were not reviewed. The fines are set from revenue, not from measured harm.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [European Commission (Android)](https://ec.europa.eu/commission/presscorner/detail/en/ip_18_4581) | fine_penalty | EUR 4,343,000,000 (2018) | Fine as first set; later court changes are not recorded. |
| [European Commission (shopping)](https://ec.europa.eu/commission/presscorner/detail/en/ip_17_1784?r=293C) | fine_penalty | EUR 2,420,000,000 (2017) | Fine. |
| [European Commission (advertising technology)](https://ec.europa.eu/commission/presscorner/detail/en/ip_25_1992) | fine_penalty | EUR 2,950,000,000 (2025) | Fine; subject to appeal. |
