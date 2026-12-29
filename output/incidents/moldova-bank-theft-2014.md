# Moldovan bank theft

`moldova-bank-theft-2014` · fraud · started 2014-11 · confidence high

Three banks were emptied through loans to linked companies.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $816M | $1.08B | $1.36B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $816M | $1.08B | $1.36B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Emergency loans not repaid: victim_financial_loss | 816.0 | 1,082.5 | 1,359.9 | 0 | calculated |
| 2 | Lawyers and administration: legal_admin | not measured | not measured | not measured | 1 |  |

### 1. Emergency loans not repaid

Central: emergency loans of 14.12 billion lei less 2.95 billion repaid by September 2026 (Finance Ministry), at the average rate of 2014. Low: money traced abroad. High: the central bank's upper figure, before recoveries.

| | Formula | Gives | Stored, USD of 2014 |
|---|---|---|---|
| low | `traced` | 600,000,000 | 600,000,000 |
| central | `(loans - repaid) / fx("MDL", 2014)` | 795,618,006 | 796,000,000 |
| high | `missing` | 1,000,000,000 | 1,000,000,000 |

To 2025 US dollars: multiply by 1.3599 (US consumer prices).

### 2. Lawyers and administration

The cost of courts, lawyers and liquidators was not looked up. The other large frauds have such a row, so this total is a little too low beside them.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `loans` | 14,120,000,000 | MDL | [Ministry of Finance, via Moldova 1](https://moldova1.md/p/87858) “issued emergency loans totaling 14.12 billion lei to cover the resulting financial shortfalls” Emergency loans to the three banks. |
| `repaid` | 2,953,000,000 | MDL | [Ministry of Finance, via Moldova 1](https://moldova1.md/p/87858) “remained at 2 billion 953 million lei” Repaid by September 2026, with interest. |
| `traced` | 600,000,000 | USD | [National Bank of Moldova, on the Kroll report](https://www.bnm.md/en/content/briefing-kroll-and-steptoe-johnson-investigation) “more than USD 600 million that was dissipated” Traced as sent abroad. |
| `missing` | 1,000,000,000 | USD | [National Bank of Moldova, on the Kroll report](https://www.bnm.md/en/content/briefing-kroll-and-steptoe-johnson-investigation) “the disappearance of up to USD 1 billion” Before recoveries. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Emergency loans not repaid | The state's emergency loans stand for the money taken. | They filled the hole that the theft left, and the Ministry of Finance publishes what has been repaid. | Use the money that Kroll traced abroad. | −$267M |
| Emergency loans not repaid | Nothing counts as a loss to society. | The thieves gained what the banks lost. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). Zero by type of event: a loss of money with no accident or violence. Illness from stress was not researched.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

About one-eighth of the country's yearly output, so the damage relative to the economy exceeds most larger frauds. About a fifth of the emergency loans had been repaid by 2026. Dated by when it was found or collapsed; the conduct began in 2012.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [National Bank of Moldova](https://www.bnm.md/en/content/briefing-kroll-and-steptoe-johnson-investigation) | victim_financial_loss | USD 1,000,000,000 (2014) | Upper figure for money missing. |
| [National Bank of Moldova (traced by Kroll)](https://www.bnm.md/en/content/briefing-kroll-and-steptoe-johnson-investigation) | victim_financial_loss | USD 600,000,000 (2014) | Part traced as sent abroad and not used to repay older loans. |
| [Moldova 1, quoting the Ministry of Finance](https://moldova1.md/p/87858) | settlement_compensation | MDL 2,953,000,000 (2026) | Repaid of 14.12 billion lei of emergency loans, with interest. |
