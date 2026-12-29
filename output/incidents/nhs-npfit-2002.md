# NHS National Programme for IT

`nhs-npfit-2002` · software_it · started 2002 · confidence low

A national health records programme was dismantled in 2011 after spending many billions.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $257M | $8.14B | $19.1B |
| Loss to society | $257M | $8.14B | $19.1B |
| Loss to those harmed, lives and injuries priced | $257M | $8.14B | $19.1B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lifetime cost less benefits: other_loss | 256.8 | 8,145.0 | 19,129.8 | 1 | calculated |

### 1. Lifetime cost less benefits

Cost over the life of the systems of 9.78 billion pounds less benefits, in 2004-05 prices (Department of Health and National Audit Office, 2013). 3.66 billion of benefits had arrived by March 2012. Central adds half of the 7.03 billion still forecast; the half is our judgement, because the National Audit Office called the forecast very uncertain. High counts none of it. The department's full forecast would leave no net loss, so low is only the 100 million pounds paid to the supplier CSC to be released from a promise to name 160 trusts, in prices of 2004. The replacement contract for the Lorenzo system is not included.

| | Formula | Gives | Stored, GBP of 2004 |
|---|---|---|---|
| low | `max(0, cost - benefits_all) + paid_csc * cpi(2012, 2004)` | 82,268,265 | 82,300,000 |
| central | `cost - benefits_2012 - late_share * (benefits_all - benefits_2012)` | 2,611,000,000 | 2,610,000,000 |
| high | `cost - benefits_2012` | 6,127,000,000 | 6,130,000,000 |

To 2025 US dollars: divide by 0.5462 GBP for a dollar, then multiply by 1.7045 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `cost` | 9,783,900,000 | GBP, 2004-05 prices | [Department of Health, final benefits statement, table 1](https://assets.publishing.service.gov.uk/media/5a7c7565ed915d48c240fde3/Benefits_statement.pdf) “Total Committed (excluding end of life costs 6,415.0 7,303.8 9,783.9 2,663.1 3,656.9 10,688.9” Without the Lorenzo part of the CSC contract. |
| `benefits_2012` | 3,656,900,000 | GBP, 2004-05 prices | [Department of Health, final benefits statement, table 1](https://assets.publishing.service.gov.uk/media/5a7c7565ed915d48c240fde3/Benefits_statement.pdf) “Total Committed (excluding end of life costs 6,415.0 7,303.8 9,783.9 2,663.1 3,656.9 10,688.9” Benefits that had arrived by March 2012. |
| `benefits_all` | 10,688,900,000 | GBP, 2004-05 prices | [Department of Health, final benefits statement, table 1](https://assets.publishing.service.gov.uk/media/5a7c7565ed915d48c240fde3/Benefits_statement.pdf) “Total Committed (excluding end of life costs 6,415.0 7,303.8 9,783.9 2,663.1 3,656.9 10,688.9” Benefits forecast over the life of the systems. |
| `late_share` | 0.5 | share | **Our judgement.** Part of the benefits forecast for after March 2012 that is assumed to have arrived. Our judgement, because the National Audit Office called the forecast very uncertain. |
| `paid_csc` | 100,000,000 | GBP | [Department of Health, written evidence to the Public Accounts Committee, 2013](https://publications.parliament.uk/pa/cm201314/cmselect/cmpubacc/294/294we03.htm) “including the £100 million Compensation Payment that released the NHS from its obligation to name 160 trusts” Paid in 2012 for nothing in return, and turned into prices of 2004. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lifetime cost less benefits | Half of the benefits that were still forecast count as having arrived. | Nobody has measured them, and the National Audit Office called the forecast very uncertain. | Accept the whole forecast. Benefits are then larger than cost and there is no net loss. *Disputed:* A reviewer would say that the half is a guess and that the result moves from nothing to 6.1 billion pounds with it. | −$8.14B |
| Lifetime cost less benefits | Cost less benefits is the loss, and not all of the spending. | The systems that were delivered are in use. The National Audit Office never called the money wasted. | Count all of the cost, as the headline of 10 billion pounds does. | +$22.4B |
| Lifetime cost less benefits | Prices are those of 2004-05. | The benefits statement gives all amounts in those prices. |  |  |
| Lifetime cost less benefits | The low case counts only payments with nothing to show for them. | The full forecast of the department would leave no net loss. |  |  |
| the whole record | The replacement contract for the Lorenzo system is left out. | The statement leaves it out because the contract was being negotiated again. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Cost less benefits, in 2004-05 prices. The result depends on how much of the forecast benefit arrived after 2012, which nobody has measured: the full forecast gives no net loss, none of it gives 6.1 billion pounds. The National Audit Office itself never called the money wasted. The common "£10B wasted" headline counts all spending as loss.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Public Accounts Committee](https://publications.parliament.uk/pa/cm201314/cmselect/cmpubacc/294/29404.htm) | other | GBP 9,800,000,000 (2004) | Total forecast cost, not wasted spend. In 2004-05 prices |
| [Public Accounts Committee benefits](https://publications.parliament.uk/pa/cm201314/cmselect/cmpubacc/294/29404.htm) | other | GBP 3,700,000,000 (2004) | Benefits realised to March 2012. In 2004-05 prices |
| [National Audit Office, final benefits review](https://www.nao.org.uk/reports/review-of-the-final-benefits-statement-for-programmes-previously-managed-under-the-national-programme-for-it-in-the-nhs) | other | GBP 10,700,000,000 (2004) | Benefits forecast over the life of the systems, two thirds of them still to arise after March 2012. In 2004-05 prices |
| [Department of Health final benefits statement, table 1](https://assets.publishing.service.gov.uk/media/5a7c7565ed915d48c240fde3/Benefits_statement.pdf) | other | GBP 9,783,900,000 (2004) | Forecast cost to end of life in 2004-05 prices; benefits 10,688.9 million forecast, 3,656.9 million by March 2012 |
