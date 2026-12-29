# UK payment protection insurance mis-selling

`uk-ppi-misselling-1990` · misconduct_legal · started 1990 · confidence medium

Banks sold loan insurance to people who did not want it or could never claim on it.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $14.2B | $24B | $28.2B |
| Loss to society | $14.2B | $24B | $28.2B |
| Loss to those harmed, lives and injuries priced | $14.2B | $24B | $28.2B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Banks' cost of handling claims: legal_admin | 6,350.1 | 8,280.0 | 10,334.5 | 1 | calculated |
| 2 | Claims companies' fees: legal_admin | 7,885.8 | 15,750.8 | 17,909.0 | 1 | calculated |
| 3 | Premiums never claimed back: victim_financial_loss | not measured | not measured | not measured | not known |  |

### 1. Banks' cost of handling claims

Banks' cost of handling the claims. Royal Bank of Scotland split its total charge into 4.8 billion pounds of redress and 0.5 billion of administration, 10.4 percent. Applied to the 38.3 billion that all firms paid from 2011 to 2019. Low uses 8 percent and high 13 percent, our allowance for differences between banks. Lloyds alone had 7,700 people on this work in 2012.

| | Formula | Gives | Stored, GBP of 2015 |
|---|---|---|---|
| low | `share_low * paid` | 3,064,000,000 | 3,060,000,000 |
| central | `rbs_admin / rbs_redress * paid` | 3,989,583,333 | 3,990,000,000 |
| high | `share_high * paid` | 4,979,000,000 | 4,980,000,000 |

To 2025 US dollars: divide by 0.6545 GBP for a dollar, then multiply by 1.3583 (US consumer prices).

### 2. Claims companies' fees

Fees of claims management companies, taken out of customers' refunds. The National Audit Office put them at 3.8 to 5 billion pounds of the 22.2 billion paid by November 2015, 17 to 22.5 percent. Central applies the middle of the range, 19.8 percent, and high 22.5 percent to the full 38.3 billion. Low assumes no fees after 2015. The whole fee is taken as a real cost.

| | Formula | Gives | Stored, GBP of 2015 |
|---|---|---|---|
| low | `fees_low` | 3,800,000,000 | 3,800,000,000 |
| central | `mean(fees_low, fees_high) / paid_2015 * paid` | 7,590,990,991 | 7,590,000,000 |
| high | `fees_high / paid_2015 * paid` | 8,626,126,126 | 8,630,000,000 |

To 2025 US dollars: divide by 0.6545 GBP for a dollar, then multiply by 1.3583 (US consumer prices).

### 3. Premiums never claimed back

Premiums on mis-sold policies that were never claimed back. About 45 million policies worth 44 billion pounds in premiums were sold from 1990 to 2010; the share mis-sold and never refunded is not known. The 38.3 billion that was refunded with interest is not a remaining loss.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `paid` | 38,300,000,000 | GBP | [UK Financial Conduct Authority, monthly refunds](https://www.fca.org.uk/data/monthly-ppi-refunds-and-compensation) “This takes the amount paid since January 2011 to £38.3 billion.” To December 2019. |
| `rbs_admin` | 500,000,000 | GBP | [Royal Bank of Scotland, annual report 2018](https://www.sec.gov/Archives/edgar/data/844150/000110465919025436/R30.htm) “Of the £5.3 billion cumulative charge, £4.8 billion relates to redress and £0.5 billion to administrative expenses.” |
| `rbs_redress` | 4,800,000,000 | GBP | [Royal Bank of Scotland, annual report 2018](https://www.sec.gov/Archives/edgar/data/844150/000110465919025436/R30.htm) “Of the £5.3 billion cumulative charge, £4.8 billion relates to redress and £0.5 billion to administrative expenses.” Administration is 10.4 percent of redress. |
| `share_low` | 0.08 | share of redress | **Our judgement.** Our allowance for banks that handled claims more cheaply than Royal Bank of Scotland. |
| `share_high` | 0.13 | share of redress | **Our judgement.** Our allowance for banks that handled claims at a higher cost than Royal Bank of Scotland. |
| `fees_low` | 3,800,000,000 | GBP | [UK National Audit Office, 2016](https://www.nao.org.uk/reports/financial-services-mis-selling-regulation-and-redress/) “The NAO estimates that claims management companies received between £3.8 billion and £5 billion of the compensation paid.” |
| `fees_high` | 5,000,000,000 | GBP | [UK National Audit Office, 2016](https://www.nao.org.uk/reports/financial-services-mis-selling-regulation-and-redress/) “The NAO estimates that claims management companies received between £3.8 billion and £5 billion of the compensation paid.” |
| `paid_2015` | 22,200,000,000 | GBP | [UK National Audit Office, 2016](https://www.nao.org.uk/reports/financial-services-mis-selling-regulation-and-redress/) “Between April 2011 and November 2015, firms paid out £22.2 billion in compensation to more than 12 million customers” |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| the whole record | The refunds of £38 billion are not counted as a loss. | Customers got the money back with interest. |  |  |
| Banks' cost of handling claims | One bank's split between redress and administration is applied to all banks. | Royal Bank of Scotland is the only bank found that published the split. | Use 8 percent. | −$1.92B |
| Claims companies' fees | The share of refunds that went to claims companies up to 2015 is applied to all refunds up to 2019. | No figure for the later years was found. The middle of the audit office's range is used. | Assume no fees after 2015. | −$7.87B |
| Claims companies' fees | The whole fee counts as a loss to society. | It is taken as the real cost of the companies' work. | *Disputed:* A reviewer would say that much of a fee charged as a share of the refund is a transfer. The loss to society would then be about $8 billion. | not worked out |
| Premiums never claimed back | The row is left blank. | The share of the 45 million policies that was mis-sold and never refunded is not known. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: not known (low / central / high). Not assessed.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Customers were refunded about 38 billion pounds with interest, so that money is not counted. What remains is the cost of handling the claims and the fees taken by claims management companies. Mis-sold policies that nobody claimed for are not measured.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [UK Financial Conduct Authority](https://www.fca.org.uk/publication/ppi/payment-protection-insurance-complaints-deadline-final-report.pdf) | settlement_compensation | GBP 38,000,000,000 (2015) | Refunds with interest on 32.4 million complaints since 2011. Excludes the banks' cost of handling claims. |
| [National Audit Office, fees of claims management companies](https://www.nao.org.uk/reports/financial-services-mis-selling-regulation-and-redress/) | other | GBP 3,800,000,000 to 5,000,000,000 (2015) | Part of the £22.2 billion paid from April 2011 to November 2015 |
| [Royal Bank of Scotland, administration of claims](https://www.sec.gov/Archives/edgar/data/844150/000110465919025436/R30.htm) | response_cleanup | GBP 500,000,000 (2015) | One bank; against £4.8 billion of redress |
