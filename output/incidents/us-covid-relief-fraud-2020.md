# US Covid-19 relief fraud

`us-covid-relief-fraud-2020` · fraud · started 2020-03 · confidence medium

Emergency unemployment pay and business loans went out fast with few checks, and criminals and ineligible people took a large share.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $160B | $231B | $361B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $160B | $231B | $361B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Unemployment insurance fraud, less recoveries: victim_financial_loss | 117,385.6 | 138,177.6 | 158,969.5 | 0 | adjusted |
| 2 | Business loan and grant fraud: victim_financial_loss | 42,772.1 | 92,672.8 | 201,979.2 | 0 | calculated |

### 1. Unemployment insurance fraud, less recoveries

Unemployment insurance: range of $100B to $135B from the US Government Accountability Office and its midpoint, less about $1.2B that states had recovered.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `ui_fraud_low-ui_recovered` | 98,800,000,000 | 98,800,000,000 |
| central | `mean(ui_fraud_low,ui_fraud_high)-ui_recovered` | 116,300,000,000 | 116,300,000,000 |
| high | `ui_fraud_high-ui_recovered` | 133,800,000,000 | 133,800,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 2. Business loan and grant fraud

Business loans and grants. Low: the agency's own $36B. High: the Inspector General's $200B less the $30B seized or returned. Central: geometric mean of the two (our judgement), because two offices of one agency differ by a factor of 5.5.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `sba_management` | 36,000,000,000 | 36,000,000,000 |
| central | `geomean(sba_management,sba_inspector-sba_returned)` | 78,230,428,862 | 78,000,000,000 |
| high | `sba_inspector-sba_returned` | 170,000,000,000 | 170,000,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `ui_fraud_low` | 100,000,000,000 | USD | [US Government Accountability Office, GAO-23-106696, September 2023](https://www.gao.gov/assets/gao-23-106696.pdf) “was likely between $100 billion and $135 billion” Estimated from a sample of claims. |
| `ui_fraud_high` | 135,000,000,000 | USD | [US Government Accountability Office, GAO-23-106696, September 2023](https://www.gao.gov/assets/gao-23-106696.pdf) “was likely between $100 billion and $135 billion” 11 to 15 percent of the benefits paid. |
| `ui_recovered` | 1,200,000,000 | USD | [US Government Accountability Office, GAO-23-106696, September 2023](https://www.gao.gov/assets/gao-23-106696.pdf) “recoveries of $1.2 billion” Reported by the states for March 2020 to March 2023. |
| `sba_management` | 36,000,000,000 | USD | [US Small Business Administration, June 2023](https://www.sba.gov/article/2023/06/27/us-small-business-administration-releases-report-anti-fraud-control-measures-pandemic-relief) “The agency estimates $36 billion of $1.2 trillion in pandemic relief emergency program funds were obtained fraudulently” The agency had a reason to report a low number. |
| `sba_inspector` | 200,000,000,000 | USD | [Small Business Administration, Inspector General, report 23-09, June 2023](https://www.sba.gov/document/report-23-09-covid-19-pandemic-eidl-ppp-loan-fraud-landscape) “SBA disbursed over $200 billion in potentially fraudulent” Loans with warning signs of fraud. Not confirmed case by case. |
| `sba_returned` | 30,000,000,000 | USD | [Small Business Administration, Inspector General, report 23-09, June 2023](https://www.sba.gov/document/report-23-09-covid-19-pandemic-eidl-ppp-loan-fraud-landscape) “nearly $30 billion in COVID-19 EIDL and PPP funds being seized or returned to SBA” |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Business loan and grant fraud | Central value is the geometric mean of the two offices | The two offices of one agency differ by a factor of 5.5 on the same loans, and nothing on record shows which is closer. | Use the arithmetic mean | +$29.7B |
| Business loan and grant fraud | Take the seized or returned $30 billion off the high figure only | The basis gives it for the Inspector General's figure. It does not say whether the agency's $36 billion is before or after returns. | Take it off neither figure | +$8.14B |
| Unemployment insurance fraud, less recoveries | Use the midpoint of the range | The source gives a range from a sample and no central value. | Use the low end | −$20.8B |
| Unemployment insurance fraud, less recoveries | Deduct only the $1.2 billion recovered by states to March 2023 | It is the only recovery figure read for these claims. | Also deduct later recoveries, which were not looked up | not worked out |
| the whole record | Leave out the auditors' figure of $233 to $521 billion a year for fraud in all federal spending | It covers all programmes in 2018 to 2022 and overlaps with this record. It must not be added. |  |  |
| the whole record | Book no legal or enforcement cost | No reason on record. The investigations are not mentioned in the basis. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules out physical injury: theft of money. Distress of victims is not counted.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Two offices of one agency differ by a factor of 5.5 on the same loans. GAO's separate figure of $233-521 billion a year covers fraud in all federal spending for 2018-22 and must not be added; see memo_items in meta.json.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Government Accountability Office (unemployment insurance)](https://www.gao.gov/assets/gao-23-106696.pdf) | victim_financial_loss | USD 100,000,000,000 to 135,000,000,000 (2021) | Estimated from a sample of claims. 11% to 15% of benefits paid. |
| [Small Business Administration, Inspector General](https://www.sba.gov/document/report-23-09-covid-19-pandemic-eidl-ppp-loan-fraud-landscape) | victim_financial_loss | USD 200,000,000,000 (2021) | Loans with fraud warning signs. 'Potentially fraudulent', not confirmed. |
| [Small Business Administration, management](https://www.sba.gov/article/2023/06/27/us-small-business-administration-releases-report-anti-fraud-control-measures-pandemic-relief) | victim_financial_loss | USD 36,000,000,000 (2021) | The same programmes after the agency reviewed flagged loans. The agency has a reason to report a low number. |
