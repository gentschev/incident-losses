# HealthCare.gov launch failure

`healthcare-gov-2013` · software_it · started 2013-10-01 · confidence medium

The federal insurance marketplace largely failed at launch and required emergency rework.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $398M | $498M | $1.03B |
| Loss to society | $398M | $498M | $1.03B |
| Loss to those harmed, lives and injuries priced | $398M | $498M | $1.03B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Overrun on six key contracts: other_loss | 398.0 | 497.5 | 1,026.8 | 1 | calculated |

### 1. Overrun on six key contracts

Six key contracts rose from $464 million to $824 million, an overrun of $360 million (US Department of Health and Human Services, Inspector General, 2014). Some of the rise may have bought planned work. Low is the standard range for booked costs. High assumes the other contracts of the $1.7 billion programme overran in the same proportion.

| | Formula | Gives | Stored, USD of 2013 |
|---|---|---|---|
| low | `(contracts_updated - contracts_original) * range_reported_low` | 288,000,000 | 288,000,000 |
| central | `contracts_updated - contracts_original` | 360,000,000 | 360,000,000 |
| high | `(contracts_updated - contracts_original) * programme_total / contracts_updated` | 742,718,447 | 743,000,000 |

To 2025 US dollars: multiply by 1.3820 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `contracts_original` | 464,000,000 | USD | [HHS Office of Inspector General, OEI-06-14-00350](https://oig.hhs.gov/oei/reports/oei-06-14-00350.pdf) “originally estimated the contract value for six key Federal Marketplace contracts to be $464 million” |
| `contracts_updated` | 824,000,000 | USD | [HHS Office of Inspector General, OEI-06-14-00350](https://oig.hhs.gov/oei/reports/oei-06-14-00350.pdf) “had updated the estimated value of these contracts to $824 million” |
| `programme_total` | 1,700,000,000 | USD | [HHS Office of Inspector General, overview of 60 contracts](https://oig.hhs.gov/reports/all/2014/an-overview-of-60-contracts-that-contributed-to-the-development-and-operation-of-the-federal-marketplace/) “totaled $1.7 billion” Original estimated value of all 60 contracts. |

Standard values from `data/cost_model.toml`: `range_reported_low` = 0.8.

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [HHS OIG contracts overview](https://oig.hhs.gov/reports/all/2014/an-overview-of-60-contracts-that-contributed-to-the-development-and-operation-of-the-federal-marketplace/) | other | USD 1,700,000,000 (2013) | Original estimated value of 60 contracts; mostly not waste |
