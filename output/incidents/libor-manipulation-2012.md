# Libor and Euribor rate rigging

`libor-manipulation-2012` · misconduct_legal · started 2005 · confidence low

Traders and banks submitted false interest rates to help their positions or look stronger.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $122M | $367M | $1.22B |
| Loss to society | $122M | $367M | $1.22B |
| Loss to those harmed, lives and injuries priced | $122M | $367M | $1.22B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Legal cost of the fines: legal_admin | 122.4 | 367.2 | 1,223.9 | 1 | assumed |
| 2 | Losses of borrowers, lenders and contract holders: victim_financial_loss | not measured | not measured | not measured | 0 |  |

### 1. Legal cost of the fines

Rule of this data set for fines and settlements: 3 percent (1 to 10 percent) of about $9B of fines for lawyers, investigations and administration. The fine itself is a transfer and is not counted.

| | Formula | Gives | Stored, USD of 2014 |
|---|---|---|---|
| low | `fines*legal_other_low` | 90,000,000 | 90,000,000 |
| central | `fines*legal_other_central` | 270,000,000 | 270,000,000 |
| high | `fines*legal_other_high` | 900,000,000 | 900,000,000 |

To 2025 US dollars: multiply by 1.3599 (US consumer prices).

### 2. Losses of borrowers, lenders and contract holders

Borrowers, lenders and holders of contracts tied to the rate lost when it was shifted against them. No reliable measure was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `fines` | 9,000,000,000 | USD | [Council on Foreign Relations](https://www.cfr.org/backgrounders/understanding-libor-scandal) “global banks have paid over $9 billion in fines” All banks. The BBC tallies the same fines at $8.8 billion. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Losses of borrowers, lenders and contract holders | Leave customers' losses blank | A shifted rate moves money between lenders and borrowers, and no reliable measure of the loss was found. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: business misconduct with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

No reliable estimate of customers' loss was found: a shifted rate moves money between lenders and borrowers.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Council on Foreign Relations](https://www.cfr.org/backgrounders/understanding-libor-scandal) | fine_penalty | USD 9,000,000,000 (2014) | Fines on all banks. A transfer. |
| [BBC News](https://www.bbc.com/news/business-65635243) | fine_penalty | USD 8,800,000,000 (2014) | Another tally of the same fines. |
