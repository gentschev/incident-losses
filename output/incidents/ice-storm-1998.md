# January 1998 ice storm

`ice-storm-1998` · power_infrastructure · started 1998-01-04 · confidence medium

Freezing rain brought down transmission; millions without power for weeks.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.99B | $5.19B | $10.4B |
| Loss to society | $1.99B | $5.19B | $10.4B |
| Loss to those harmed, lives and injuries priced | $2.08B | $5.39B | $12.5B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Canadian damage and payments: property_damage | 1,331.3 | 3,754.3 | 6,171.6 | 1 | adjusted |
| 2 | Lost output in Canada: output_loss | 243.6 | 406.1 | 2,130.1 | 1 | calculated |
| 3 | US damage in four states: property_damage | 410.8 | 1,029.0 | 2,058.0 | 1 | adjusted |

### 1. Canadian damage and payments

Canadian Disaster Database total for Canada: C$4.64 billion of public payments, insured losses and power companies' costs. About C$1.0 billion was repair of the grid (Institute for Catastrophic Loss Reduction, 1998) and counts in full. The rest includes what the ice did directly to homes, trees and farms, which would have happened with the power on. No source separates it; central takes half, low nothing, high all.

| | Formula | Gives | Stored, CAD of 1998 |
|---|---|---|---|
| low | `grid_repair` | 1,000,000,000 | 1,000,000,000 |
| central | `grid_repair + (canada_total - grid_repair) * direct_share` | 2,817,860,216 | 2,820,000,000 |
| high | `canada_total` | 4,635,720,433 | 4,635,720,433 |

To 2025 US dollars: divide by 1.484 CAD for a dollar, then multiply by 1.9750 (US consumer prices).

### 2. Lost output in Canada

Canada's output fell 0.4 percent in January 1998 by Statistics Canada's revised figures (The Daily, 31 March 2017) and was back at its old level in February. A month of output was C$76 billion, one twelfth of C$915 billion for the year. The first figure published for the fall was 0.7 percent. Low is the standard range for an estimate. High is the Conference Board's forecast of C$1.6 billion.

| | Formula | Gives | Stored, CAD of 1998 |
|---|---|---|---|
| low | `monthly_output * fall_revised * range_estimate_low` | 182,994,600 | 183,000,000 |
| central | `monthly_output * fall_revised` | 304,991,000 | 305,000,000 |
| high | `conference_board_forecast` | 1,600,000,000 | 1,600,000,000 |

To 2025 US dollars: divide by 1.484 CAD for a dollar, then multiply by 1.9750 (US consumer prices).

### 3. US damage in four states

US states: $1.04 billion (DeGaetano, 2000) for power companies, farms, forests and homes. No source separates what the ice did directly from what the lost power did. Central takes half, which is our assumption, so low is the standard range for an allowance. High takes all.

| | Formula | Gives | Stored, USD of 1998 |
|---|---|---|---|
| low | `us_total * direct_share * range_allowance_low` | 208,400,000 | 208,000,000 |
| central | `us_total * direct_share` | 521,000,000 | 521,000,000 |
| high | `us_total` | 1,042,000,000 | 1,042,000,000 |

To 2025 US dollars: multiply by 1.9750 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `canada_total` | 4,635,720,433 | CAD | [Canadian Disaster Database](https://cdd.publicsafety.gc.ca/dtpg-eng.aspx?cultureCode=en-Ca&dynamic=false&eventId=277&normalizedCostYear=1) “$4,635,720,433” |
| `grid_repair` | 1,000,000,000 | CAD | [Institute for Catastrophic Loss Reduction, Ice Storm 98](https://www.iclr.org/wp-content/uploads/2025/10/1998_ice_storm_english.pdf) “costs of repairing the Hydro-Quebec and Ontario Hydro electric towers and transmission lines, which are estimated to approximate $1 billion” |
| `direct_share` | 0.5 | share | **Our judgement.** No source separates direct ice damage, which would have happened with the power on, from the rest. |
| `fall_first` | 0.007 | share of monthly output | [Statistics Canada figure, quoted by the Institute for Catastrophic Loss Reduction, Ice Storm 98](https://www.iclr.org/wp-content/uploads/2025/10/1998_ice_storm_english.pdf) “Canada's economic output declined by a relatively modest 0.7 percent in January.” |
| `fall_revised` | 0.004 | share of monthly output | [Statistics Canada, The Daily, 31 March 2017](https://www150.statcan.gc.ca/n1/daily-quotidien/170331/dq170331a-eng.htm) “real GDP in January 1998, which fell 0.4% from December 1997” |
| `conference_board_forecast` | 1,600,000,000 | CAD | [Statistics Canada, study of the 1998 ice storm](https://www.linkedin.com/pulse/25-years-ago-st-lawrence-river-valley-1998-ice-storm-fran%C3%A7ois-soulard) “a short term loss of $1.6 billion for Canada’s economic output, of which $1.4 billion in Quebec and $200 million in Ontario” The quote is a Conference Board forecast, reached through a LinkedIn article. |
| `us_total` | 1,042,000,000 | USD | [DeGaetano, BAMS](https://doi.org/10.1175/1520-0477(2000)081) “a conservative estimate of losses across New York and New England amounts to slightly more than $1 billion” |
| `yearly_output` | 914,973,000,000 | CAD | [Statistics Canada, Canadian Economic Observer, historical supplement, table 1.1-2](https://www150.statcan.gc.ca/n1/pub/11-210-x/2009000/t002-eng.htm) “1998 \| 4,733 \| 5,409 \| -676 \| 379,203 \| 360,871 \| -387 \| 914,973” Gross domestic product at market prices, 1998. |
| `monthly_output` | 76,247,750,000 | CAD | `yearly_output / 12` One month of output in 1998. |

Standard values from `data/cost_model.toml`: `range_allowance_low` = 0.4, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Canadian damage and payments | Half of everything except grid repair is counted. | The ice itself damaged homes, trees and farms, and no source separates that from the effect of lost power. | Count it all, as in the high case. *Disputed:* A reviewer would remove the direct ice damage, as is done for the 2021 Texas blackout, or treat the whole record as a natural disaster. | +$2.42B |
| Lost output in Canada | The revised fall of 0.4 percent is central, not the first figure of 0.7 percent. | A later revision by the same agency replaces its first figure. | Use the first figure of 0.7 percent. | +$305M |
| Lost output in Canada | The measured fall is used, not the Conference Board forecast of C$1.6 billion. | The measured fall was smaller than the forecast. |  |  |
| US damage in four states | Half of the US figure is counted. | It includes direct ice damage to farms, forests and homes. | Count it all. | +$1.03B |

## Lives and injuries

Deaths: 39 / 39 / 52 (low / central / high). BAMS: 17 US, at least 22 Canada; Canadian database 35

Serious injuries: 50 / not known / 945 (low / central / high). Canada counted 945 injured, severity mixed (Canadian Disaster Database). At least 50 needed pressure-chamber treatment for carbon monoxide poisoning (Swedish KAMEDO report 74). The number in hospital is not known.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The storm was natural. Compared with the same weather and a grid that held, part of the damage to homes, trees and farms would still have happened. The sources do not separate it, so half of everything except grid repair is counted. The high case takes all of it.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Canadian Disaster Database](https://cdd.publicsafety.gc.ca/dtpg-eng.aspx?cultureCode=en-Ca&dynamic=false&eventId=277&normalizedCostYear=1) | other | CAD 4,635,720,433 (1998) | Canada, sum of payments and costs; price year of normalisation unclear. |
| [DeGaetano, BAMS](https://doi.org/10.1175/1520-0477(2000)081) | other | USD 1,042,000,000 (1998) | US states. |
| [Murphy](https://www.environmentandsociety.org/sites/default/files/key_docs/murphy-8-1.pdf) | other | CAD 4,000,000,000 (1998) | Insurers, Hydro-Quebec and governments. |
| [Statistics Canada, study of the 1998 ice storm](https://www.linkedin.com/pulse/25-years-ago-st-lawrence-river-valley-1998-ice-storm-fran%C3%A7ois-soulard) | gdp_output | CAD 1,600,000,000 (1998) | Conference Board forecast of short-term output loss, C$1.4 billion in Quebec and C$200 million in Ontario. The measured fall was smaller: 0.7 percent of one month. |
| [Institute for Catastrophic Loss Reduction, Ice Storm 98](https://www.iclr.org/wp-content/uploads/2025/10/1998_ice_storm_english.pdf) | response_cleanup | CAD 1,000,000,000 (1998) | Repair of the towers and lines of Hydro-Quebec and Ontario Hydro. |
| [Institute for Catastrophic Loss Reduction, Ice Storm 98 (insured)](https://www.iclr.org/wp-content/uploads/2025/10/1998_ice_storm_english.pdf) | insured | CAD 1,440,000,000 (1998) | Insured loss in Canada. |
