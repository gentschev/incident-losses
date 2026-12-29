# MV Doña Paz collision and fire

`dona-paz-1987` · transport · started 1987-12-20 · confidence low

An overloaded ferry collided with a tanker and burned; only 24 passengers survived.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $5.11M | $7.58M | $16.1M |
| Loss to society | $5.11M | $7.58M | $16.1M |
| Loss to those harmed, lives and injuries priced | $3.55B | $22.1B | $62.2B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Ferry, tanker and cargo: property_damage | 4.5 | 5.9 | 10.7 | 1 | calculated |
| 2 | Sea search and inquiries: response_cleanup | 0.6 | 1.4 | 3.4 | 1 | assumed |
| 3 | Payments to families: death_injury_compensation (beside the loss, not added) | 7.8 | 11.7 | 19.5 | 0 | calculated |
| 4 | Lawyers and administration: legal_admin | 0.1 | 0.4 | 2.0 | 1 | calculated |

### 1. Ferry, tanker and cargo

Ferry insured for P25M plus the tanker's petroleum cargo, insured for P7.46M (Supreme Court, G.R. 159213), plus about P10M for the tanker Vector (judgement). Low is the two insured amounts. High assumes that the ships were insured for half their value. Insured values stand for market value.

| | Formula | Gives | Stored, PHP of 1987 |
|---|---|---|---|
| low | `ferry_insured + cargo_insured` | 32,455,421 | 32,500,000 |
| central | `ferry_insured + cargo_insured + tanker_value` | 42,455,421 | 42,500,000 |
| high | `(ferry_insured + tanker_value) / insured_part + cargo_insured` | 77,455,421 | 77,500,000 |

To 2025 US dollars: divide by 20.57 PHP for a dollar, then multiply by 2.8334 (US consumer prices).

### 2. Sea search and inquiries

A sea search by navy, coast guard and merchant ships for about a week at an assumed P1M a day, plus P3M for inquiries. The wrecks were not raised. No published figure was found. Low and high are the standard range for an amount that rests on our own assumption (0.4 and 2.5 times).

| | Formula | Gives | Stored, PHP of 1987 |
|---|---|---|---|
| low | `(search_days * search_day + inquiries) * range_allowance_low` | 4,000,000 | 4,000,000 |
| central | `search_days * search_day + inquiries` | 10,000,000 | 10,000,000 |
| high | `(search_days * search_day + inquiries) * range_allowance_high` | 25,000,000 | 25,000,000 |

To 2025 US dollars: divide by 20.57 PHP for a dollar, then multiply by 2.8334 (US consumer prices).

### 3. Payments to families

About 1,500 claimants at P200,000 to P400,000 each; central takes the middle, low and high the two ends. High adds a quarter for the small offers that the owner made apart.

| | Formula | Gives | Stored, PHP of 2017 |
|---|---|---|---|
| low | `claimants * per_claim_low` | 300,000,000 | 300,000,000 |
| central | `claimants * mean(per_claim_low, per_claim_high)` | 450,000,000 | 450,000,000 |
| high | `claimants * per_claim_high * range_reported_high` | 750,000,000 | 750,000,000 |

To 2025 US dollars: divide by 50.4 PHP for a dollar, then multiply by 1.3134 (US consumer prices).

### 4. Lawyers and administration

Lawyers and administration: 3 percent (1 to 10) of the payments to victims, the rate for settlements outside US injury suits.

| | Formula | Gives | Stored, PHP of 2017 |
|---|---|---|---|
| low | `(payments_low) * legal_other_low` | 3,000,000 | 3,000,000 |
| central | `(claimants * mean(per_claim_low, per_claim_high)) * legal_other_central` | 13,500,000 | 13,500,000 |
| high | `(payments_high) * legal_other_high` | 75,000,000 | 75,000,000 |

To 2025 US dollars: divide by 50.4 PHP for a dollar, then multiply by 1.3134 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `ferry_insured` | 25,000,000 | PHP | [Wikipedia, 2026](https://en.wikipedia.org/wiki/Do%C3%B1a_Paz) “Doña Paz was insured for ₱ 25,000,000” Hull/owner insurance. |
| `cargo_insured` | 7,455,421 | PHP | [Supreme Court of the Philippines, G.R. 159213, 2013](https://lawphil.net/judjuris/juri2013/jul2013/gr_159213_2013.html) “Caltex insured the petroleum cargo with respondent for P7,455,421.08” Petroleum cargo of the tanker Vector. |
| `tanker_value` | 10,000,000 | PHP | **Our judgement.** About P10M for the tanker Vector. |
| `payments_low` | 300,000,000 | PHP | `claimants * per_claim_low` Payments, low case. |
| `claimants` | 1,500 | people | [Philstar, 2017](https://www.philstar.com/nation/2017/03/05/1676695/doa-paz-survivors-heirs-get-compensation) “Around 1,500 survivors and heirs of the ill-fated M/V Doña Paz have received their claims” Caltex payments of P200,000-400,000 to about 1,500 claimants; total derived by us. |
| `per_claim_low` | 200,000 | PHP a person | [Philstar, 2017](https://www.philstar.com/nation/2017/03/05/1676695/doa-paz-survivors-heirs-get-compensation) “Around 1,500 survivors and heirs of the ill-fated M/V Doña Paz have received their claims” Caltex payments of P200,000-400,000 to about 1,500 claimants; total derived by us. |
| `per_claim_high` | 400,000 | PHP a person | [Philstar, 2017](https://www.philstar.com/nation/2017/03/05/1676695/doa-paz-survivors-heirs-get-compensation) “Around 1,500 survivors and heirs of the ill-fated M/V Doña Paz have received their claims” Caltex payments of P200,000-400,000 to about 1,500 claimants; total derived by us. |
| `payments_high` | 750,000,000 | PHP | `claimants * per_claim_high * range_reported_high` Payments, high case. |
| `insured_part` | 0.5 | share | **Our judgement.** High case: the two ships were insured for half of their value. |
| `search_days` | 7 | days | **Our judgement.** About a week. |
| `search_day` | 1,000,000 | PHP a day | **Our judgement.** Allowance. Navy, coast guard and merchant ships. |
| `inquiries` | 3,000,000 | PHP | **Our judgement.** Allowance. Marine board and court inquiries that went on for years. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Ferry, tanker and cargo | Insured values stand for market value. | No other values were found. |  |  |

## Lives and injuries

Deaths: 1700 / 4386 / 4386 (low / central / high). Philstar; court record says about 4,000 aboard

Serious injuries: 24 / 24 / 24 (low / central / high). 24 passengers survived. All are counted as badly hurt (assumed).

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Monetary loss is tiny relative to deaths; compensation says little about harm.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Wikipedia](https://en.wikipedia.org/wiki/Do%C3%B1a_Paz) | insured | PHP 25,000,000 (1987) | Hull/owner insurance. |
| [Philstar](https://www.philstar.com/nation/2017/03/05/1676695/doa-paz-survivors-heirs-get-compensation) | settlement_compensation | PHP 450,000,000 (2017) | Caltex payments of P200,000-400,000 to about 1,500 claimants; total derived by us. |
| [Supreme Court of the Philippines, G.R. 159213](https://lawphil.net/judjuris/juri2013/jul2013/gr_159213_2013.html) | insured | PHP 7,455,421 (1987) | Petroleum cargo of the tanker Vector. |
