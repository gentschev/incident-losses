# Eaton fire

`eaton-fire-2025` · power_infrastructure · started 2025-01-07 · confidence medium

LA County found arcing on an out-of-service SCE tower caused the fire.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $9.19B | $13.9B | $24.4B |
| Loss to society | $9.19B | $13.9B | $24.4B |
| Loss to those harmed, lives and injuries priced | $9.23B | $14B | $24.7B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Property: property_damage | 8,450.0 | 12,900.0 | 23,100.0 | 1 | calculated |
| 2 | Debris removal: response_cleanup | 728.0 | 910.0 | 1,140.0 | 1 | calculated |
| 3 | Lawyers: legal_admin | 15.5 | 46.4 | 154.7 | 1 | calculated |

### 1. Property

Insurers had paid $8.45B by July 2026 (California Department of Insurance). On Maui 88 percent of the loss of homes and 65 percent of the loss of commercial property was paid at about the same age, which points to a reported insured loss of $9.8B here. This is raised by 1.32, the ratio of overall to insured loss that Munich Re reports for the Camp Fire (1.30 for Woolsey, 1.33 for Los Angeles). It covers buildings, contents, vehicles, living costs and insured business loss. Nothing is taken off for age: insurance payments are capped by the policy and no source gives the age of the houses. Lost trade of all firms in the area, about $0.5B of margin over five years on the figures of the Los Angeles County Economic Development Corporation (LAEDC), is therefore not added. Low is what was paid. High starts from Aon's estimate of insured loss, $17.5B, which the payments so far make unlikely. LAEDC puts the property lost at $5.7B to $13.1B.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `claims_paid` | 8,448,329,289 | 8,450,000,000 |
| central | `claims * overall_per_insured` | 12,881,236,985 | 12,900,000,000 |
| high | `insured_aon * overall_per_insured` | 23,100,000,000 | 23,100,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 2. Debris removal

Debris contract of $1.5B for the Eaton and Palisades fires (Engineering News-Record 2026). This fire had 5,468 of 9,012 cleared properties, 61 percent. Low and high are the standard range for costs that were booked, for unused contract money and for work outside the contract. The cost of fighting the fire was not found.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `debris_contract * cleared_eaton / (cleared_eaton + cleared_palisades) * range_reported_low` | 728,095,872 | 728,000,000 |
| central | `debris_contract * cleared_eaton / (cleared_eaton + cleared_palisades)` | 910,119,840 | 910,000,000 |
| high | `debris_contract * cleared_eaton / (cleared_eaton + cleared_palisades) * range_reported_high` | 1,137,649,800 | 1,140,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 3. Lawyers

3 percent (1 to 10) of the $1.6B of settlements that Southern California Edison had recorded by June 2026.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `legal_other_low * settlements` | 16,000,000 | 16,000,000 |
| central | `legal_other_central * settlements` | 48,000,000 | 48,000,000 |
| high | `legal_other_high * settlements` | 160,000,000 | 160,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `insured_low` | 8,000,000,000 | USD | [Verisk, via LegalClarity](https://legalclarity.org/eaton-fire-lawsuit-claims-against-edison-explained/) “$8 billion to $10 billion” |
| `insured_high` | 10,000,000,000 | USD | [Verisk, via LegalClarity](https://legalclarity.org/eaton-fire-lawsuit-claims-against-edison-explained/) “$8 billion to $10 billion” |
| `camp_overall` | 16,500,000,000 | USD | [Munich Re, January 2019](https://munichre.com/en/company/media-relations/media-information-and-corporate-news/media-information/2019/2019-01-08-media-information.html) “caused overall losses of US$ 16.5bn, with US$ 12.5bn in insured losses” Camp Fire. |
| `camp_insured` | 12,500,000,000 | USD | [Munich Re, January 2019](https://munichre.com/en/company/media-relations/media-information-and-corporate-news/media-information/2019/2019-01-08-media-information.html) “caused overall losses of US$ 16.5bn, with US$ 12.5bn in insured losses” Camp Fire. |
| `overall_per_insured` | 1.32 | ratio | `camp_overall / camp_insured` 1.32. The same source gives 1.30 for Woolsey and 1.33 for the Los Angeles fires of 2025. |
| `lost_value_low` | 5,700,000,000 | USD | [Los Angeles County Economic Development Corporation, via VX News](https://www.verdexchange.org/vxnews/laedcs-final-wildfire-report-the-pace-of-return-will-set-the-cost-of-the-2025-eaton-amp-palisades-fires) “these figures measure the value of the property that was lost” |
| `lost_value_high` | 13,100,000,000 | USD | [Los Angeles County Economic Development Corporation, via VX News](https://www.verdexchange.org/vxnews/laedcs-final-wildfire-report-the-pace-of-return-will-set-the-cost-of-the-2025-eaton-amp-palisades-fires) “these figures measure the value of the property that was lost” From assessor parcels and property prices. The page does not say whether land is left out. |
| `debris_contract` | 1,500,000,000 | USD | [Engineering News-Record 2026](https://www.enr.com/articles/64042-los-angeles-wildfire-cleanup-clears-path-to-rebuilding) “$1.5-billion emergency contract to remove debris” Eaton and Palisades fires together. |
| `cleared_eaton` | 5,468 | properties | [Engineering News-Record 2025](https://www.enr.com/articles/print/61020-from-ashes-to-action-la-fire-recovery-enters-new-phase) “5,468 properties from Eaton that opted in for Corps cleanup have been completed” |
| `cleared_palisades` | 3,544 | properties | [Engineering News-Record 2025](https://www.enr.com/articles/print/61020-from-ashes-to-action-la-fire-recovery-enters-new-phase) “cleared 3,544 properties that submitted right of entry for the Corps” Both fires together 9,012. The count was made shortly before the work ended. |
| `settlements` | 1,600,000,000 | USD | [Southern California Edison, quarterly report to June 2026](https://www.sec.gov/Archives/edgar/data/827052/000082705226000059/R25.htm) “SCE had recorded $1.6 billion in losses related to these settlements” |
| `paid_homes` | 7,849,375,501 | USD | [California Department of Insurance, claims paid by 6 July 2026](https://www.insurance.ca.gov/01-consumers/180-climate-change/upload/Auto-Residential-and-Commercial-Property-Claims-Information-as-of-July-06-Palisades-and-Eaton-Fires.pdf) “7,849,375,501 $” Paid, not yet the whole loss. |
| `paid_firms` | 535,377,840 | USD | [California Department of Insurance, claims paid by 6 July 2026](https://www.insurance.ca.gov/01-consumers/180-climate-change/upload/Auto-Residential-and-Commercial-Property-Claims-Information-as-of-July-06-Palisades-and-Eaton-Fires.pdf) “535,377,840 $” |
| `paid_vehicles` | 63,575,948 | USD | [California Department of Insurance, claims paid by 6 July 2026](https://www.insurance.ca.gov/01-consumers/180-climate-change/upload/Auto-Residential-and-Commercial-Property-Claims-Information-as-of-July-06-Palisades-and-Eaton-Fires.pdf) “63,575,948 $” |
| `maui_paid_homes` | 1,423,000,000 | USD | [Hawaii Department of Business, Economic Development and Tourism, August 2025](https://dbedt.hawaii.gov/economic/files/2025/08/Maui-Data-Update_2025-08-08.pdf) “$1,423” Maui fires, 17 months after the fire: paid for homes. |
| `maui_all_homes` | 1,608,000,000 | USD | [Hawaii Department of Business, Economic Development and Tourism, August 2025](https://dbedt.hawaii.gov/economic/files/2025/08/Maui-Data-Update_2025-08-08.pdf) “$1,608” The same, paid and still to be paid. |
| `maui_paid_firms` | 778,000,000 | USD | [Hawaii Department of Business, Economic Development and Tourism, August 2025](https://dbedt.hawaii.gov/economic/files/2025/08/Maui-Data-Update_2025-08-08.pdf) “$778” Commercial property. |
| `maui_all_firms` | 1,199,000,000 | USD | [Hawaii Department of Business, Economic Development and Tourism, August 2025](https://dbedt.hawaii.gov/economic/files/2025/08/Maui-Data-Update_2025-08-08.pdf) “$1,199” |
| `insured_aon` | 17,500,000,000 | USD | [Aon, via the Insurance Information Institute, table of 2026](https://iii.org/table-archive/21424) “Eaton Fire \| $17,500” |
| `claims_paid` | 8,448,329,289 | USD | `paid_homes + paid_firms + paid_vehicles` $8.45B, 18 months after the fire. |
| `claims` | 9,758,512,867 | USD | `paid_homes / (maui_paid_homes / maui_all_homes) + paid_firms / (maui_paid_firms / maui_all_firms) + paid_vehicles` $9.76B. Reported losses are not published for this fire, only payments. They are raised by the part still unpaid on Maui at about the same age. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Property | Reported insured loss is raised by 1.32 to get the whole loss. | Munich Re reports about this ratio for three California fires. No better measure of uninsured loss was found. | Use the middle of the range for property lost. | −$3.5B |
| Property | Lost trade of firms in the area, about $0.5B, is not added. | Insured loss already includes insured loss of business. | Add it. *Disputed:* A reviewer would see an overlap if it were added. It was taken out for that reason. | +$481M |
| Property | Nothing is taken off for the age of the houses. | Insurance payments are capped by the policy, and no source gives the age of the houses. |  |  |
| the whole record | Totals of $24B to $45B in the press are not used. | They include wider effects. |  |  |
| Debris removal | The contract is divided by properties cleared. | No source gives the cost by fire. | Divide it equally. | −$160M |
| the whole record | The cost of fighting the fire is left out. | No figure was found. | *Disputed:* A reviewer would add a blank row for it. | not worked out |
| Property | Insured loss is what insurers reported on claims, not the estimate of Aon. | Claims reported by insurers exist for all six fires in this data set, so the fires are treated alike. The figures of Aon are early estimates and lie above the reports for each of the five fires in the United States. | Start from the figure of Aon. | +$10.2B |
| Property | The part of the loss not yet paid is taken from the fire on Maui. | The regulator publishes only payments for this fire. Maui is the one fire with both figures at about the same age. | Use the middle of the range of Verisk, $8B to $10B. | −$1.02B |

## Lives and injuries

Deaths: 19 / 19 / 19 (low / central / high). civilian deaths per LACoFD

Serious injuries: 9 / 9 / 9 (low / central / high). LACoFD fire injuries

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The same method is used for all California fires here. The cost of fighting the fire was not found. Totals of $24B to $45B in the press include wider effects and are not used.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Verisk (via law-firm article)](https://legalclarity.org/eaton-fire-lawsuit-claims-against-edison-explained/) | insured | USD 9,000,000,000 (2025) | Insured Eaton only. |
| [UCLA (same page)](https://legalclarity.org/eaton-fire-lawsuit-claims-against-edison-explained/) | total_economic | USD 34,500,000,000 (2025) | Total economic. |
| [CalMatters (California Department of Insurance)](https://calmatters.org/economy/2026/01/southern-california-edison-eaton-fire-compensation/) | insured | USD 7,600,000,000 (2025) | Paid as of Nov 2025. |
| [Edison 10-Q Q2 2026](https://www.sec.gov/Archives/edgar/data/827052/000082705226000059/R25.htm) | settlement_compensation | USD 1,600,000,000 (2026) | Losses recorded on settlements so far; total not estimable. |
| [Los Angeles County Economic Development Corporation, via VX News](https://www.verdexchange.org/vxnews/laedcs-final-wildfire-report-the-pace-of-return-will-set-the-cost-of-the-2025-eaton-amp-palisades-fires) | direct_damage | USD 5,700,000,000 to 13,100,000,000 (2025) | Value of property lost in this fire, from assessor parcels and property price data. Not rebuilding cost. The page does not say whether land is left out. Rebuilding both fire areas is given as $23.6B to $34.9B. |
| [Engineering News-Record, debris contract](https://www.enr.com/articles/64042-los-angeles-wildfire-cleanup-clears-path-to-rebuilding) | response_cleanup | USD 1,500,000,000 (2025) | Eaton and Palisades fires together. |
