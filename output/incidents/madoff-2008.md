# Madoff Ponzi scheme

`madoff-2008` · fraud · started 2008-12-11 · confidence medium

A respected money manager paid old clients with new clients' money for decades. Most of the principal has since been recovered.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $5.22B | $12B | $14B |
| Loss to society | $3.87B | $3.87B | $4.5B |
| Loss to those harmed, lives and injuries priced | $5.22B | $12B | $14B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Customers and the insurer: victim_financial_loss | 1,344.3 | 5,547.6 | 6,938.2 | 0 | calculated |
| 2 | Paid by JPMorgan: victim_financial_loss | 0.0 | 2,542.0 | 2,542.0 | 0 | adopted |
| 3 | Trustee and lawyers: legal_admin | 3,872.5 | 3,872.5 | 4,496.0 | 1 | adopted |

### 1. Customers and the insurer

Customers and the insurer. Allowed claims of $20.3 billion plus $2.5 billion of people who did not claim, less $14.8 billion paid by the trustee from recoveries and $4.3 billion by the Victim Fund. The trustee's payments are $15.4 billion, of which the brokers' insurance fund still bears $0.6 billion, so that part is not a return. Low starts from $20 billion of principal. High is the standard range for amounts checked by a court.

| | Formula | Gives | Stored, USD of 2008 |
|---|---|---|---|
| low | `principal_all - (paid - insurer_out) - victim_fund` | 898,900,000 | 899,000,000 |
| central | `allowed + (principal_all - principal_claimed) - (paid - insurer_out) - victim_fund` | 3,713,900,000 | 3,710,000,000 |
| high | `range_reported_high * (allowed + (principal_all - principal_claimed) - (paid - insurer_out) - victim_fund)` | 4,642,375,000 | 4,640,000,000 |

To 2025 US dollars: multiply by 1.4953 (US consumer prices).

### 2. Paid by JPMorgan

Paid into the Victim Fund by JPMorgan from its own money, so the loss moved to the bank and stays. Low: treated as a recovery. The $2.2 billion from the Picower estate was money of the scheme and is deducted.

| | Formula | Gives | Stored, USD of 2008 |
|---|---|---|---|
| low | `zero_bank` | 0 | 0 |
| central | `jpmorgan` | 1,700,000,000 | 1,700,000,000 |
| high | `jpmorgan` | 1,700,000,000 | 1,700,000,000 |

To 2025 US dollars: multiply by 1.4953 (US consumer prices).

### 3. Trustee and lawyers

Trustee and lawyers to September 2026, paid by the brokers' insurance fund and not from recoveries, so added in full (36th interim report). Price year is the middle of the period. The sum is what was paid, so low is the same. High adds three more years at the cost of the last year, $153 million.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `costs` | 2,850,878,443 | 2,851,000,000 |
| central | `costs` | 2,850,878,443 | 2,851,000,000 |
| high | `costs + years_left * (costs - costs_2025)` | 3,309,997,855 | 3,310,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `allowed` | 20,315,000,000 | USD | [Madoff Trustee](https://www.madofftrustee.com/ask-the-trustee-32.html) “the dollar amount of allowed claims to date is approximately $20.315 billion” |
| `principal_all` | 20,000,000,000 | USD | [Madoff Trustee, 19th interim report](https://www.madofftrustee.com/document/reports/000022-blmisinterimreport08-01789docket17555.pdf) “Over $20 billion of principal was lost in the Ponzi scheme in total” |
| `principal_claimed` | 17,500,000,000 | USD | [Securities Investor Protection Corporation](https://www.sipc.org/news-and-media/news-releases/20180705) “approximately 75% of the estimated $17.5 billion in principal lost in the Ponzi scheme by BLMIS customers who filed claims” The difference to 20 billion is the principal of people who did not claim. |
| `paid` | 15,377,000,000 | USD | [Madoff Trustee, distributions to August 2026](http://www.madofftrustee.com/statements-07.html) “approximately $15.377 billion to BLMIS customers with allowed claims through August 31, 2026” |
| `victim_fund` | 4,302,600,000 | USD | [US Department of Justice, Madoff Victim Fund](https://www.justice.gov/archives/opa/pr/justice-departments-10th-distribution-brings-total-provided-over-43b-nearly-full-recovery) “MVF has paid over $4.3 billion from forfeited funds to 40,930 victims” |
| `jpmorgan` | 1,700,000,000 | USD | [US Attorney, Southern District of New York](https://www.justice.gov/usao-sdny/pr/justice-departments-tenth-distribution-provides-over-4-billion-nearly-full-recovery) “An additional $1.7 billion was collected as part of a deferred prosecution agreement” Paid into the Victim Fund by JPMorgan. |
| `zero_bank` | 0 | USD | **Our judgement.** The low case treats the bank's payment as a recovery. |
| `costs` | 2,850,878,443 | USD | [Madoff Trustee, 36th interim report](https://www.madofftrustee.com/document/reports/000039-08-01789-thirty-sixth-interim-report.pdf) “$2,850,878,443.23 was used for administrative expenses” To September 2026. |
| `insurer_out` | 578,500,000 | USD | [Madoff Trustee, website, October 2026](https://www.madofftrustee.com/) “leaving $578.5 million in SIPC advances outstanding” Advanced by the brokers' insurance fund, 850.9 million, less 272.4 million that it got back from the money recovered. This part of the loss moved to the fund. |
| `costs_2025` | 2,697,838,639 | USD | [Madoff Trustee, 34th interim report](https://www.madofftrustee.com/document/reports/000037-trustees-thirty-fourth-interim-report-4-1-2025-to-9-30-2025.pdf) “$2,697,838,639.25” The same total a year earlier, to September 2025. |
| `years_left` | 3 | years | **Our judgement.** Time until the last lawsuits are closed. The case is in its 18th year and new suits are no longer filed. The three years are ours. |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Paid by JPMorgan | The $1.7 billion that JPMorgan paid from its own money still counts as a loss. | The rule here is that money from a wrongdoer or stolen money is a return, and money from any other payer moves the loss. | Take it off as a recovery. *Disputed:* A reviewer would take it off, because the Justice Department calls it a penalty. The total would fall from about $12.0 billion to about $9.4 billion in 2025 dollars. | −$2.54B |
| Customers and the insurer | Allowed claims are used and not the first estimate of principal. | Allowed claims are higher because people who gave money back received a claim in return. That money is also in the payments, so the latest claims and the latest payments belong together. | Start from $20 billion of principal. | −$4.21B |
| Customers and the insurer | What the insurance fund advanced and did not get back is not taken off. | It moved the loss to the fund. |  |  |
| Customers and the insurer | The $2.2 billion from the Picower estate is treated as a return. | It was money taken out of the scheme. |  |  |
| Trustee and lawyers | The costs are added in full. | The brokers' insurance fund paid them. They did not come out of the money for customers. |  |  |
| the whole record | The $65 billion on the statements is not used. | It is what false statements showed, not money lost. |  |  |

This record is also in `data/scope_tests.csv`: Payments by banks and advisers to victims of fraud taken off. JPMorgan's payment treated as a return of stolen money

This record is also in `data/scope_tests.csv`: Long-running frauds dated by their start. Ran for decades before it was found

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). Zero by type of event: a loss of money with no accident or violence. Illness from stress was not researched.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The often-quoted $65 billion is what false statements showed, not money lost; no primary source for it was read. The total depends on one choice: $1.7 billion repaid by JPMorgan from its own money is counted as moved. If it were deducted, the total would fall from about $12.0 billion to $9.4 billion. Allowed claims are higher than the first estimate of principal, partly because people who had to give money back received a claim in return, though not always for the full amount. That money is also in the payments, so the latest claims and the latest payments belong together.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Securities Investor Protection Corporation](https://www.sipc.org/news-and-media/news-releases/20180705) | victim_financial_loss | USD 17,500,000,000 (2008) | Principal lost by customers who filed claims, before recoveries. Excludes the fictitious profits on statements. |
| [Madoff Trustee (distributions to August 2026)](http://www.madofftrustee.com/statements-07.html) | settlement_compensation | USD 15,377,000,000 (2026) | Paid to customers, including $850.9 million advanced by the industry-funded insurer. A recovery, not a loss. |
| [US Department of Justice, Madoff Victim Fund](https://www.justice.gov/archives/opa/pr/justice-departments-10th-distribution-brings-total-provided-over-43b-nearly-full-recovery) | settlement_compensation | USD 4,302,600,000 (2024) | Separate fund, mainly for people who invested through other funds. Total after the tenth and last distribution. |
| [Madoff Trustee (total principal lost)](https://www.madofftrustee.com/document/reports/000022-blmisinterimreport08-01789docket17555.pdf) | victim_financial_loss | USD 20,000,000,000 (2008) | All principal lost, including people who did not claim. Before recoveries. |
| [Madoff Trustee (allowed claims)](https://www.madofftrustee.com/ask-the-trustee-32.html) | other | USD 20,315,000,000 (2008) | Above the principal first claimed because investors who gave money back to the trustee received claims for it. |
| [Madoff Trustee (36th interim report)](https://www.madofftrustee.com/document/reports/000039-08-01789-thirty-sixth-interim-report.pdf) | other | USD 2,850,878,443 (2026) | Trustee's and lawyers' costs to September 2026, paid by the Securities Investor Protection Corporation. |
