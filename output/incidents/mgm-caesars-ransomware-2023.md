# MGM Resorts and Caesars attacks

`mgm-caesars-ransomware-2023` · cyber · started 2023-09 · confidence high

Young attackers tricked help desks at two casino groups. Caesars paid about $15 million. MGM refused and ran hotels and casinos with systems down for days.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $110M | $137M | $175M |
| Loss to society | $30.6M | $42.3M | $60M |
| Loss to those harmed, lives and injuries priced | $110M | $137M | $175M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost operating profit at MGM: business_interruption | 84.5 | 105.7 | 132.1 | 0.25 | adopted |
| 2 | Response costs at both firms: response_cleanup | 9.5 | 15.8 | 26.9 | 1 | assumed |
| 3 | Caesars ransom: victim_financial_loss | 15.8 | 15.8 | 15.8 | 0 | adopted |

### 1. Lost operating profit at MGM

MGM's own statement of the effect on its operating profit (8-K, October 2023). Low and high are the standard range for booked costs (0.8 and 1.25 times). Guests could stay and play elsewhere at once, so the share is 0.25.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `(mgm_effect) * range_reported_low` | 80,000,000 | 80,000,000 |
| central | `mgm_effect` | 100,000,000 | 100,000,000 |
| high | `(mgm_effect) * range_reported_high` | 125,000,000 | 125,000,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

### 2. Response costs at both firms

MGM reported one-time costs of less than $10 million by October 2023; $10 million is used. Caesars published nothing; $5 million is our allowance. Low and high are the standard range for an estimate (0.6 and 1.7 times).

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `(mgm_response + caesars_response) * range_estimate_low` | 9,000,000 | 9,000,000 |
| central | `mgm_response + caesars_response` | 15,000,000 | 15,000,000 |
| high | `(mgm_response + caesars_response) * range_estimate_high` | 25,500,000 | 25,500,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

### 3. Caesars ransom

Caesars ransom.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `ransom` | 15,000,000 | 15,000,000 |
| central | `ransom` | 15,000,000 | 15,000,000 |
| high | `ransom` | 15,000,000 | 15,000,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `mgm_effect` | 100,000,000 | USD | [MGM Resorts 8-K](https://www.sec.gov/Archives/edgar/data/789570/000119312523251667/d461062d8k.htm) “the Company estimates a negative impact from the cyber security issue in September of approximately $100 million to Adjusted Property EBITDAR” Reduction in property profit before rent, September 2023. |
| `ransom` | 15,000,000 | USD | [Caesars ransom, via CNBC](https://www.cnbc.com/2023/09/14/caesars-paid-millions-in-ransom-to-cybercrime-group-prior-to-mgm-hack.html) “paid out a ransom worth $15 million” From unnamed sources. |
| `mgm_response` | 10,000,000 | USD | [MGM Resorts 8-K, October 2023](https://www.sec.gov/Archives/edgar/data/789570/000119312523251667/d461062d8k.htm) One-time costs of less than $10 million; the upper bound is used because later costs are missing. |
| `caesars_response` | 5,000,000 | USD | **Our judgement.** Allowance. Investigation and notices at Caesars, which kept its casinos open. Half of the figure for MGM. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost operating profit at MGM | The company's own effect on profit is used; a quarter is a loss to society. | Guests could stay and play elsewhere at once. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

A later $45 million class settlement is a transfer and is excluded.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [MGM Resorts 8-K](https://www.sec.gov/Archives/edgar/data/789570/000119312523251667/d461062d8k.htm) | business_interruption | USD 100,000,000 (2023) | Estimated reduction in property-level profit before rent for September 2023. Mostly insured. Another sum of under $10 million covers advisers. |
| [Caesars ransom, via CNBC](https://www.cnbc.com/2023/09/14/caesars-paid-millions-in-ransom-to-cybercrime-group-prior-to-mgm-hack.html) | victim_financial_loss | USD 15,000,000 (2023) | From unnamed sources. The company confirmed a payment but not the amount. |
