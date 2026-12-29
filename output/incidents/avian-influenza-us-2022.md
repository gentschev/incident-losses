# Avian influenza H5N1, United States

`avian-influenza-us-2022` · biological · started 2022-02 · confidence low

The longest US bird flu outbreak: 214 million birds affected by 10 December 2026, spread to dairy herds in 2024, and record egg prices in early 2025.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $3.86B | $8.32B | $20.7B |
| Loss to society | $2.29B | $3.56B | $5.51B |
| Loss to those harmed, lives and injuries priced | $3.87B | $8.33B | $20.8B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Birds that died or were culled: property_damage | 1,520.0 | 2,310.0 | 3,110.0 | 1 | calculated |
| 2 | Culling, disposal and field costs: response_cleanup | 616.0 | 983.0 | 1,670.0 | 1 | calculated |
| 3 | Milk not sold and barns left empty: business_interruption | 316.0 | 526.0 | 1,460.0 | 0.5 | calculated |
| 4 | Dearer eggs for shoppers: victim_financial_loss | 1,410.0 | 4,500.0 | 14,500.0 | 0 | calculated |
| 5 | Empty turkey barns and lost exports: business_interruption | not measured | not measured | not measured | 0.5 |  |

### 1. Birds that died or were culled

Birds lost to 10 December 2026 (214.4 million) times what the state pays for a bird. That rate is meant to be the market value, and for a laying hen it includes the eggs that she would still have laid (US Department of Agriculture). Three quarters of the birds were laying hens. The rate for a hen was about $7 until February 2025 and nearly $17 after that; central takes the middle. Other birds are priced at the average indemnity to February 2025: $1.195B for 168.6 million birds, which is $7. Low uses that average for every bird. High uses $17 for every hen. Sources for the numbers: Congressional Research Service.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `birds * indemnity_per_bird` | 1,519,440,161 | 1,520,000,000 |
| central | `birds * (hens_share * mean(hen_rate_old, hen_rate_new) + (1 - hens_share) * indemnity_per_bird)` | 2,309,460,040 | 2,310,000,000 |
| high | `birds * (hens_share * hen_rate_new + (1 - hens_share) * indemnity_per_bird)` | 3,113,460,040 | 3,110,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 2. Culling, disposal and field costs

Killing and disposal of flocks ($353M) and field work ($263M) to February 2025 (Congressional Research Service). That is $3.65 for each bird lost by then, and it is carried forward to the 214.4 million birds lost by December 2026. The $200M that the state set aside for the outbreak in dairy herds is added (Innovate Animal Ag). Low is the two published items alone. High is the standard range for a calculation from sourced numbers. Indemnity is not in this row.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `culling_disposal + field_costs` | 616,000,000 | 616,000,000 |
| central | `(culling_disposal + field_costs) / birds_to_spring_2025 * birds + dairy_response` | 983,242,794 | 983,000,000 |
| high | `((culling_disposal + field_costs) / birds_to_spring_2025 * birds + dairy_response) * range_estimate_high` | 1,671,512,751 | 1,670,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 3. Milk not sold and barns left empty

Milk that was not sold: 1,239 infected dairy herds at $425,000 each. That is the average of what a federal programme paid for 931 herds, raised because it covers 90 percent of the value. Lost eggs are not added in central, because the first row already contains the eggs that the lost hens would have laid. A hen lays until she is about 90 weeks old, so on average she had about eight months left, and the barns also stood empty for about eight months. High adds the margin on those months of eggs, $0.95B, as if the first row did not contain it. Low is the standard range. Turkey barns that stood empty and export bans are not included, because no figure was found. Share 0.5: farms without the disease made up part.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `milk_lost * range_estimate_low` | 315,672,180 | 316,000,000 |
| central | `milk_lost` | 526,120,301 | 526,000,000 |
| high | `milk_lost + empty_barns` | 1,461,646,009 | 1,460,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 4. Dearer eggs for shoppers

Shoppers' loss from dearer eggs. Low: $1.41B for 2024 alone, which isolates the disease as a 9 percent price rise (University of Arkansas). High: $14.5B of extra spending in May 2024 to April 2025 against earlier years, without removing other causes (Innovate Animal Ag). Central is the geometric mean, close to the Arkansas rate applied to three years. Farms with healthy hens gained it, so it is a transfer.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `egg_loss_2024` | 1,410,000,000 | 1,410,000,000 |
| central | `geomean(egg_loss_2024, egg_spending)` | 4,521,614,756 | 4,500,000,000 |
| high | `egg_spending` | 14,500,000,000 | 14,500,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 5. Empty turkey barns and lost exports

No figure was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `birds` | 214,400,000 | birds | [Innovate Animal Ag, dashboard of US Department of Agriculture data, December 2026](https://innovateanimalag.org/hpai-dashboard) “affecting 214.4 million birds” February 2022 to 10 December 2026. Includes broilers and pullets. |
| `birds_to_spring_2025` | 168,620,000 | birds | [Congressional Research Service, R48518, 2025](https://www.congress.gov/crs-product/R48518) Birds lost from February 2022 to 23 April 2025. The payments stop two months earlier. |
| `indemnity` | 1,195,000,000 | USD | [Congressional Research Service, R48518, 2025](https://www.congress.gov/crs-product/R48518) February 2022 to February 2025. |
| `culling_disposal` | 353,000,000 | USD | [Congressional Research Service, R48518, 2025](https://www.congress.gov/crs-product/R48518) Killing and disposal of flocks, to February 2025. |
| `field_costs` | 263,000,000 | USD | [Congressional Research Service, R48518, 2025](https://www.congress.gov/crs-product/R48518) Field work, to February 2025. |
| `egg_loss_2024` | 1,410,000,000 | USD | [Mitchell, Thompson and Malone, University of Arkansas, 2025](https://bpb-us-e1.wpmucdn.com/wordpressua.uark.edu/dist/6/907/files/2025/02/2024-HPAI-Impacts-Egg-Prices.pdf) “led to an estimated consumer surplus loss of $1.41 billion” The year 2024 only. Isolates the disease as a price rise of 9 percent. Dollars of 2024, taken as 2025. |
| `egg_spending` | 14,500,000,000 | USD | [Innovate Animal Ag, 2025](https://innovateanimalag.org/hpai-costs-2025) “American consumers spent approximately $14.5 billion more on eggs than in previous years” May 2024 to April 2025. Counts all of the price rise, whatever its cause. |
| `hens_share` | 0.75 | share | [Congressional Research Service, R48518, 2025](https://www.congress.gov/crs-product/R48518) Laying hens were about three quarters of the birds lost, turkeys about 11 percent. |
| `hen_rate_old` | 7 | USD a hen | [Congressional Research Service, IF12949, 2025](https://www.congress.gov/crs_external_products/IF/HTML/IF12949.html) “In March 2025, USDA increased the indemnity rate for layer hens from about $7 to nearly $17 per lost bird” To February 2025. The valuation guide of the US Department of Agriculture says that the value of a laying hen should include her projected future eggs (https://www.aphis.usda.gov/sites/default/files/hpai-poultry-indemnity-valu.pdf). |
| `hen_rate_new` | 17 | USD a hen | [Congressional Research Service, IF12949, 2025](https://www.congress.gov/crs_external_products/IF/HTML/IF12949.html) “In March 2025, USDA increased the indemnity rate for layer hens from about $7 to nearly $17 per lost bird” From March 2025. |
| `indemnity_per_bird` | 7.08694 | USD a bird | `indemnity / birds_to_spring_2025` About $7. |
| `dairy_response` | 200,000,000 | USD | [Innovate Animal Ag, cost of bird flu, 2025](https://innovateanimalag.org/hpai-costs-2025) “recently dedicated $200 million to stop the spread of H5N1 among dairy cows” Money set aside. What was spent was not found. |
| `months_empty_low` | 5 | months | [Innovate Animal Ag, cost of bird flu, 2025](https://innovateanimalag.org/hpai-costs-2025) From the loss of a flock to the next eggs. |
| `months_empty_high` | 10.5 | months | [American Egg Board, questions and answers on bird flu, January 2025](https://www.incredibleegg.org/wp-content/uploads/2025/01/AEB-HPAI-FAQs.pdf) Six months to clean and restart a farm, then 18 to 20 weeks until young hens lay. |
| `eggs_value_2021` | 8,680,000,000 | USD | [US Department of Agriculture, Poultry Production and Value, April 2022](https://esmis.nal.usda.gov/sites/default/release-files/m039k491c/dr2703010/v405tf48t/plva0422.pdf) All US eggs of 2021, the last year before the outbreak. |
| `eggs_2021` | 111,000,000,000 | eggs | [US Department of Agriculture, Poultry Production and Value, April 2022](https://esmis.nal.usda.gov/sites/default/release-files/m039k491c/dr2703010/v405tf48t/plva0422.pdf) |
| `eggs_per_hen` | 288 | eggs a year | **Our judgement.** About 24 dozen a year, the usual output of a US hen in lay. |
| `herds` | 1,239 | herds | [American Veterinary Medical Association, December 2026](https://www.avma.org/news/renewed-surge-h5n1-spreads-among-cattle-more-states) Dairy herds with the virus to 7 December 2026. |
| `milk_payments` | 355,800,000 | USD | [US Department of Agriculture, emergency programme for livestock (ELAP), via Innovate Animal Ag, cost of bird flu, 2025](https://innovateanimalag.org/hpai-costs-2025) Paid for milk lost in infected herds. |
| `milk_applications` | 931 | herds | [US Department of Agriculture, emergency programme for livestock (ELAP), via Innovate Animal Ag, cost of bird flu, 2025](https://innovateanimalag.org/hpai-costs-2025) “931 producer applications have been processed” Applications behind that sum. |
| `milk_cover` | 0.9 | share | [US Department of Agriculture, press release of 27 June 2024](https://www.usda.gov/about-usda/news/press-releases/2024/06/27/usda-begin-accepting-applications-expanded-emergency-livestock-assistance-program-help-dairy) “(per head payment rate x number of eligible adult dairy cows x producer’s share in milk production x 90%)” The programme pays 90 percent of the value of milk lost in 28 days. A herd can lose milk for longer. |
| `empty_barns` | 935,525,708 | USD | `birds * hens_share * mean(months_empty_low, months_empty_high) / 12 * eggs_per_hen * eggs_value_2021 / eggs_2021 * margin_other` 161 million hens, about 7.8 months without eggs, $22 of eggs per hen and year, 40 percent margin: $0.95B. Used for the high value only. |
| `milk_lost` | 526,120,301 | USD | `herds * milk_payments / milk_applications / milk_cover` About $425,000 a herd. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Birds that died or were culled | The state rate per bird is applied to every bird lost, also to those that were not paid for. | The rate follows market value. Counting only what was paid would leave out flocks that died before inspection and losses after February 2025. | Count only what was paid to February 2025. | −$1.11B |
| Culling, disposal and field costs | Spending per bird to February 2025 is carried forward to December 2026. | No later total was found. | Count only the published items. | −$367M |
| Milk not sold and barns left empty | Lost eggs are not added to the value of the hens. | The state values a laying hen by the eggs still to come, and the barns stood empty for about as long as the hens would have laid. | Add the margin on eggs for the months in which barns stood empty. It would count most of these eggs twice. *Disputed:* A reviewer would add the fixed costs of empty barns, which the value of a hen does not cover. | +$936M |
| Dearer eggs for shoppers | The geometric mean of two figures that differ by ten times. | One isolates the disease but covers one year. The other covers all causes. The result is close to the first figure applied to three years. | Three years at the rate of 2024. | −$270M |
| Milk not sold and barns left empty | Half is a loss to society. | Farms without the disease made up part. |  |  |
| the whole record | The $1B programme of February 2025 is left out. | It is partly prevention and not response. |  |  |

## Lives and injuries

Deaths: 3 / 3 / 3 (low / central / high). Three US deaths by 23 November 2026 (CDC).

Serious injuries: not known (low / central / high). 76 human cases since 2024, mostly mild (CDC, December 2026).

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The outbreak continues. Higher egg prices moved money from shoppers to farms with healthy hens; the size of that part is uncertain by a factor of ten. The $1B announced by the US Department of Agriculture in February 2025 for farm hygiene and vaccines is partly prevention and excluded.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Innovate Animal Ag](https://innovateanimalag.org/hpai-costs-2025) | victim_financial_loss | USD 14,500,000,000 (2025) | Extra consumer spending on eggs, May 2024 to April 2025, against years without outbreaks. Not a loss to society: most of it went to egg producers whose flocks survived. It also assigns all price growth to bird flu. |
| [Mitchell, Thompson and Malone, University of Arkansas](https://bpb-us-e1.wpmucdn.com/wordpressua.uark.edu/dist/6/907/files/2025/02/2024-HPAI-Impacts-Egg-Prices.pdf) | victim_financial_loss | USD 1,410,000,000 (2024) | Consumer surplus lost in 2024 only, isolating the bird flu effect as a 9% price rise. Still mostly a transfer. Ten times lower than the figure above for an overlapping year. |
| [Congressional Research Service R48518](https://www.congress.gov/crs-product/R48518) | response_cleanup | USD 1,811,000,000 (2025) | USDA commitments February 2022 to February 2025: $1.195B indemnity (value of birds), $353M depopulation and disposal, $263M field costs. |
