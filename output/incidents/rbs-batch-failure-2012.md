# RBS / NatWest payment processing failure

`rbs-batch-failure-2012` · software_it · started 2012-06 · confidence medium

A software upgrade stopped account updates for millions of customers for days to weeks.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $233M | $279M | $388M |
| Loss to society | $92.4M | $115M | $115M |
| Loss to those harmed, lives and injuries priced | $233M | $279M | $388M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Redress for lost money: victim_financial_loss | 47.8 | 47.8 | 156.8 | 0 | adjusted |
| 2 | Redress for inconvenience: death_injury_compensation (beside the loss, not added) | 0.0 | 108.1 | 108.1 | 0 | adjusted |
| 3 | Other costs of the bank: response_cleanup | 184.7 | 230.8 | 230.8 | 0.5 | calculated |

### 1. Redress for lost money

Redress of 70.3 million pounds to UK customers and 0.46 million to others (Financial Conduct Authority). An unknown part was for inconvenience. Central takes 31 percent, the share for money losses in the TSB case. High takes all of it.

| | Formula | Gives | Stored, GBP of 2012 |
|---|---|---|---|
| low | `(redress_customers + redress_others) * ((tsb_redress - tsb_distress) / tsb_redress)` | 21,647,798 | 21,600,000 |
| central | `(redress_customers + redress_others) * ((tsb_redress - tsb_distress) / tsb_redress)` | 21,647,798 | 21,600,000 |
| high | `redress_customers + redress_others` | 70,760,000 | 70,800,000 |

To 2025 US dollars: divide by 0.633 GBP for a dollar, then multiply by 1.4022 (US consumer prices).

### 2. Redress for inconvenience

The rest of the redress, taken as payment for inconvenience. Shown beside the loss.

| | Formula | Gives | Stored, GBP of 2012 |
|---|---|---|---|
| low | `none_low` | 0 | 0 |
| central | `(redress_customers + redress_others) * (1 - ((tsb_redress - tsb_distress) / tsb_redress))` | 49,112,202 | 48,800,000 |
| high | `(redress_customers + redress_others) * (1 - ((tsb_redress - tsb_distress) / tsb_redress))` | 49,112,202 | 48,800,000 |

To 2025 US dollars: divide by 0.633 GBP for a dollar, then multiply by 1.4022 (US consumer prices).

### 3. Other costs of the bank

The bank's own total for the incident, 175 million pounds, less the redress above. It covers staff, waived fees and interest, and redress in Ireland. The parts are not published. We assume half was real work and half was given to customers. High is the same, because the bank booked no more. Low is the standard range for booked costs.

| | Formula | Gives | Stored, GBP of 2012 |
|---|---|---|---|
| low | `range_reported_low * (bank_total - redress_customers - redress_others)` | 83,392,000 | 83,400,000 |
| central | `(bank_total - redress_customers - redress_others)` | 104,240,000 | 104,200,000 |
| high | `(bank_total - redress_customers - redress_others)` | 104,240,000 | 104,200,000 |

To 2025 US dollars: divide by 0.633 GBP for a dollar, then multiply by 1.4022 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `redress_customers` | 70,300,000 | GBP | [Financial Conduct Authority, final notice, November 2014](https://www.fca.org.uk/publication/final-notices/rbs-natwest-ulster-final-notice.pdf) “approximately £70.3 million in redress” |
| `redress_others` | 460,000 | GBP | [Financial Conduct Authority, final notice, November 2014](https://www.fca.org.uk/publication/final-notices/rbs-natwest-ulster-final-notice.pdf) “they paid redress of £460,000 to individuals and firms who were not their customers” |
| `tsb_redress` | 32,705,762 | GBP | [Financial Conduct Authority, final notice to TSB, December 2022](https://www.fca.org.uk/publication/final-notices/tsb-bank-plc-2022.pdf) “TSB paid a total of £32,705,762 in redress” From a similar case in 2018. |
| `tsb_distress` | 22,700,000 | GBP | [Financial Conduct Authority, final notice to TSB, December 2022](https://www.fca.org.uk/publication/final-notices/tsb-bank-plc-2022.pdf) “Distress and inconvenience payments to customers totalled £22.7m” |
| `bank_total` | 175,000,000 | GBP | [RBS Group annual report 2012](https://investors.natwestgroup.com/~/media/Files/R/RBS-IR-V2/annual-reports/rbs-annual-report-2012.pdf) “Provisions of £175 million were charged during 2012” Waived fees and interest, redress and staff costs. |
| `none_low` | 0 | GBP | **Our judgement.** If all of the redress was for lost money, none was for inconvenience. |

Standard values from `data/cost_model.toml`: `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Redress for lost money | 31 percent of the redress is taken as lost money. | The parts are not published. This is the share in the similar TSB case. | Count all of the redress. | +$109M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Fines £56M excluded. Later £750M resilience spend is mitigation_post.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [FCA final notice](https://www.fca.org.uk/publication/final-notices/rbs-natwest-ulster-final-notice.pdf) | victim_financial_loss | GBP 70,300,000 (2012) | Redress paid |
| [RBS Group annual report 2012](https://investors.natwestgroup.com/~/media/Files/R/RBS-IR-V2/annual-reports/rbs-annual-report-2012.pdf) | response_cleanup | GBP 175,000,000 (2012) | Waived fees and interest, redress and staff costs; includes the £70.3 million of UK redress |
