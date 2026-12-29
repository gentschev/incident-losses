# TSB core banking migration failure

`tsb-migration-2018` · software_it · started 2018-04 · confidence high

A migration to a new platform locked customers out and enabled fraud.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $336M | $526M | $526M |
| Loss to society | $240M | $368M | $368M |
| Loss to those harmed, lives and injuries priced | $336M | $526M | $526M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Repair work, advisers and complaints: response_cleanup | 240.0 | 367.6 | 367.6 | 1 | calculated |
| 2 | Fraud and operational losses: victim_financial_loss | 84.0 | 84.0 | 84.0 | 0 | adopted |
| 3 | Redress and waived fees: victim_financial_loss | 12.0 | 74.4 | 74.4 | 0 | calculated |
| 4 | Payments for distress: death_injury_compensation (beside the loss, not added) | 38.8 | 38.8 | 38.8 | 0 | adopted |

### 1. Repair work, advisers and complaints

Putting accounts right 17.9 million pounds, extra staff and advisers 122.4 million, and 74.6 million for handling complaints. The last is the 107.3 million that TSB booked for redress and associated costs less the 32.7 million it paid to customers. Low leaves out complaint handling.

| | Formula | Gives | Stored, GBP of 2018 |
|---|---|---|---|
| low | `rectification + advisers` | 140,300,000 | 140,300,000 |
| central | `rectification + advisers + (redress_booked - redress_paid)` | 214,894,238 | 214,900,000 |
| high | `rectification + advisers + (redress_booked - redress_paid)` | 214,894,238 | 214,900,000 |

To 2025 US dollars: divide by 0.7495 GBP for a dollar, then multiply by 1.2821 (US consumer prices).

### 2. Fraud and operational losses

Fraud and operational losses in TSB's annual report for 2018. TSB refunded customers, so the bank bore it.

| | Formula | Gives | Stored, GBP of 2018 |
|---|---|---|---|
| low | `fraud` | 49,100,000 | 49,100,000 |
| central | `fraud` | 49,100,000 | 49,100,000 |
| high | `fraud` | 49,100,000 | 49,100,000 |

To 2025 US dollars: divide by 0.7495 GBP for a dollar, then multiply by 1.2821 (US consumer prices).

### 3. Redress and waived fees

Redress of 32.7 million pounds less 22.7 million for distress and inconvenience (Financial Conduct Authority), plus 33.5 million of fees and interest that the bank waived. 5.8 million of the redress was customers' expenses and 1.2 million put them back in position; low is those two.

| | Formula | Gives | Stored, GBP of 2018 |
|---|---|---|---|
| low | `expenses_paid + put_right` | 7,000,000 | 7,000,000 |
| central | `redress_paid - distress + waived` | 43,505,762 | 43,500,000 |
| high | `redress_paid - distress + waived` | 43,505,762 | 43,500,000 |

To 2025 US dollars: divide by 0.7495 GBP for a dollar, then multiply by 1.2821 (US consumer prices).

### 4. Payments for distress

Paid for distress and inconvenience (Financial Conduct Authority). Recorded beside the loss.

| | Formula | Gives | Stored, GBP of 2018 |
|---|---|---|---|
| low | `distress` | 22,700,000 | 22,700,000 |
| central | `distress` | 22,700,000 | 22,700,000 |
| high | `distress` | 22,700,000 | 22,700,000 |

To 2025 US dollars: divide by 0.7495 GBP for a dollar, then multiply by 1.2821 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `rectification` | 17,900,000 | GBP | [TSB annual report 2018](https://www.tsb.co.uk/content/dam/tsb-public/documents/investors/financial-results-and-reports/2018/tsb-bank-ara-2018.pdf) “customer rectification and associated costs of £17.9 million” |
| `advisers` | 122,400,000 | GBP | [TSB annual report 2018](https://www.tsb.co.uk/content/dam/tsb-public/documents/investors/financial-results-and-reports/2018/tsb-bank-ara-2018.pdf) “additional resource and advisory costs of £122.4 million” |
| `redress_booked` | 107,300,000 | GBP | [TSB annual report 2018](https://www.tsb.co.uk/content/dam/tsb-public/documents/investors/financial-results-and-reports/2018/tsb-bank-ara-2018.pdf) “customer redress and associated costs of £107.3 million” |
| `redress_paid` | 32,705,762 | GBP | [Financial Conduct Authority, final notice, December 2022](https://www.fca.org.uk/publication/final-notices/tsb-bank-plc-2022.pdf) “TSB paid a total of £32,705,762 in redress” April 2018 to April 2019. |
| `fraud` | 49,100,000 | GBP | [TSB annual report 2018](https://www.tsb.co.uk/content/dam/tsb-public/documents/investors/financial-results-and-reports/2018/tsb-bank-ara-2018.pdf) “fraud and operational losses of £49.1 million” |
| `waived` | 33,500,000 | GBP | [TSB annual report 2018](https://www.tsb.co.uk/content/dam/tsb-public/documents/investors/financial-results-and-reports/2018/tsb-bank-ara-2018.pdf) “£33.5 million was recognised as lower income in the form of waived interest and fee income” |
| `distress` | 22,700,000 | GBP | [Financial Conduct Authority, final notice, December 2022](https://www.fca.org.uk/publication/final-notices/tsb-bank-plc-2022.pdf) “Distress and inconvenience payments to customers totalled £22.7m” |
| `expenses_paid` | 5,800,000 | GBP | [Financial Conduct Authority, final notice, December 2022](https://www.fca.org.uk/publication/final-notices/tsb-bank-plc-2022.pdf) “customer expenses totalled £5.8m” |
| `put_right` | 1,200,000 | GBP | [Financial Conduct Authority, final notice, December 2022](https://www.fca.org.uk/publication/final-notices/tsb-bank-plc-2022.pdf) “putting the customer back in the right position totalled £1.2m” |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Repair work, advisers and complaints | What TSB booked for redress but did not pay to customers is taken as the cost of handling complaints. | TSB books redress and associated costs in one amount. | Leave it out. | −$128M |
| the whole record | The 153 million pounds expected back from the supplier is not taken off. | It moves the loss to another firm. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Planned migration cost (£417M) is not a loss. Supplier recovery is a transfer and is not netted.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [TSB annual report 2018](https://www.tsb.co.uk/content/dam/tsb-public/documents/investors/financial-results-and-reports/2018/tsb-bank-ara-2018.pdf) | response_cleanup | GBP 330,200,000 (2018) | All post-migration charges, before recovery from supplier |
| [FCA](https://www.fca.org.uk/news/press-releases/tsb-fined-48m-operational-resilience-failings) | fine_penalty | GBP 48,650,000 (2022) | Fines, excluded from components |
| [FCA final notice, redress paid](https://www.fca.org.uk/publication/final-notices/tsb-bank-plc-2022.pdf) | settlement_compensation | GBP 32,705,762 (2018) | April 2018 to April 2019; £22.7 million of it for distress and inconvenience |
