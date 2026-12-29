# Balasore train collision

`balasore-2023` · transport · started 2023-06-02 · confidence medium

Faulty signalling work sent a passenger train into a stationary freight; a third train was hit.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $4.4M | $9.37M | $16.9M |
| Loss to society | $4.02M | $8.42M | $14.5M |
| Loss to those harmed, lives and injuries priced | $685M | $1.65B | $5.96B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Coaches, locomotive and track: property_damage | 3.1 | 6.0 | 8.3 | 1 | calculated |
| 2 | Medical care: health_care | 0.3 | 0.8 | 1.9 | 1 | calculated |
| 3 | Rescue and clearing the line: response_cleanup | 0.2 | 0.5 | 1.2 | 1 | assumed |
| 4 | Cancelled and diverted trains: business_interruption | 0.8 | 1.9 | 4.7 | 0.5 | assumed |
| 5 | Lawyers and administration: legal_admin | 0.1 | 0.2 | 0.7 | 1 | calculated |
| 6 | Compensation to victims: death_injury_compensation (beside the loss, not added) | 6.6 | 6.6 | 8.2 | 0 | adopted |

### 1. Coaches, locomotive and track

24 derailed coaches (21 on one train, 3 on the other) at Rs 20M each and a locomotive at Rs 120M, at 70 percent of the price new for wear, plus an allowance of Rs 50M for goods wagons and track. Low is the first estimate of the railway, Rs 240M. High takes full prices, without wear.

| | Formula | Gives | Stored, INR of 2023 |
|---|---|---|---|
| low | `railway_first_estimate` | 240,000,000 | 240,000,000 |
| central | `(coaches * cost_coach + cost_locomotive) * value_left + wagons_and_track` | 470,000,000 | 470,000,000 |
| high | `coaches * cost_coach + cost_locomotive + wagons_and_track` | 650,000,000 | 650,000,000 |

To 2025 US dollars: divide by 82.6 INR for a dollar, then multiply by 1.0566 (US consumer prices).

### 2. Medical care

About 1,200 injured at 50,000 rupees each. The unit cost is assumed. Low and high are the standard range for our own assumptions (0.4 and 2.5 times).

| | Formula | Gives | Stored, INR of 2023 |
|---|---|---|---|
| low | `(injured * cost_injured) * range_allowance_low` | 24,000,000 | 24,000,000 |
| central | `injured * cost_injured` | 60,000,000 | 60,000,000 |
| high | `(injured * cost_injured) * range_allowance_high` | 150,000,000 | 150,000,000 |

To 2025 US dollars: divide by 82.6 INR for a dollar, then multiply by 1.0566 (US consumer prices).

### 3. Rescue and clearing the line

18 hours of rescue and two days of clearing the line: about 3,000 people for three days at Rs 2,000, and an allowance of Rs 20M for heavy machines. Low and high are the standard range for our own assumptions (0.4 and 2.5 times).

| | Formula | Gives | Stored, INR of 2023 |
|---|---|---|---|
| low | `(workers * days * day_cost + machines) * range_allowance_low` | 15,200,000 | 15,200,000 |
| central | `workers * days * day_cost + machines` | 38,000,000 | 38,000,000 |
| high | `(workers * days * day_cost + machines) * range_allowance_high` | 95,000,000 | 95,000,000 |

To 2025 US dollars: divide by 82.6 INR for a dollar, then multiply by 1.0566 (US consumer prices).

### 4. Cancelled and diverted trains

123 trains cancelled with about 1,200 passengers each at Rs 600 = Rs 89M, plus about Rs 60M for 56 diverted trains and freight. The number of trains is from the railway, the rest is assumed. The line reopened after 51 hours. Low and high are the standard range for our own assumptions (0.4 and 2.5 times).

| | Formula | Gives | Stored, INR of 2023 |
|---|---|---|---|
| low | `(trains_cancelled * passengers * fare + diverted_and_freight) * range_allowance_low` | 59,424,000 | 59,400,000 |
| central | `trains_cancelled * passengers * fare + diverted_and_freight` | 148,560,000 | 149,000,000 |
| high | `(trains_cancelled * passengers * fare + diverted_and_freight) * range_allowance_high` | 371,400,000 | 371,000,000 |

To 2025 US dollars: divide by 82.6 INR for a dollar, then multiply by 1.0566 (US consumer prices).

### 5. Lawyers and administration

3 percent (1 to 10) of the compensation.

| | Formula | Gives | Stored, INR of 2023 |
|---|---|---|---|
| low | `paid * legal_other_low` | 5,137,000 | 5,140,000 |
| central | `paid * legal_other_central` | 15,411,000 | 15,400,000 |
| high | `paid * legal_other_high` | 51,370,000 | 51,400,000 |

To 2025 US dollars: divide by 82.6 INR for a dollar, then multiply by 1.0566 (US consumer prices).

### 6. Compensation to victims

Rs 51.37 crore of official payments to families and injured people by December 2023. Low is this sum. High is the standard range for booked costs (1.25 times), for claims decided later.

| | Formula | Gives | Stored, INR of 2023 |
|---|---|---|---|
| low | `paid` | 513,700,000 | 514,000,000 |
| central | `paid` | 513,700,000 | 514,000,000 |
| high | `paid * range_reported_high` | 642,125,000 | 642,000,000 |

To 2025 US dollars: divide by 82.6 INR for a dollar, then multiply by 1.0566 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `railway_first_estimate` | 240,000,000 | INR | [Editorji Bengali](https://www.editorji.com/bengali/india-news/due-to-the-train-accident-in-balasore-the-loss-of-railways-so-far-is-about-24-crores-1685873747693) |
| `cost_coach` | 20,000,000 | INR | [New Indian Express 2022](https://www.newindianexpress.com/nation/2022/Aug/27/railwayreplacing-all-conventional-coaches-with-lhb-to-ensure-zero-casulty-in-derailment-2492010.html) “The railways is spending Rs 2 crore on the manufacturing of each LHB coach” |
| `cost_locomotive` | 120,000,000 | INR | [All India Forum Against Privatisation](https://aifap.org.in/railway-production-units) “at a cost of Rs.12 crore each” |
| `injured` | 1,200 | people | **Our judgement.** Rounded from 1,175 people taken to hospital (Odisha government). |
| `cost_injured` | 50,000 | INR of 2023 a person | **Our judgement.** Assumed. |
| `trains_cancelled` | 123 | trains | [Business Standard, live page of June 2023](https://www.business-standard.com/india-news/live-updates-288-dead-803-injured-after-horrific-3-train-crash-in-odisha-123060400008_1.html) “The railways has cancelled 123 trains, diverted 56” |
| `passengers` | 1,200 | people a train | **Our judgement.** Assumed. |
| `fare` | 600 | INR of 2023 a person | **Our judgement.** Assumed. |
| `diverted_and_freight` | 60,000,000 | INR of 2023 | **Our judgement.** 56 diverted trains and freight. Assumed. |
| `paid` | 513,700,000 | INR | [Business Standard (PTI), December 2023](https://www.business-standard.com/india-news/balasore-tragedy-rs-51-37-cr-disbursed-as-ex-gratia-payment-to-next-of-kin-123121500894_1.html) “a payment of Rs 51.37 crore as ex-gratia and compensation” |
| `coaches` | 24 | coaches | [BBC News, June 2023](https://www.bbc.co.uk/news/world-asia-india-65796173) “The impact caused 21 carriages from the Coromandel Express to derail” 21 on one train and the last coaches of the other. The BBC says two for the second train, other reports three (https://litci.org/en/the-balasore-disaster-and-the-slow-dying-of-indias-railway); we take three. |
| `value_left` | 0.7 | share of the price new | **Our judgement.** Assumed: about a third of the life of coaches and locomotive was used up. |
| `wagons_and_track` | 50,000,000 | INR of 2023 | **Our judgement.** Allowance. Damaged goods wagons and some hundred metres of track, about the price of two or three coaches. |
| `workers` | 3,000 | people | **Our judgement.** Assumed, from the "several thousand people" in the reports. |
| `days` | 3 | days | **Our judgement.** 18 hours of rescue and two days of clearing the line. |
| `day_cost` | 2,000 | INR of 2023 a person | **Our judgement.** Assumed, with food and transport. |
| `machines` | 20,000,000 | INR of 2023 | **Our judgement.** Allowance. Heavy cranes, rescue trains and ambulances for three days, about as much as the people. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Coaches, locomotive and track | Built up from the number of coaches at the price of new ones, less 30 percent for wear. | The estimate of the railway came a day or two after the crash, before the coaches had been inspected. | The first estimate of the railway. | −$2.94M |
| Coaches, locomotive and track | All 24 derailed coaches count as lost. | The crash happened at high speed. No count of scrapped coaches was found. | Part of them was repaired. | not worked out |

## Lives and injuries

Deaths: 296 / 296 / 296 (low / central / high). Railway Ministry via PTI

Serious injuries: 382 / 382 / 1175 (low / central / high). 382 people were still in hospital two days later; 1,175 had been taken there, most sent home at once (Odisha government).

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Unit prices used in the build-up: https://www.newindianexpress.com/nation/2022/Aug/27/railwayreplacing-all-conventional-coaches-with-lhb-to-ensure-zero-casulty-in-derailment-2492010.html, https://aifap.org.in/railway-production-units.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Business Standard (PTI)](https://www.business-standard.com/india-news/balasore-tragedy-rs-51-37-cr-disbursed-as-ex-gratia-payment-to-next-of-kin-123121500894_1.html) | settlement_compensation | INR 513,700,000 (2023) | Official compensation paid. |
| [Editorji Bengali](https://www.editorji.com/bengali/india-news/due-to-the-train-accident-in-balasore-the-loss-of-railways-so-far-is-about-24-crores-1685873747693) | direct_damage | INR 240,000,000 (2023) | Preliminary railway asset damage, about 24 crore rupees. |
