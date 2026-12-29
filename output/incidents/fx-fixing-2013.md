# Foreign exchange benchmark rigging

`fx-fixing-2013` · misconduct_legal · started 2007 · confidence low

Traders at rival banks shared client orders in chat rooms to move the daily exchange-rate fix.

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
| 1 | Legal cost of the fines: legal_admin | 122.2 | 366.7 | 1,222.5 | 1 | assumed |
| 2 | Worse exchange rates for clients: victim_financial_loss | not measured | not measured | not measured | 0 |  |

### 1. Legal cost of the fines

Rule of this data set for fines and settlements: 3 percent (1 to 10 percent) of about $9B of fines for lawyers, investigations and administration. The fine itself is a transfer and is not counted.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `fines*legal_other_low` | 90,000,000 | 90,000,000 |
| central | `fines*legal_other_central` | 270,000,000 | 270,000,000 |
| high | `fines*legal_other_high` | 900,000,000 | 900,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

### 2. Worse exchange rates for clients

Clients got worse exchange rates than they should have. The loss was not measured in the sources read.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `fines` | 9,000,000,000 | USD | [US Department of Justice, 2015](https://www.justice.gov/archives/opa/pr/five-major-banks-agree-parent-level-guilty-pleas) “total fines and penalties paid by these five banks for their conduct in the FX spot market to nearly $9” Fines on five banks by all authorities, nearly $9 billion. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| the whole record | Leave out the $48 billion fall in the banks' market value | It is mostly expected fines and lost business, and it is not a loss to society. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: business misconduct with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Clients' loss is a transfer to the banks and was not measured in the sources read.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Department of Justice](https://www.justice.gov/archives/opa/pr/five-major-banks-agree-parent-level-guilty-pleas) | fine_penalty | USD 9,000,000,000 (2015) | Fines on five banks by all authorities. |
| [Journal of Financial Services Research](https://link.springer.com/article/10.1007/s10693-018-0301-1) | market_cap | USD 48,000,000,000 (2015) | Fall in seven banks' market value around the news. Mostly expected fines and lost business; not a loss to society. |
