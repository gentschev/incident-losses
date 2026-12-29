# Cruise robotaxi drags pedestrian

`cruise-pedestrian-2023` · ai_automation · started 2023-10-02 · confidence low

A Cruise robotaxi dragged a pedestrian about 20 feet; the company was then suspended and misreported the event.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $296M | $561M | $563M |
| Loss to society | $225M | $491M | $492M |
| Loss to those harmed, lives and injuries priced | $296M | $562M | $565M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Stopping the driverless fleet: business_interruption | 224.0 | 488.1 | 488.1 | 1 | adjusted |
| 2 | Severance pay: victim_financial_loss | 70.8 | 70.8 | 70.8 | 0 | adopted |
| 3 | Lawyers: legal_admin | 0.8 | 2.6 | 4.1 | 1 | calculated |
| 4 | Settlement with the injured woman: death_injury_compensation (beside the loss, not added) | 8.2 | 10.3 | 12.3 | 0 | adopted |

### 1. Stopping the driverless fleet

General Motors charged $529M in 2023 for stopping the driverless fleet: $212M to suppliers, $250M write-down of vehicles and equipment and other costs without cash, and $67M severance (annual report 2023). Central leaves out severance. Low counts only the supplier payments, because the write-down may partly reflect strategy. The $631M charge of 2024 for the Origin vehicle and the later closure were separate decisions and are left out.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `supplier_charges` | 212,000,000 | 212,000,000 |
| central | `supplier_charges + noncash_charges` | 462,000,000 | 462,000,000 |
| high | `supplier_charges + noncash_charges` | 462,000,000 | 462,000,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

### 2. Severance pay

Severance pay in the same charge. General Motors lost it and the employees received it.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `severance` | 67,000,000 | 67,000,000 |
| central | `severance` | 67,000,000 | 67,000,000 |
| high | `severance` | 67,000,000 | 67,000,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

### 3. Lawyers

25 percent (10 to 33) of the settlement of $8M to $12M with the injured woman. The outside review of the company's conduct has no published cost.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `legal_injury_low * settlement_low` | 800,000 | 800,000 |
| central | `legal_injury_central * mean(settlement_low, settlement_high)` | 2,500,000 | 2,500,000 |
| high | `legal_injury_high * settlement_high` | 3,960,000 | 4,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

### 4. Settlement with the injured woman

Settlement with the injured woman, reported at $8M to $12M (Bloomberg 2024).

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `settlement_low` | 8,000,000 | 8,000,000 |
| central | `mean(settlement_low, settlement_high)` | 10,000,000 | 10,000,000 |
| high | `settlement_high` | 12,000,000 | 12,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `supplier_charges` | 212,000,000 | USD | [General Motors annual report 2023](https://www.sec.gov/Archives/edgar/data/1467858/000146785824000031/gm-20231231.htm) “supplier related charges of $212 million and employee separation charges of $67 million” |
| `noncash_charges` | 250,000,000 | USD | [General Motors annual report 2023](https://www.sec.gov/Archives/edgar/data/1467858/000146785824000031/gm-20231231.htm) “non-cash restructuring charges of $250 million primarily related to impairments” |
| `severance` | 67,000,000 | USD | [General Motors annual report 2023](https://www.sec.gov/Archives/edgar/data/1467858/000146785824000031/gm-20231231.htm) “employee separation charges of $67 million” |
| `settlement_low` | 8,000,000 | USD | [Bloomberg, May 2024](https://www.bloomberg.com/news/articles/2024-05-15/gm-s-cruise-pays-more-than-8-million-in-robotaxi-settlement) “$8 million to $12 million” From an unnamed source. |
| `settlement_high` | 12,000,000 | USD | [Bloomberg, May 2024](https://www.bloomberg.com/news/articles/2024-05-15/gm-s-cruise-pays-more-than-8-million-in-robotaxi-settlement) “$8 million to $12 million” From an unnamed source. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Stopping the driverless fleet | The write-down of $250M counts as loss in the central case. | The fleet stopped because the vehicles were faulty. The low case leaves the write-down out, because it may partly reflect strategy. | Count only the payments to suppliers. *Disputed:* A reviewer would separate the accident from the misleading reports to the regulator, and ask whether the same crash with full disclosure would have stopped the fleet. | −$264M |
| the whole record | The $631M charge of 2024 for the Origin vehicle and the closure of the business in December 2024 are left out. | They were separate decisions about strategy. | Count them as a late result of the accident. | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 1 / 1 / 1 (low / central / high). One pedestrian.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Fines ($0.1M, $1.5M, $0.5M) are excluded. A human-driven car hit her first. The stop of the driverless fleet counts as loss because the vehicles were faulty. The decision to drop the Origin vehicle in 2024 and to close the business in December 2024 is treated as strategy and left out.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Bloomberg](https://www.bloomberg.com/news/articles/2024-05-15/gm-s-cruise-pays-more-than-8-million-in-robotaxi-settlement) | settlement_compensation | USD 8,000,000 to 12,000,000 (2024) | Victim settlement, anonymous source |
| [GM 10-K](https://investor.gm.com/static-files/e86cba95-5077-4097-bf21-b3de40126ca8) | other | USD 529,000,000 (2023) | 2023 charges after pausing driverless operations; business decision in large part |
