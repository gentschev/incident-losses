# US crypto investment fraud, 2023 (annual total)

`us-crypto-investment-fraud-2023` · fraud · started 2023 · confidence medium

Yearly total of losses reported to the FBI from fake crypto investments, mostly long-running trust scams known as pig butchering.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $4.18B | $4.18B | $6.34B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $4.18B | $4.18B | $6.34B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Reported losses to fake crypto investments: victim_financial_loss | 4,184.1 | 4,184.1 | 6,339.5 | 0 | adopted |

### 1. Reported losses to fake crypto investments

Losses reported by victims. High allows for unreported losses: US Treasury's figure of $10 billion for 2024 was 66% higher than 2023, which implies about $6 billion.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `reported_2023` | 3,960,000,000 | 3,960,000,000 |
| central | `reported_2023` | 3,960,000,000 | 3,960,000,000 |
| high | `treasury_2024/treasury_growth` | 6,024,096,386 | 6,000,000,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `reported_2023` | 3,960,000,000 | USD | [FBI Internet Crime Complaint Center (IC3), 2023 report](https://www.ic3.gov/AnnualReport/Reports/2023_IC3Report.pdf) “$3.96 billion in 2023” Investment fraud with a crypto link. Reported by victims and not checked. |
| `treasury_2024` | 10,000,000,000 | USD | [US Treasury, 2025](http://home.treasury.gov/news/press-releases/sb0278) “Americans lost at least $10 billion to Southeast Asia-based scam operations in 2024, a 66 percent increase over the prior year” All scams run from Southeast Asia against Americans, unreported ones included. Method not given. |
| `treasury_growth` | 1.66 | ratio | [US Treasury, 2025](http://home.treasury.gov/news/press-releases/sb0278) “Americans lost at least $10 billion to Southeast Asia-based scam operations in 2024, a 66 percent increase over the prior year” 66 percent more than in 2023. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Reported losses to fake crypto investments | Use a Treasury figure with a wider scope for the high value | It is the only official figure that allows for losses nobody reported. It covers all scams run from Southeast Asia, not only crypto investments, and its method is not given. | Scale the reported losses by a survey-based reporting rate | not worked out |
| Reported losses to fake crypto investments | Do not raise the central value for unreported losses | The number counts complaints. No measured reporting rate was read. | Use the high value as the central value | +$2.18B |
| the whole record | Record a yearly total as one record | The crimes are many and separate. The record is marked as a yearly total so that it is not used as one event in a size distribution. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules out physical injury: theft of money. Distress of victims is not counted.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

A yearly total of many separate crimes, not one event: do not use it as a single event in a size distribution. Reported by victims and not checked. Recoveries are small.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [FBI Internet Crime Complaint Center (IC3) 2023 report](https://www.ic3.gov/AnnualReport/Reports/2023_IC3Report.pdf) | victim_financial_loss | USD 3,960,000,000 (2023) | Reports with a crypto link only. |
