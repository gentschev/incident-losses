# Sumitomo copper trading loss (Hamanaka)

`sumitomo-copper-1996` · financial_market · started 1996-06 · confidence high

A copper trader hid losses for about ten years and tried to hold up the world copper price.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $5.34B | $5.35B | $5.37B |
| Loss to society | $3.16M | $9.48M | $31.6M |
| Loss to those harmed, lives and injuries priced | $5.34B | $5.35B | $5.37B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Copper trading loss of the company: victim_financial_loss | 5,336.6 | 5,336.6 | 5,336.6 | 0 | adopted |
| 2 | Legal cost of the fines: legal_admin | 3.2 | 9.5 | 31.6 | 1 | assumed |
| 3 | Overcharge to copper users: victim_financial_loss | not measured | not measured | not measured | 0 |  |

### 1. Copper trading loss of the company

The company's loss. The other side of the trades gained it, so it is a transfer at the level of society.

| | Formula | Gives | Stored, USD of 1996 |
|---|---|---|---|
| low | `trading_loss` | 2,600,000,000 | 2,600,000,000 |
| central | `trading_loss` | 2,600,000,000 | 2,600,000,000 |
| high | `trading_loss` | 2,600,000,000 | 2,600,000,000 |

To 2025 US dollars: multiply by 2.0526 (US consumer prices).

### 2. Legal cost of the fines

Rule of this data set for fines and settlements: 3 percent (1 to 10 percent) of $160M of fines for lawyers, investigations and administration. The fine itself is a transfer and is not counted.

| | Formula | Gives | Stored, USD of 1998 |
|---|---|---|---|
| low | `fines*legal_other_low` | 1,600,000 | 1,600,000 |
| central | `fines*legal_other_central` | 4,800,000 | 4,800,000 |
| high | `fines*legal_other_high` | 16,000,000 | 16,000,000 |

To 2025 US dollars: multiply by 1.9750 (US consumer prices).

### 3. Overcharge to copper users

Copper users paid too much while the price was held up in 1995 and 1996. No reliable figure was read.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `trading_loss` | 2,600,000,000 | USD | [BBC News](http://news.bbc.co.uk/2/hi/business/149789.stm) “eventually costing the company $2.6bn” |
| `fines` | 160,000,000 | USD | [BBC News](http://news.bbc.co.uk/2/hi/business/149789.stm) “it paid a fine of $160m to the US and UK regulatory authorities” US and UK regulators together. The US commodities regulator puts its part at $150 million. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Overcharge to copper users | Leave blank the extra price that copper users paid while the market was held up in 1995 and 1996 | No reliable figure was read. | Estimate the price rise against stocks and apply it to world copper use | not worked out |
| Copper trading loss of the company | Use $2.6 billion, what the losses eventually cost | It is the only figure in the record, and the source calls it the eventual cost. | Use the first figure the company announced in June 1996 | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: a money loss with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Copper users also paid inflated prices in 1995-96. That harm is not estimated here.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [BBC News](http://news.bbc.co.uk/2/hi/business/149789.stm) | victim_financial_loss | USD 2,600,000,000 (1996) | Loss announced by the company. |
| [BBC News (fines)](http://news.bbc.co.uk/2/hi/business/149789.stm) | fine_penalty | USD 160,000,000 (1998) | Fines to US and UK regulators. The US commodities regulator says its part totals $150 million. |
