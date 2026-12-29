# US crypto investment fraud, 2025 (annual total)

`us-crypto-investment-fraud-2025` · fraud · started 2025 · confidence medium

Yearly total of losses reported to the FBI from fake crypto investments, mostly long-running trust scams known as pig butchering.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $7.2B | $7.2B | $12.4B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $7.2B | $7.2B | $12.4B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Reported losses to fake crypto investments: victim_financial_loss | 7,200.0 | 7,200.0 | 12,400.0 | 0 | adopted |

### 1. Reported losses to fake crypto investments

Losses reported by victims. High allows for unreported losses: same ratio as Treasury's 2024 figure to the FBI's 2024 figure.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `reported_2025` | 7,200,000,000 | 7,200,000,000 |
| central | `reported_2025` | 7,200,000,000 | 7,200,000,000 |
| high | `reported_2025*treasury_2024/reported_2024` | 12,372,130,872 | 12,400,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `reported_2025` | 7,200,000,000 | USD | [FBI Internet Crime Complaint Center (IC3), 2025 report](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf) “Cryptocurrency investment fraud was the highest source of financial losses to Americans in 2025 with $7.2 billion reported in losses” |
| `treasury_2024` | 10,000,000,000 | USD | [US Treasury, 2025](http://home.treasury.gov/news/press-releases/sb0278) “Americans lost at least $10 billion to Southeast Asia-based scam operations in 2024, a 66 percent increase over the prior year” All scams run from Southeast Asia against Americans in 2024. |
| `reported_2024` | 5,819,531,069 | USD | [FBI Internet Crime Complaint Center (IC3), 2024 report](https://www.ic3.gov/AnnualReport/Reports/2024_IC3Report.pdf) “$5.8 Billion in Losses” Exact figure from the table of the report. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Reported losses to fake crypto investments | High keeps the 2024 ratio between the Treasury figure and the FBI figure | Treasury gave no figure for 2025 in what was read. | Use the Treasury figure of 2024 unchanged as the high value | not worked out |
| Reported losses to fake crypto investments | Do not raise the central value for unreported losses | The number counts complaints. No measured reporting rate was read. | Use the high value as the central value | +$5.17B |
| the whole record | Leave out the worldwide figure of $64 billion a year | It is built from assumed earnings per scam worker and cannot be compared with reported losses. |  |  |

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
| [FBI Internet Crime Complaint Center (IC3) 2025 report](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf) | victim_financial_loss | USD 7,200,000,000 (2025) | Crypto investment fraud only. |
| [FBI Internet Crime Complaint Center (IC3) 2025 report (investment scams using AI)](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf) | victim_financial_loss | USD 632,000,000 (2025) | Investment complaints where the victim reported AI use. Overlaps with the figure above. All AI-related complaints came to $893 million. |
| [US Institute of Peace, cited by the FBI](https://www.fbi.gov/contact-us/field-offices/sandiego/news/fbi-san-diego-investigation-leads-to-up-to-10-million-state-department-reward-for-information-on-tai-chang-scam-center-seizure-of-malicious-domain-used-by-compound) | victim_financial_loss | USD 64,000,000,000 (2023) | Worldwide yearly take of scam syndicates, built from assumed earnings per worker. Not comparable with reported losses. |
