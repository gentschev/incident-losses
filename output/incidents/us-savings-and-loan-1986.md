# US savings and loan crisis

`us-savings-and-loan-1986` · financial_market · started 1986 · confidence high

About a thousand US thrifts failed after rate rises, deregulation, risky property lending and fraud.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $293B | $361B | $378B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $293B | $361B | $378B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Losses of failed thrifts: other_loss | 292,649.7 | 361,438.9 | 378,458.9 | 0 | adopted |
| 2 | Waste in failed projects and cost of the rescue: other_loss | not measured | not measured | not measured | 1 |  |

### 1. Losses of failed thrifts

Loss of failed thrifts after sales of their assets: $124B paid by taxpayers and $29B by the industry (Curry and Shibut, FDIC Banking Review, 2000). Low is the taxpayers' part. High is $160.1B from the US General Accounting Office (GAO/AIMD-96-123, table 3): $152.6B of direct cost and $7.5B of tax benefits. The money went to depositors, borrowers and fraudsters, so it is a transfer. Interest-rate losses on old mortgages are inside.

| | Formula | Gives | Stored, USD of 1991 |
|---|---|---|---|
| low | `taxpayers` | 123,800,000,000 | 123,800,000,000 |
| central | `taxpayers + thrift_industry` | 152,900,000,000 | 152,900,000,000 |
| high | `audit_direct_cost + audit_tax_benefits` | 160,100,000,000 | 160,100,000,000 |

To 2025 US dollars: multiply by 2.3639 (US consumer prices).

### 2. Waste in failed projects and cost of the rescue

Real waste in empty buildings and failed projects, and the cost of running the rescue. It is part of the $153B, and no source splits it. The Congressional Budget Office (1992) put lost national output at $200B in 1990 dollars for 1981 to 1990. That is a model of a different kind and is not added.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `taxpayers` | 123,800,000,000 | USD | [Curry and Shibut, FDIC Banking Review, 2000](https://www.workingre.com/wp-content/uploads/2013/08/cost-of-SL.pdf) “U.S. taxpayer losses amounted to $123.8 billion, or 81 percent of the total costs” 1986 to 1995, in dollars of the year of spending. Read on a copy. |
| `thrift_industry` | 29,100,000,000 | USD | [Curry and Shibut, FDIC Banking Review, 2000](https://www.workingre.com/wp-content/uploads/2013/08/cost-of-SL.pdf) “The thrift industry losses amounted to $29.1 billion, or 19 percent of the total.” |
| `audit_direct_cost` | 152,600,000,000 | USD | [US General Accounting Office, GAO/AIMD-96-123, 1996, table 3](https://www.govinfo.gov/content/pkg/GAOREPORTS-AIMD-96-123/pdf/GAOREPORTS-AIMD-96-123.pdf) “Total direct costs \| $152.6 \| $124.6 \| $28.0” |
| `audit_tax_benefits` | 7,500,000,000 | USD | [US General Accounting Office, GAO/AIMD-96-123, 1996, table 3](https://www.govinfo.gov/content/pkg/GAOREPORTS-AIMD-96-123/pdf/GAOREPORTS-AIMD-96-123.pdf) “Tax benefits under FSLIC assistance agreements \| 7.5” For buyers of failed thrifts. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Losses of failed thrifts | The figure of the deposit insurer is used and not that of the audit office. | No reason on record. The audit figure adds tax benefits and is the high value. | Use the audit figure. | +$17B |
| Losses of failed thrifts | None of it is shown as a loss to society. | The money went to depositors, borrowers and fraudsters. Part was real waste, but no source splits it. |  |  |
| Losses of failed thrifts | Spending over ten years is priced as dollars of 1991. | No yearly split was used. 1991 is about the middle of 1986 to 1995. |  |  |
| Losses of failed thrifts | Interest on the money that was borrowed for the rescue is left out. | The source leaves it out. |  |  |
| Waste in failed projects and cost of the rescue | The $200B of lost output from the Congressional Budget Office is not added. | It comes from a model of a different kind and covers the same waste. |  |  |
| the whole record | The fiscal cost of Laeven and Valencia (3.7 percent of national output) is not used. | It is mostly the same transfer. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: a money loss with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Laeven and Valencia give zero output loss for this episode, while the US Congressional Budget Office (1992) put lost national output at $200 billion for 1981 to 1990. The fiscal cost is the better measured figure. It is a transfer, so the loss to society is shown as zero with a part missing; the true value is well above zero. Nominal dollars spent over 1986 to 1995 are treated as 1991 dollars. The FDIC article was read on a copy hosted by a trade publication.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [FDIC Banking Review (Curry and Shibut)](https://www.workingre.com/wp-content/uploads/2013/08/cost-of-SL.pdf) | total_economic | USD 153,000,000,000 (1991) | Accounting loss on failed thrifts: $124 billion paid by taxpayers and $29 billion by the industry. Excludes interest on the money borrowed to pay for it and any lost output. |
| [Laeven and Valencia, IMF Working Paper 26/94 (gross fiscal cost, United States 1988)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | other | USD 193,748,206,000 (1988) | gross fiscal cost of 3.7% of GDP, converted to dollars by us. Government support to banks, mostly a transfer from taxpayers to depositors and creditors, so it is not added to the output loss. |
| [Federal Reserve Bank of Cleveland, citing Congressional Budget Office (1992)](https://fraser.stlouisfed.org/files/docs/historical/frbclev/econcomm/econcomm_19930101.pdf) | gdp_output | USD 200,000,000,000 (1990) | Lost national output in 1981 to 1990 from money put into worthless projects, by a model. Nearly $500B by 2000. Another measure of the same waste; do not add to the failed-thrift loss. The first report was not read. |
