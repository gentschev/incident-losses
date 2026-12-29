# Alar in apples

`alar-apple-scare-1989` · product_health · started 1989-02-26 · confidence low

A television report said a chemical used on apples was a serious cancer risk for children. Apple sales fell sharply. The regulator later put the risk at about 25 times lower.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.67M | $3.29M | $9.01M |
| Loss to society | $866,101 | $1.94M | $6.73M |
| Loss to those harmed, lives and injuries priced | $1.67M | $3.29M | $9.01M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Unused Alar taken back: response_cleanup | 0.6 | 1.5 | 6.0 | 1 | assumed |
| 2 | Lost margin on Alar: business_interruption | 1.1 | 1.8 | 3.0 | 0.25 | calculated |
| 3 | Lost revenue of apple growers: induced_response (beside the loss, not added) | 202.6 | 337.6 | 649.3 | 0.25 | adopted |

### 1. Unused Alar taken back

Uniroyal took back unused Alar in the US for refund in June 1989. We assume a quarter of a year's US sales. Low is the standard range for our own assumptions (0.4 times). High is a full year of US sales.

| | Formula | Gives | Stored, USD of 1989 |
|---|---|---|---|
| low | `sales_1988 * us_share * stock_share * range_allowance_low` | 230,000 | 230,000 |
| central | `sales_1988 * us_share * stock_share` | 575,000 | 575,000 |
| high | `sales_1988 * us_share` | 2,300,000 | 2,300,000 |

To 2025 US dollars: multiply by 2.5970 (US consumer prices).

### 2. Lost margin on Alar

One year of lost margin on Alar: US sales of about $2.3M, half of the $4.6M sold in 1988 (Chemical and Engineering News), times 30 percent, our default for makers of goods. Low and high are the standard range for estimates (0.6 and 1.7 times).

| | Formula | Gives | Stored, USD of 1989 |
|---|---|---|---|
| low | `(sales_1988 * us_share * margin_manufacturing) * range_estimate_low` | 414,000 | 414,000 |
| central | `sales_1988 * us_share * margin_manufacturing` | 690,000 | 690,000 |
| high | `(sales_1988 * us_share * margin_manufacturing) * range_estimate_high` | 1,173,000 | 1,170,000 |

To 2025 US dollars: multiply by 2.5970 (US consumer prices).

### 3. Lost revenue of apple growers

Apple growers' lost revenue in Washington State, 1988-89 season (O'Rourke's price model). Nearly all apples were safe, so this is a reaction to the warning. Low is the standard range for estimates (0.6 times); a record crop would have cut prices anyway. High is the industry's national claim.

| | Formula | Gives | Stored, USD of 1989 |
|---|---|---|---|
| low | `growers * range_estimate_low` | 78,000,000 | 78,000,000 |
| central | `growers` | 130,000,000 | 130,000,000 |
| high | `growers_high` | 250,000,000 | 250,000,000 |

To 2025 US dollars: multiply by 2.5970 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `sales_1988` | 4,600,000 | USD | [Chemical and Engineering News, June 1989](https://pubs.acs.org/cenear/article/67/24/6/1201699/Alar-sales-in-U-S-for-food-use-halted) “Alar sales were about $4.6 million in 1988” |
| `us_share` | 0.5 | share of sales | [Chemical and Engineering News, June 1989](https://pubs.acs.org/cenear/article/67/24/6/1201699/Alar-sales-in-U-S-for-food-use-halted) “A bit more than half is now sold abroad” Rounded to half. |
| `growers` | 130,000,000 | USD of 1989 | [O'Rourke, Agribusiness 1990](https://onlinelibrary.wiley.com/doi/10.1002/1520-6297(199009)6:5%3C417::AID-AGR2720060502%3E3.0.CO;2-U) “about $130 million higher in the 1988–1989 season if the Alar scare had not occurred” Washington State only. |
| `growers_high` | 250,000,000 | USD of 1989 | [Jones, Brooklyn Law Review](https://brooklynworks.brooklaw.edu/blr/vol66/iss3/4) Claim of the industry for the whole country. Published claims run from $100M to more than $500M. |
| `stock_share` | 0.25 | share of a year of US sales | **Our judgement.** Allowance. Stock at dealers and growers in June 1989, taken as three months of sales. |

Standard values from `data/cost_model.toml`: `margin_manufacturing` = 0.3, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost revenue of apple growers | The growers' loss is a reaction to the warning and is not in the total. | Nearly all apples were safe. | Count it as loss. It would then be almost all of the total. | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). None attributed

Serious injuries: 0 / 0 / 0 (low / central / high). None attributed

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

EVIDENCE ON WHY: overestimation. The risk to children was put at 9 in a million by the regulator, 25 times below the campaign group's figure. Withdrawal of the chemical did remove a small risk, so some benefit exists. Predicted harm was 4,700 to 6,000 cancers per 22 million children (Brooklyn Law Review). Under the rules the growers' lost revenue is a reaction to the warning and is shown beside the loss. The loss itself is only the withdrawn chemical.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [O'Rourke, Agribusiness](https://onlinelibrary.wiley.com/doi/10.1002/1520-6297(199009)6:5%3C417::AID-AGR2720060502%3E3.0.CO;2-U) | business_interruption | USD 130,000,000 (1989) | Washington State growers, 1988-89 season, from a price model. Largely a transfer to buyers of cheaper apples and to other fruit growers. |
| [Jones, Brooklyn Law Review](https://brooklynworks.brooklaw.edu/blr/vol66/iss3/4) | business_interruption | USD 250,000,000 (1989) | Range of published US claims, from $100M to over $500M, plus critics who say losses were minimal because a record crop was already pushing prices down. |
| [Chemical and Engineering News](https://pubs.acs.org/cenear/article/67/24/6/1201699/Alar-sales-in-U-S-for-food-use-halted) | other | USD 4,600,000 (1988) | Yearly sales of Alar. |
