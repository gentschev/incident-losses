# Zillow Offers pricing model losses

`zillow-offers-2021` · ai_automation · started 2021-07 · confidence medium

Zillow bought homes at prices above what it could sell them for and shut the business.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $442M | $674M | $1.07B |
| Loss to society | at least $19M | at least $41.6M | at least $50.5M |
| Loss to those harmed, lives and injuries priced | $442M | $674M | $1.07B |

The loss to society is a minimum. For a part of the loss nobody knows how much of it others gained, and that part is left out of it.

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Loss on homes and loans: other_loss | 361.2 | 546.5 | 914.8 | not known | calculated |
| 2 | Closing the business: response_cleanup | 19.0 | 41.6 | 50.5 | 1 | calculated |
| 3 | Severance: victim_financial_loss | 61.8 | 85.5 | 104.0 | 0 | calculated |

### 1. Loss on homes and loans

Write-downs on homes of $408 million in 2021 and $9 million in 2022, and $43 million for ending the loans. The write-down is the gap between what Zillow had paid and what it expected to get after selling costs. Part went to home sellers as too high a price and part was renovation and selling cost. The filing does not split them, so the share for society is blank. Low is the write-down of the third quarter alone. High is the $881 million loss of the homes segment less the closing costs below.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `writedown_q3` | 304,000,000 | 304,000,000 |
| central | `writedown_2021 + writedown_2022 + ending_loans` | 460,000,000 | 460,000,000 |
| high | `homes_segment_loss - (ended_contracts + software_written_off + other_closing) - severance` | 774,464,000 | 770,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 2. Closing the business

Closing the business: ended contracts $14 million, software written off faster $19 million and other $2 million (Zillow annual report for 2022). Low is the part booked in 2021, $16 million. High adds $23 million booked in the business that continued, divided in the same proportion as the closing costs and the severance below.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `closing_2021` | 16,000,000 | 16,000,000 |
| central | `(ended_contracts + software_written_off + other_closing)` | 35,000,000 | 35,000,000 |
| high | `((ended_contracts + software_written_off + other_closing) + severance + continued_business) * (ended_contracts + software_written_off + other_closing) / ((ended_contracts + software_written_off + other_closing) + severance)` | 42,523,364 | 42,500,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 3. Severance

Severance of $72 million in the same charge. The company lost it and the employees received it. Low is the part booked in 2021. High adds a share of what was booked in the business that continued.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `severance_2021` | 52,000,000 | 52,000,000 |
| central | `severance` | 72,000,000 | 72,000,000 |
| high | `((ended_contracts + software_written_off + other_closing) + severance + continued_business) * severance / ((ended_contracts + software_written_off + other_closing) + severance)` | 87,476,636 | 87,500,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `writedown_2021` | 408,000,000 | USD | [Zillow annual report 2022, table of restructuring charges](https://www.sec.gov/Archives/edgar/data/1617640/000161764023000010/z-20221231.htm) “Inventory write-down \| Cost of revenue \| $9 \| $408” |
| `writedown_2022` | 9,000,000 | USD | [Zillow annual report 2022, table of restructuring charges](https://www.sec.gov/Archives/edgar/data/1617640/000161764023000010/z-20221231.htm) “Inventory write-down \| Cost of revenue \| $9 \| $408” |
| `ending_loans` | 43,000,000 | USD | [Zillow annual report 2022, table of restructuring charges](https://www.sec.gov/Archives/edgar/data/1617640/000161764023000010/z-20221231.htm) “Financing-related charges \| Interest expense and Loss on debt extinguishment \| 37 \| 6 \| 43” |
| `writedown_q3` | 304,000,000 | USD | [Zillow third quarter 2021 results, via press reports](https://www.latimes.com/business/story/2021-11-02/zillow-shuts-home-flipping-business-after-losses-ibuyers-home-sales) “an inventory write-down of about $304 million in the third quarter” The figure is in our notes from several reports. The exact sentence was not kept. |
| `homes_segment_loss` | 881,464,000 | USD | [Zillow annual report 2021](https://www.sec.gov/Archives/edgar/data/1617640/000161764022000013/z-20211231.htm) “Homes segment \| $(881,464)” Loss before tax for the year. |
| `ended_contracts` | 14,000,000 | USD | [Zillow annual report 2022, table of restructuring charges](https://www.sec.gov/Archives/edgar/data/1617640/000161764023000010/z-20221231.htm) “Contract termination costs \| Impairment and restructuring costs \| 4 \| 10 \| 14” |
| `software_written_off` | 19,000,000 | USD | [Zillow annual report 2022, table of restructuring charges](https://www.sec.gov/Archives/edgar/data/1617640/000161764023000010/z-20221231.htm) “Accelerated depreciation and amortization \| Cost of revenue \| 14 \| 5 \| 19” |
| `other_closing` | 2,000,000 | USD | [Zillow annual report 2022, table of restructuring charges](https://www.sec.gov/Archives/edgar/data/1617640/000161764023000010/z-20221231.htm) “Asset write-offs” 1 million of asset write-offs and 1 million of other charges. |
| `severance` | 72,000,000 | USD | [Zillow annual report 2022, table of restructuring charges](https://www.sec.gov/Archives/edgar/data/1617640/000161764023000010/z-20221231.htm) “Employee termination costs \| Impairment and restructuring costs \| $20 \| $52 \| $72” |
| `continued_business` | 23,000,000 | USD | [Zillow annual report 2022, table of restructuring charges](https://www.sec.gov/Archives/edgar/data/1617640/000161764023000010/z-20221231.htm) “Cumulative restructuring charges attributable to continued operations as of December 31, 2022 totaled $33 million, $10 million of which” 33 million less 10 million that had nothing to do with Zillow Offers. |
| `closing_2021` | 16,000,000 | USD | [Zillow Group, annual report 2022](https://www.sec.gov/Archives/edgar/data/1617640/000161764023000010/z-20221231.htm) “Contract termination costs \| Impairment and restructuring costs \| 4 \| 10 \| 14” Booked in 2021: ended contracts 10 million, software 5 million, other 1 million. |
| `severance_2021` | 52,000,000 | USD | [Zillow Group, annual report 2022](https://www.sec.gov/Archives/edgar/data/1617640/000161764023000010/z-20221231.htm) “Employee termination costs \| Impairment and restructuring costs \| $20 \| $52 \| $72” Second column, booked in 2021. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Loss on homes and loans | The share that is a loss to society is left blank. | The filing does not say how much went to home sellers as too high a price and how much was renovation and selling cost. |  |  |
| Loss on homes and loans | Only the write-downs and the cost of ending the loans count, not the whole loss of the segment. | No reason on record. | Use the loss of the homes segment for 2021 less the closing costs. | +$420M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The company's loss is well documented. How much was a transfer to home sellers and how much was wasted renovation, selling and holding cost is not split in the filings. Changes in house prices also played a part.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Zillow 10-K](https://www.sec.gov/Archives/edgar/data/1617640/000161764022000013/z-20211231.htm) | direct_damage | USD 407,900,000 (2021) | Inventory write-down |
| [Zillow annual report for 2022, all closing charges](https://www.sec.gov/Archives/edgar/data/1617640/000161764023000010/z-20221231.htm) | other | USD 567,000,000 (2021) | Write-downs $417 million and other charges $150 million, 2021 and 2022 |
