# PrivatBank fraud

`privatbank-2016` · fraud · started 2016-12-18 · confidence medium

Ukraine's largest bank lent heavily to its owners' companies and was nationalised with a large hole in its accounts.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.46B | $7.58B | $8.39B |
| Loss to society | $101M | $201M | $342M |
| Loss to those harmed, lives and injuries priced | $2.46B | $7.58B | $8.39B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Hole in the balance sheet: victim_financial_loss | 2,363.5 | 7,377.6 | 8,048.3 | 0 | adopted |
| 2 | Lawyers on both sides: legal_admin | 100.6 | 201.0 | 342.0 | 1 | adjusted |

### 1. Hole in the balance sheet

Central: the hole found by the central bank. High: the state's rescue of 155 billion hryvnia. Low: damages set by the English court in 2025, without interest. Nothing had been collected by November 2026.

| | Formula | Gives | Stored, USD of 2016 |
|---|---|---|---|
| low | `court_damages` | 1,762,000,000 | 1,762,000,000 |
| central | `hole` | 5,500,000,000 | 5,500,000,000 |
| high | `rescue` | 6,000,000,000 | 6,000,000,000 |

To 2025 US dollars: multiply by 1.3414 (US consumer prices).

### 2. Lawyers on both sides

The court gave the bank 76.4 million pounds, about $100 million, on account of its costs in London. Central assumes the defendants spent as much (our judgement). Low is the bank's costs alone. High is the standard range for an estimate, because the full costs of either side are not published.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `costs_gbp / fx("GBP", 2025)` | 100,595,944 | 100,600,000 |
| central | `both_sides * costs_gbp / fx("GBP", 2025)` | 201,191,889 | 201,000,000 |
| high | `range_estimate_high * both_sides * costs_gbp / fx("GBP", 2025)` | 342,026,211 | 342,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `hole` | 5,500,000,000 | USD | [Kyiv Independent, on the central bank's finding](https://kyivindependent.com/privatbank-wins-nearly-2-billion-in-london-court-in-kolomoisky-fraud-case) “his management left a $5.5 billion hole in its balance sheet” |
| `rescue` | 6,000,000,000 | USD | [bne IntelliNews](https://www.intellinews.com/ukraine-s-privatbank-wins-final-uk-ruling-on-3bn-but-still-has-to-collect-481952/) “took UAH155bn ($6bn at the 2016 rate) in public money” |
| `court_damages` | 1,762,000,000 | USD | [bne IntelliNews, on the English judgment](https://www.intellinews.com/ukraine-s-privatbank-wins-final-uk-ruling-on-3bn-but-still-has-to-collect-481952/) Damages without interest, 1.76 billion. |
| `costs_gbp` | 76,400,000 | GBP | [bne IntelliNews, on the English judgment](https://www.intellinews.com/ukraine-s-privatbank-wins-final-uk-ruling-on-3bn-but-still-has-to-collect-481952/) “plus an interim GBP76.4mn ($100mn) towards costs” Paid on account of the bank's costs. |
| `both_sides` | 2 | times | **Our judgement.** The defendants are taken to have spent as much as the bank. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Hole in the balance sheet | The hole that the central bank found is used and not the damages set in London. | The London case covered only part of the loans. | Use the damages set by the English court. *Disputed:* A reviewer would say that only the smaller sum was proved in court. | −$5.01B |
| Hole in the balance sheet | Nothing is taken off for recoveries. | Nothing had been collected by November 2026. |  |  |
| Lawyers on both sides | The defendants' costs are assumed equal to the bank's. | They are not published. | Count only the bank's costs. | −$101M |
| Hole in the balance sheet | Nothing in this row counts as a loss to society. | The money went to the owners' companies. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). Zero by type of event: a loss of money with no accident or violence. Illness from stress was not researched.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The former owners lost their last appeal in London in October 2026 and owe over $3 billion with interest. Nothing had been collected. The Kyiv Independent gives the state's rescue in hryvnia and converts it at today's exchange rate, which makes it look smaller than it was. Dated by when it was found or collapsed; the conduct began in 2013.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Kyiv Independent](https://kyivindependent.com/privatbank-wins-nearly-2-billion-in-london-court-in-kolomoisky-fraud-case) | victim_financial_loss | USD 5,500,000,000 (2016) | Hole in the balance sheet found by the central bank, before recoveries. |
| [Kyiv Independent (London judgment)](https://kyivindependent.com/privatbank-wins-nearly-2-billion-in-london-court-in-kolomoisky-fraud-case) | victim_financial_loss | USD 1,900,000,000 (2014) | Part proved in the High Court in July 2025; under appeal. |
| [bne IntelliNews (state rescue)](https://www.intellinews.com/ukraine-s-privatbank-wins-final-uk-ruling-on-3bn-but-still-has-to-collect-481952/) | victim_financial_loss | UAH 155,000,000,000 (2016) | Public money put into the bank. |
