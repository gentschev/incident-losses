# PFAS contamination, United States (components are annual)

`pfas-us-1950` · product_health · started 1950 · confidence low

Long-lasting fluorinated chemicals from firefighting foam, coatings and factories contaminated drinking water used by a large share of Americans.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.96B | $7.43B | $43.1B |
| Loss to society | $2.96B | $7.43B | $43.1B |
| Loss to those harmed, lives and injuries priced | $2.96B | $7.43B | $43.1B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Medical care: health_care | 451.3 | 3,846.3 | 23,847.0 | 1 | adjusted |
| 2 | Lower earnings after low birth weight: output_loss | 853.9 | 1,423.1 | 14,615.9 | 1 | adjusted |
| 3 | Water treatment and soil clean-up: environmental_damage | 1,650.1 | 2,156.2 | 4,631.3 | 1 | calculated |

### 1. Medical care

Medical care for the exposures of one year, 2018, in the main estimate of Obsekov 2023 (table 4): childhood obesity $2.65B, low birth weight $0.31B, thyroid disease, kidney and testicular cancer $0.05B. The study's $1.41B for lost quality of life is taken out. Low leaves out childhood obesity, the largest item, because the US EPA did not count it among the benefits of its rule. High takes the medical cost of all disease links in the study.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `birth_weight + thyroid + kidney + testicular` | 351,979,000 | 352,000,000 |
| central | `obesity_child + birth_weight + thyroid + kidney + testicular` | 3,001,979,000 | 3,000,000,000 |
| high | `all_links_care` | 18,614,800,000 | 18,600,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

### 2. Lower earnings after low birth weight

Lower lifetime earnings after low birth weight, exposures of 2018, in the main estimate of the same study. Low is the standard range for estimates (0.6 times). High takes the lost work of all disease links in the study.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `earnings_birth_weight * range_estimate_low` | 666,000,000 | 666,000,000 |
| central | `earnings_birth_weight` | 1,110,000,000 | 1,110,000,000 |
| high | `all_links_earnings` | 11,404,500,000 | 11,400,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

### 3. Water treatment and soil clean-up

One year of treating polluted drinking water, $1.55B (US EPA 2024), plus what the Department of Defense spent in fiscal 2022 on polluted bases, $352M for studies and $62M for clean-up. Treating polluted water is clean-up of this harm, so it is counted as loss. Low takes the lower end of the EPA range and only the clean-up of bases. High takes the figure of the water utilities, $3.8B a year. Clean-up at factories, landfills and civil airports is not in it.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `epa_treatment_low + defence_cleanup` | 1,502,300,000 | 1,500,000,000 |
| central | `epa_treatment + defence_studies + defence_cleanup` | 1,964,400,000 | 1,960,000,000 |
| high | `utilities_treatment + defence_studies + defence_cleanup` | 4,214,400,000 | 4,210,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `obesity_child` | 2,650,000,000 | USD of 2018 a year | [Obsekov, Kahn and Trasande 2023, table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10198842/) Childhood obesity, medical cost. |
| `birth_weight` | 305,000,000 | USD of 2018 a year | [Obsekov, Kahn and Trasande 2023, table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10198842/) Low birth weight, hospital cost. |
| `thyroid` | 42,100,000 | USD of 2018 a year | [Obsekov, Kahn and Trasande 2023, table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10198842/) Hypothyroidism. |
| `kidney` | 4,740,000 | USD of 2018 a year | [Obsekov, Kahn and Trasande 2023, table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10198842/) Kidney cancer. |
| `testicular` | 139,000 | USD of 2018 a year | [Obsekov, Kahn and Trasande 2023, table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10198842/) Testicular cancer. |
| `earnings_birth_weight` | 1,110,000,000 | USD of 2018 a year | [Obsekov, Kahn and Trasande 2023, table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10198842/) Lost productivity after low birth weight. |
| `all_links_care` | 18,614,800,000 | USD of 2018 a year | [Obsekov, Kahn and Trasande 2023, table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10198842/) Our sum of the medical items for all diseases at the upper values. |
| `all_links_earnings` | 11,404,500,000 | USD of 2018 a year | [Obsekov, Kahn and Trasande 2023, table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10198842/) Our sum of the lost productivity items at the upper values. |
| `epa_treatment` | 1,550,000,000 | USD of 2022 a year | [US EPA, economic analysis of the 2024 drinking water rule](https://www.epa.gov/system/files/documents/2024-04/pfas-npdwr_final-rule_ea.pdf) “Expected total annualized cost of the final rule is $1.55 billion” Treatment and monitoring by water systems. |
| `epa_treatment_low` | 1,440,000,000 | USD of 2022 a year | [US EPA, economic analysis of the 2024 drinking water rule](https://www.epa.gov/system/files/documents/2024-04/pfas-npdwr_final-rule_ea.pdf) “an uncertainty range of $1.44 billion to $1.67 billion” |
| `defence_studies` | 352,100,000 | USD of 2022 a year | [US Department of Defense, report to Congress, June 2023](https://www.acq.osd.mil/eie/eer/ecc/pfas/docs/reports/Report-on-Active-National-Guard-and-FUDS-PFAS-Cleanup-Costs-June-2023.pdf) “actual obligations were $352.1 million and $62.3 million” Investigation of polluted bases and former sites, fiscal year 2022. |
| `defence_cleanup` | 62,300,000 | USD of 2022 a year | [US Department of Defense, report to Congress, June 2023](https://www.acq.osd.mil/eie/eer/ecc/pfas/docs/reports/Report-on-Active-National-Guard-and-FUDS-PFAS-Cleanup-Costs-June-2023.pdf) “actual obligations were $352.1 million and $62.3 million” Clean-up, fiscal year 2022. From 2017 to 2023 the department spent about $2.6 billion in all (GAO-25-107401, https://files.gao.gov/reports/GAO-25-107401/index.html). |
| `utilities_treatment` | 3,800,000,000 | USD of 2022 a year | [Black and Veatch for the American Water Works Association](https://www.bv.com/perspectives/new-proposed-epa-regulations-on-pfas-what-water-utilities-need-to-know) “exceeds $3.8 billion annually” For the proposed rule of 2023. A later version gives $2.7 to $3.5 billion: https://www.thedriller.com/articles/93146-costs-of-complying-with-pfas-rules-estimated-to-be-double-epas-figures |

Standard values from `data/cost_model.toml`: `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Medical care | Only the five diseases of the main estimate count. | The study puts the others in its upper figure because the evidence is weaker. | All disease links in the study. | +$33.2B |
| Lower earnings after low birth weight | Only low birth weight counts. | It is the only item of lost work in the main estimate. | All disease links in the study. | +$33.2B |
| the whole record | The components are one year. | The study covers one year of exposure, 2018. | Add up all years. | not worked out |
| the whole record | Settlements are left out. | They pay for the clean-up that is counted here. |  |  |
| Water treatment and soil clean-up | The EPA figure is the central one for drinking water. | It was made for the final rule, after the utilities had sent in their own figures. | The middle of EPA and utilities. *Disputed:* A reviewer would treat this and the removal of asbestos from buildings by one rule. | +$1.24B |
| Medical care | Childhood obesity is in the central case and not in the low. | It is in the main estimate of the study. The US EPA did not count it among the benefits of its rule. | Leave it out. | −$3.4B |
| Water treatment and soil clean-up | Treating polluted water is clean-up of this harm, so it is loss. | It removes the harmful product itself; it does not prevent a new one. | Count it as a reaction. | not worked out |

## Lives and injuries

Deaths: not known (low / central / high). Not quantified.

Serious injuries: not known (low / central / high). No count compiled.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Annual figure. Settlements negotiated to 2024 are put at $17B by an insurance-technology firm (Carrier Management, July 2024). They are transfers that pay for the clean-up and must not be added.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Obsekov, Kahn and Trasande, Exposure and Health](https://pmc.ncbi.nlm.nih.gov/articles/PMC10198842/) | health | USD 5,520,000,000 (2018) | One year (2018), PFOA and PFOS only: medical cost and lost productivity for five diseases. The $62.6B upper figure adds diseases with weaker evidence; its largest item, adult obesity ($17.0B), is 81% quality-of-life pricing ($13.8B). |
| [US EPA, economic analysis of the 2024 drinking water rule](https://www.epa.gov/system/files/documents/2024-04/pfas-npdwr_final-rule_ea.pdf) | mitigation_post | USD 1,550,000,000 (2022) | Annualised cost of treatment and monitoring for water systems. Industry estimates are two to three times higher. |
