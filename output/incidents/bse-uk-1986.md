# BSE (mad cow disease), United Kingdom

`bse-uk-1986` · biological · started 1986 · confidence medium

Cattle feed made from animal remains spread a fatal brain disease through British herds; a human form was announced in March 1996 and beef exports were banned.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $11.5B | $17.6B | $23.8B |
| Loss to society | $10.2B | $15B | $19.9B |
| Loss to those harmed, lives and injuries priced | $11.8B | $18.5B | $26.3B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Cattle destroyed: property_damage | 3,903.6 | 5,996.9 | 7,496.1 | 1 | calculated |
| 2 | Slaughter, rendering, storage and testing: response_cleanup | 4,950.3 | 6,449.5 | 8,542.7 | 1 | calculated |
| 3 | Lost beef exports and trade margin: business_interruption | 2,608.1 | 5,176.6 | 7,750.7 | 0.5 | calculated |

### 1. Cattle destroyed

About 4.4 million cattle were destroyed (BBC). Each is priced at what the largest public scheme paid at the start: GBP 0.86 a kilogram for up to 560 kilograms, which is GBP 480. Low uses the later rate of GBP 0.56 for cull cows, after cuts and a stronger pound. High is the standard range for amounts that were paid.

| | Formula | Gives | Stored, GBP of 2000 |
|---|---|---|---|
| low | `cattle * kg_per_animal * rate_after_cuts` | 1,379,840,000 | 1,380,000,000 |
| central | `cattle * kg_per_animal * rate_first` | 2,119,040,000 | 2,120,000,000 |
| high | `cattle * kg_per_animal * rate_first * range_reported_high` | 2,648,800,000 | 2,650,000,000 |

To 2025 US dollars: divide by 0.6609 GBP for a dollar, then multiply by 1.8696 (US consumer prices).

### 2. Slaughter, rendering, storage and testing

What is left of the GBP 4.4bn of public spending (Ministry of Agriculture) after the value of the cattle: slaughter, rendering, storage, burning, testing, research and administration. Low and high go with the high and low value of the cattle, so the two rows always add up to about the same sum.

| | Formula | Gives | Stored, GBP of 2000 |
|---|---|---|---|
| low | `state_total - cattle * kg_per_animal * rate_first * range_reported_high` | 1,751,200,000 | 1,750,000,000 |
| central | `state_total - cattle * kg_per_animal * rate_first` | 2,280,960,000 | 2,280,000,000 |
| high | `state_total - cattle * kg_per_animal * rate_after_cuts` | 3,020,160,000 | 3,020,000,000 |

To 2025 US dollars: divide by 0.6609 GBP for a dollar, then multiply by 1.8696 (US consumer prices).

### 3. Lost beef exports and trade margin

Margin on exports of beef and live cattle that were banned from March 1996. In 1995 they were worth GBP 678M (House of Lords). At 40 percent margin that is GBP 271M a year. Low counts the 3.4 years of the full ban, high the 10.1 years until the last limits ended, and central the middle. Part of the exported beef may have come from older cattle of the kind that was destroyed and is counted in the first row. That overlap was not sized, so central may be too high. A study for the government (DTZ Pieda) put the national loss of the first year at GBP 740M to 980M, much of it work lost in slaughterhouses and meat plants. That part is left out, because sales at home recovered. Share 0.5: other countries supplied the beef and British farmers sold more at home.

| | Formula | Gives | Stored, GBP of 2000 |
|---|---|---|---|
| low | `(beef_exports_1995 + cattle_exports_1995) * margin_other * years_full_ban` | 922,080,000 | 922,000,000 |
| central | `(beef_exports_1995 + cattle_exports_1995) * margin_other * mean(years_full_ban, years_any_ban)` | 1,830,600,000 | 1,830,000,000 |
| high | `(beef_exports_1995 + cattle_exports_1995) * margin_other * years_any_ban` | 2,739,120,000 | 2,740,000,000 |

To 2025 US dollars: divide by 0.6609 GBP for a dollar, then multiply by 1.8696 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `cattle` | 4,400,000 | cattle | [BBC News, October 2018](https://www.bbc.co.uk/news/uk-45906585) “4.4 million cattle were slaughtered” |
| `state_total` | 4,400,000,000 | GBP | [UK Ministry of Agriculture, reply to Parliament, 28 March 2001](https://api.parliament.uk/historic-hansard/written-answers/2001/mar/28/bse-cost) “Total expenditure on the BSE crisis is estimated to be £4.4 billion to the end of the financial year 2001–02.” Slaughter and disposal schemes, compensation, research. |
| `exchequer_net` | 3,700,000,000 | GBP | [BSE Inquiry report, volume 10, via Cummings 2010](https://pmc.ncbi.nlm.nih.gov/articles/PMC7120640/) “the total net cost of the BSE crisis to the Exchequer would be £3.7 billion” Net of about £500M or more from the European Union. |
| `kg_per_animal` | 560 | kg | [Wikipedia, Over Thirty Months Scheme](https://en.wikipedia.org/wiki/Over_Thirty_Months_Scheme) Most that the scheme paid for, live weight. |
| `rate_first` | 0.86 | GBP a kg | [House of Commons Agriculture Committee, third report, 1998](https://publications.parliament.uk/pa/cm199798/cmselect/cmagric/474iii/ag0305.htm) “to 56p/kg for cull cows and 63p/kg for steers, heifers and bulls” About 86 pence at the start of the scheme in 1996. |
| `rate_after_cuts` | 0.56 | GBP a kg | [House of Commons Agriculture Committee, third report, 1998](https://publications.parliament.uk/pa/cm199798/cmselect/cmagric/474iii/ag0305.htm) For cull cows, after cuts in the rates and a stronger pound. |
| `beef_exports_1995` | 600,000,000 | GBP a year | [House of Lords European Union Committee, 40th report, 2006](https://publications.parliament.uk/pa/ld200607/ldselect/ldeucom/187/187227.htm) Almost GBP 600M in the last year before the ban. |
| `cattle_exports_1995` | 78,000,000 | GBP a year | [House of Lords European Union Committee, 40th report, 2006](https://publications.parliament.uk/pa/ld200607/ldselect/ldeucom/187/187227.htm) Live cattle, almost GBP 78M. |
| `years_full_ban` | 3.4 | years | **Our judgement.** March 1996 to August 1999, when nothing could be exported. |
| `years_any_ban` | 10.1 | years | **Our judgement.** March 1996 to May 2006, when the last limits ended. Very little was exported between 1999 and 2006. |

Standard values from `data/cost_model.toml`: `margin_other` = 0.4, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Slaughter, rendering, storage and testing | Public spending of £4.4bn is split into the value of cattle and the cost of handling them. | Payments to farmers stand for cattle that were destroyed, so they are not only transfers. | Start from the net cost to the Exchequer. | −$1.98B |
| Slaughter, rendering, storage and testing | The gross £4.4bn is used and not the net £3.7bn. | Money from the European Union is also a cost. |  |  |
| Cattle destroyed | All cattle are priced at the rate of one scheme. | It took most of the animals. Calves were paid less and cattle of infected herds more. |  |  |
| Lost beef exports and trade margin | A margin is lost for as long as exports were banned. | Farmers could sell at home, but the lost trade did not come back before 2006. | Count only the full ban. | −$2.57B |
| Lost beef exports and trade margin | Half is a loss to society. | Other countries supplied the beef and British farmers sold more at home. |  |  |
| the whole record | Losses in other countries of the European Union, Canada and the United States are left out. | They were not compiled. They are listed as missing in the data set. |  |  |

## Lives and injuries

Deaths: 178 / 178 / 178 (low / central / high). UK deaths from variant Creutzfeldt-Jakob disease since 1995 (BBC, 2018).

Serious injuries: not known (low / central / high). The human disease is always fatal; no separate count.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

End date is the last recorded human death. Loss in other EU states, Canada and the US (2003 cases) is not included; see known_missing. Forecast at the time: After BSE was linked to a fatal human disease in 1996, models could not rule out 136,000 deaths. About 178 people died in the UK. The state spent £3.7 billion, mostly on culling and compensation.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [UK Ministry of Agriculture, reply to Parliament](https://api.parliament.uk/historic-hansard/written-answers/2001/mar/28/bse-cost) | response_cleanup | GBP 4,400,000,000 (2001) | Public spending to March 2002: slaughter and disposal schemes, compensation to farmers, research. About £500M net came from the EU. Farmers' payments are partly transfers that stand for destroyed cattle. |
| [DTZ Pieda, as cited in a Pan American Health Organization paper](https://www.panaftosa.org/rimsa16/dmdocuments/RIMSA%2016(2.1)%20ing.pdf) | other | GBP 860,000,000 (1996) | National loss in the first year only (March 1996 to March 1997), net of spending moved elsewhere. Midpoint of £740M and £980M. |
| [BSE Inquiry Report volume 10, via Cummings (2010)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7120640/) | mitigation_post | GBP 3,700,000,000 (2001) | Net cost to the UK Exchequer to end 2001-02. Mixes culling to protect the food supply (mitigation) with compensation and market support for farmers (transfers for a real loss). Excludes private losses. |
