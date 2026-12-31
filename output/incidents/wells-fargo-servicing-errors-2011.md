# Wells Fargo loan and account errors

`wells-fargo-servicing-errors-2011` · misconduct_legal · started 2011 · confidence medium

The bank wrongly charged and repossessed on car loans, denied mortgage help because of errors, and froze more than a million accounts because of a faulty automated filter.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $261M | $477M | $938M |
| Loss to society | at least $40.7M | at least $122M | at least $407M |
| Loss to those harmed, lives and injuries priced | $261M | $477M | $938M |

The loss to society is a minimum. For a part of the loss nobody knows how much of it others gained, and that part is left out of it.

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost cars and homes: victim_financial_loss | 220.0 | 355.3 | 531.3 | not known | calculated |
| 2 | Lawyers and administration: legal_admin | 40.7 | 122.1 | 407.0 | 1 | assumed |

### 1. Lost cars and homes

Payments that stand for lost cars and homes: more than $246 million for repossessions on nearly 850,000 accounts and $77.2 million for about 3,200 mortgage accounts, including wrongful foreclosures (Consumer Financial Protection Bureau, 2022). High adds more than $160 million paid for frozen accounts. Low takes half the repossession money. More than $1.5 billion of fees and charges was refunded and is not a remaining loss.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `0.5 * repossessions + mortgages` | 200,200,000 | 200,000,000 |
| central | `repossessions + mortgages` | 323,200,000 | 323,000,000 |
| high | `repossessions + mortgages + frozen` | 483,200,000 | 483,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

### 2. Lawyers and administration

Not published. 3 percent of the $3.7 billion of redress and penalties, with a range of 1 to 10 percent.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `legal_other_low * order_total` | 37,000,000 | 37,000,000 |
| central | `legal_other_central * order_total` | 111,000,000 | 111,000,000 |
| high | `legal_other_high * order_total` | 370,000,000 | 370,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `repossessions` | 246,000,000 | USD | [US Consumer Financial Protection Bureau, consent order, 2022](https://files.consumerfinance.gov/f/documents/cfpb%5Fwells-fargo-na-2022%5Fconsent-order%5F2022-12.pdf) “Respondent is providing more than $246 million in remediation for repossession-related harm involving nearly 850,000 borrower accounts.” |
| `mortgages` | 77,200,000 | USD | [US Consumer Financial Protection Bureau, consent order, 2022](https://files.consumerfinance.gov/f/documents/cfpb%5Fwells-fargo-na-2022%5Fconsent-order%5F2022-12.pdf) “is providing approximately $77.2 million in remediation to approximately 3,200 mortgage accounts” |
| `frozen` | 160,000,000 | USD | [US Consumer Financial Protection Bureau, consent order, 2022](https://files.consumerfinance.gov/f/documents/cfpb%5Fwells-fargo-na-2022%5Fconsent-order%5F2022-12.pdf) “Respondent is providing over $160 million in remediation to the more than one million deposit account customers affected by these account freezes.” |
| `order_total` | 3,700,000,000 | USD | [US Consumer Financial Protection Bureau, 2022](https://www.consumerfinance.gov/archive/newsroom/cfpb-orders-wells-fargo-to-pay-37-billion-for-widespread-mismanagement-of-auto-loans-mortgages-and-deposit-accounts) “Wells Fargo will be required to pay redress totaling more than $2 billion to harmed customers” Redress of 2 billion and a penalty of 1.7 billion. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost cars and homes | Payments for repossessed cars and wrongful foreclosures stand for the lost cars and homes. Refunded fees are not counted. | A refund ends the loss. A payment for a lost home or car does not bring it back. |  |  |
| Lost cars and homes | Payments for frozen accounts are counted only in the high amount. | No reason on record. | Add them. | +$176M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: not known (low / central / high). Not assessed.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Fees and charges that were refunded are not counted. Payments for repossessed cars and wrongful foreclosures stand for the lost cars and homes. The Bureau says the filter froze accounts for at least two weeks on average.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Consumer Financial Protection Bureau](https://www.consumerfinance.gov/archive/newsroom/cfpb-orders-wells-fargo-to-pay-37-billion-for-widespread-mismanagement-of-auto-loans-mortgages-and-deposit-accounts) | settlement_compensation | USD 2,000,000,000 (2022) | Refunds to harmed customers. A further $1.7 billion was a penalty. |
| [CFPB consent order, repossessions](https://files.consumerfinance.gov/f/documents/cfpb%5Fwells-fargo-na-2022%5Fconsent-order%5F2022-12.pdf) | settlement_compensation | USD 246,000,000 (2022) | Part of the $2 billion |
| [CFPB consent order, denied mortgage changes](https://files.consumerfinance.gov/f/documents/cfpb%5Fwells-fargo-na-2022%5Fconsent-order%5F2022-12.pdf) | settlement_compensation | USD 77,200,000 (2022) | Part of the $2 billion |
