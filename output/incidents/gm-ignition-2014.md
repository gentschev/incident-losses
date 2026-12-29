# GM ignition switch defect

`gm-ignition-2014` · transport · started 2014-02 · confidence medium

Switches could cut power and disable airbags; known internally for about a decade.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.01B | $1.11B | $1.56B |
| Loss to society | $1.01B | $1.11B | $1.56B |
| Loss to those harmed, lives and injuries priced | $1.27B | $1.74B | $3.73B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Repair of ignition switches: response_cleanup | 924.7 | 924.7 | 1,155.9 | 1 | adopted |
| 2 | Wrecked cars: property_damage | 2.6 | 6.5 | 16.3 | 1 | calculated |
| 3 | Payments to victims: death_injury_compensation (beside the loss, not added) | 807.5 | 1,181.7 | 1,480.6 | 0 | calculated |
| 4 | Lawyers and administration: legal_admin | 80.7 | 173.9 | 389.8 | 1 | calculated |

### 1. Repair of ignition switches

Repair of ignition switches and cylinders in the recalled cars (General Motors annual report 2014). The cost was booked, so low equals central. High adds a quarter, the standard for booked costs, for costs booked later.

| | Formula | Gives | Stored, USD of 2014 |
|---|---|---|---|
| low | `repair_cost` | 680,000,000 | 680,000,000 |
| central | `repair_cost` | 680,000,000 | 680,000,000 |
| high | `repair_cost * range_reported_high` | 850,000,000 | 850,000,000 |

To 2025 US dollars: multiply by 1.3599 (US consumer prices).

### 2. Wrecked cars

399 accepted death and injury claims, each taken as one wrecked car worth about $12,000 = $4.8M. Low and high are the standard range for an amount that rests on our own assumption (0.4 and 2.5 times).

| | Formula | Gives | Stored, USD of 2014 |
|---|---|---|---|
| low | `(claims_accepted * car_value) * range_allowance_low` | 1,915,200 | 1,920,000 |
| central | `claims_accepted * car_value` | 4,788,000 | 4,790,000 |
| high | `(claims_accepted * car_value) * range_allowance_high` | 11,970,000 | 12,000,000 |

To 2025 US dollars: multiply by 1.3599 (US consumer prices).

### 3. Payments to victims

$594.5M paid by the compensation fund on 399 claims, plus $275M for 1,385 death and injury cases, part of a $575M settlement that also covered shareholders. Low is the fund alone. High adds a quarter, the standard for reported amounts, for cases settled later.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `fund_paid` | 594,500,000 | 594,500,000 |
| central | `fund_paid + suits_injury_part` | 869,500,000 | 870,000,000 |
| high | `(fund_paid + suits_injury_part) * range_reported_high` | 1,086,875,000 | 1,090,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

### 4. Lawyers and administration

10 percent of the $594.5 million paid by the compensation fund, where claimants did not have to sue, plus 25 percent of the $275 million settled in US courts. High is 33 percent of both. Low is 10 percent of the fund alone.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `fund_paid * legal_injury_low` | 59,450,000 | 59,400,000 |
| central | `fund_paid * legal_injury_low + suits_injury_part * legal_injury_central` | 128,200,000 | 128,000,000 |
| high | `(fund_paid + suits_injury_part) * legal_injury_high` | 286,935,000 | 287,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `repair_cost` | 680,000,000 | USD | [GM 10-K 2014, 2015](https://www.sec.gov/Archives/edgar/data/1467858/000146785815000036/R20.htm) “approximately $680 million for 2.6 million vehicles to repair ignition switches” Ignition switch repair only. |
| `fund_paid` | 594,500,000 | USD | [CBS News Detroit, 2015](https://www.cbsnews.com/detroit/news/gm-ignition-switch-fund-pays-out-594-5-million-on-399-claims) “GM Ignition Switch Fund Pays Out $594.5 Million On 399 Claims” Compensation fund, 399 accepted claims for deaths and injuries. |
| `suits_injury_part` | 275,000,000 | USD | [CBC News](https://www.cbc.ca/news/business/gm-ignition-switch-lawsuit-1.4082918) Part of the $575 million settlement for 1,385 death and injury cases. The other $300 million went to shareholders. |
| `car_value` | 12,000 | USD a car | **Our judgement.** Rounded. Used small cars about eight years old were worth less, newer ones more. |
| `claims_accepted` | 399 | claims | **Our judgement.** Accepted by the compensation fund; one wrecked car each. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Repair of ignition switches | Only the ignition switch repair counts, not the $4.1B for all 2014 recalls. | The rest covers unrelated recalls. | All 2014 recall costs. | not worked out |
| Wrecked cars | One car worth about $12,000 per accepted death or injury claim. | No count of crashed cars was found. |  |  |
| Lawyers and administration | Fund claims are costed at the low rate of 10 percent and court settlements at 25 percent. | Claimants to the fund did not have to sue. | 25 percent on both. | +$121M |
| the whole record | The $900M forfeiture to the US government is left out. | Fines and penalties are never counted. |  |  |
| the whole record | The total is about $1B and includes lawyers' cost. | Without lawyers it is about $0.93B. A small change in the lawyers row moves the record across $1B. |  |  |

## Lives and injuries

Deaths: 124 / 124 / 124 (low / central / high). GM compensation fund

Serious injuries: 18 / 18 / 275 (low / central / high). Final report of the claims facility, 2015: 18 people with permanent injuries. Another 257 needed hospital or outpatient care; the report does not separate them

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The $4.1B covers unrelated recalls. The total is close to $1 billion: without the calculated cost of lawyers it is about $0.93 billion.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [GM 10-K 2014](https://www.sec.gov/Archives/edgar/data/1467858/000146785815000036/R20.htm) | response_cleanup | USD 680,000,000 (2014) | Ignition switch repair only. |
| [CNN Money](https://money.cnn.com/2015/02/04/news/companies/gm-earnings-recall-costs/index.html) | other | USD 4,100,000,000 (2014) | All 2014 recalls, not just ignition; often mis-attributed. |
| [US Department of Justice, Southern District of New York](https://www.justice.gov/usao-sdny/pr/manhattan-us-attorney-announces-criminal-charges-against-general-motors-and-deferred) | fine_penalty | USD 900,000,000 (2015) | Criminal forfeiture, a transfer. |
| [CBS News Detroit](https://www.cbsnews.com/detroit/news/gm-ignition-switch-fund-pays-out-594-5-million-on-399-claims) | settlement_compensation | USD 594,500,000 (2015) | Compensation fund, 399 accepted claims for deaths and injuries. |
