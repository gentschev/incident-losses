# Texas winter storm Uri blackout

`texas-blackout-2021` · power_infrastructure · started 2021-02-13 · confidence medium

Generators froze; about 4.5 million homes and businesses lost power for days.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $7.3B | $26.7B | $46.4B |
| Loss to society | $3.85B | $18.7B | $34.4B |
| Loss to those harmed, lives and injuries priced | $7.53B | $27.7B | $49.4B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Freeze damage: property_damage | 0.0 | 13,663.3 | 22,693.0 | 1 | calculated |
| 2 | Lost output of firms: output_loss | 3,849.5 | 5,061.4 | 11,726.7 | 1 | adopted |
| 3 | Inconvenience of households: time_loss (beside the loss, not added) | 49.9 | 49.9 | 49.9 | 1 | adopted |
| 4 | Energy price rises: victim_financial_loss | 3,445.5 | 7,960.4 | 11,999.9 | 0 | calculated |

### 1. Freeze damage

All freeze damage in Texas is about $19.1B. The storm cost the whole country $27.2B in 2024 prices, or $23.5B in 2021 prices (National Oceanic and Atmospheric Administration), of which $15B was insured (Swiss Re). Texas had 81 percent of the insured part: $11.5B from insurers with about 94 percent of its property market (Texas Department of Insurance, June 2022). Only damage from lost power belongs here. No study separates it, so low is 0 and high is all of it. Central is 60 percent, our assumption: State Farm paid $28.90 per housing unit for frozen pipes in Texas and $11.90 in Oklahoma, which was colder and mostly kept its power, so about 59 percent of the Texas rate is above the Oklahoma rate.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `0` | 0 | 0 |
| central | `damage_texas * share_power` | 11,497,960,271 | 11,500,000,000 |
| high | `damage_texas` | 19,163,267,119 | 19,100,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 2. Lost output of firms

Value of the electricity not delivered: 70.5 hours at about 14,000 MW, at $6,733 per MWh for firms and $117.60 for households = $4.3B (Dallas Fed 2021), less about $0.04B for households. Low is the $3.24B input-output estimate of Sprintson and Oughton (2026). High uses about $10,000 per MWh for all of it.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `sprintson` | 3,240,000,000 | 3,240,000,000 |
| central | `cost_fed - household_part` | 4,258,214,368 | 4,260,000,000 |
| high | `hours * megawatts * value_high` | 9,870,000,000 | 9,870,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 3. Inconvenience of households

Household part of the same estimate: about 36 percent of the power at $117.60 per MWh. Shown beside the loss.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `household_part` | 41,785,632 | 42,000,000 |
| central | `household_part` | 41,785,632 | 42,000,000 |
| high | `household_part` | 41,785,632 | 42,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 4. Energy price rises

Price rises that Texas customers must repay: at least $10.1B of storm debt (Forbes 2022). Central takes off $3.4B of extra gas cost, which the cold alone would partly have caused. Low is the two amounts the grid operator financed, $2.1B and $0.8B. Sellers received the money.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `uplift + defaults` | 2,900,000,000 | 2,900,000,000 |
| central | `storm_debt - extra_gas` | 6,700,000,000 | 6,700,000,000 |
| high | `storm_debt` | 10,100,000,000 | 10,100,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `damage_us` | 27,200,000,000 | USD | [US National Oceanic and Atmospheric Administration, billion-dollar disasters](https://www.ncei.noaa.gov/access/billions/state-summary/TX) $27.2B in 2024 prices. The storm in all states. |
| `insured_us` | 15,000,000,000 | USD | [Swiss Re, December 2021](https://www.swissre.com/media/press-release/nr-20211214-sigma-full-year-2021-preliminary-natcat-loss-estimates.html) “winter storm Uri caused USD 15 billion in insured losses” All states. Preliminary. |
| `insured_texas` | 11,500,000,000 | USD | [Texas Department of Insurance, June 2022](https://www.tdi.texas.gov/reports/documents/feb2021-tx-winter-weather-summary-jun2022.pdf) “expected to ultimately pay about $11.5 billion in insured Texas losses from this event” |
| `market_share` | 0.94 | share | [Texas Department of Insurance, June 2022](https://www.tdi.texas.gov/reports/documents/feb2021-tx-winter-weather-summary-jun2022.pdf) “Insurers reporting data account for approximately 94% of the Texas property insurance market” |
| `damage_texas` | 19,163,267,119 | USD | `damage_us * cpi(2024, 2021) * insured_texas / market_share / insured_us` The share of Texas in insured loss, about 81 percent, is applied to the whole loss. |
| `share_power` | 0.6 | share of freeze damage due to lost power | **Our judgement.** No study separates it. State Farm paid $28.90 per housing unit for frozen pipes in Texas ($343M) and $11.90 in Oklahoma ($21M), which was colder and mostly kept its power. About 59 percent of the Texas rate is above the Oklahoma rate. |
| `sprintson` | 3,240,000,000 | USD | [Sprintson and Oughton 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13536504/) “to be $2.42 Bn, $3.24 Bn, and $2.27 Bn, respectively” Input-output estimate for the blackout alone. |
| `cost_fed` | 4,300,000,000 | USD | [Federal Reserve Bank of Dallas, April 2021](https://www.dallasfed.org/research/economics/2021/0415) “the power outage cost $4.3 billion” |
| `hours` | 70.5 | hours | [Federal Reserve Bank of Dallas, April 2021](https://www.dallasfed.org/research/economics/2021/0415) “was 70.5 hours, with an average load shed close to 14,000 MW” |
| `megawatts` | 14,000 | MW | [Federal Reserve Bank of Dallas, April 2021](https://www.dallasfed.org/research/economics/2021/0415) “was 70.5 hours, with an average load shed close to 14,000 MW” |
| `household_share` | 0.36 | share of electricity | [Brattle Group for the Public Utility Commission of Texas, 2022 sales](https://interchange.puc.texas.gov/Documents/55837_7_1355260.PDF) “Residential VOLL $ per Unserved MWh 36%” Share of yearly sales, not of the power cut off in the storm. |
| `value_household` | 117.6 | USD per MWh | [Federal Reserve Bank of Dallas, April 2021](https://www.dallasfed.org/research/economics/2021/0415) “$6,733 per megawatt hour (MWh) for firms and $117.60 per MWh for households” |
| `household_part` | 41,785,632 | USD | `hours * megawatts * household_share * value_household`  |
| `value_high` | 10,000 | USD per MWh | **Our judgement.** A round value about 50 percent above the one the Dallas Fed uses for firms, applied to all power not delivered. |
| `uplift` | 2,100,000,000 | USD | [ERCOT, securitization under House Bill 4492](https://www.ercot.com/about/hb4492securitization) “authorizing ERCOT to finance an "uplift balance" amount of $2.1 billion” |
| `defaults` | 800,000,000 | USD | [ERCOT, securitization under House Bill 4492](https://www.ercot.com/about/hb4492securitization) “authorized ERCOT to finance a "default balance" amount of $800 million” |
| `storm_debt` | 10,100,000,000 | USD | [Forbes, August 2022](https://www.forbes.com/sites/robertbryce/2022/08/24/texas-consumers-on-hook-for-10-billion-in-debt-incurred-during-winter-storm-uri/) “Texas ratepayers are on the hook for at least $10.1 billion in debt” |
| `extra_gas` | 3,400,000,000 | USD | [Railroad Commission of Texas 2022](https://www.rrc.texas.gov/news/02822-securitization-financing-order/) “approximately $3.4 billion of extraordinary gas costs” |
| `interruption_insured` | 838,800,000 | USD | [Texas Department of Insurance, June 2022, table 1](https://www.tdi.texas.gov/reports/documents/feb2021-tx-winter-weather-summary-jun2022.pdf) “Business interruption 7,237 59.6% 33.1% 7.4% 0.0 $ 519.5 $ 838.8” |
| `incurred_all` | 10,635,400,000 | USD | [Texas Department of Insurance, June 2022, table 1](https://www.tdi.texas.gov/reports/documents/feb2021-tx-winter-weather-summary-jun2022.pdf) “Grand Total 511,473 59.4% 38.0% 2.6% 61.4 $ 8,849.2 $ 10,635.4” |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Freeze damage | 60 percent of the freeze damage is put down to the lost power. | No study separates it. The comparison with Oklahoma points to about 59 percent. | Count half, or none, or all. The total runs from about $13B to about $36B in 2025 prices. *Disputed:* A reviewer would say that frozen pipes at one insurer are weak evidence for all storm damage, and would estimate the share by type of claim. | −$2.28B |
| Freeze damage | The whole loss from the storm is taken from the national figure of $27.2B. | It covers insured and uninsured loss. The part of Texas in the insured loss divides it. | Count only the insured loss in Texas. *Disputed:* A reviewer would warn that the national figure includes interruption of business, which can overlap the next row. | −$4.94B |
| Lost output of firms | The value of the power not delivered stands for lost output. | It is the published method of the Dallas Fed for this event. | Use the input-output estimate. | −$1.21B |
| the whole record | The $80B to $130B of the Dallas Fed and the $86B to $129B of Perryman are not used. | They include long-run effects from multipliers. |  |  |
| Energy price rises | Price rises are money moved to sellers and are no loss to society. | Sellers of gas and power received the money. | Count the whole storm debt. | +$4.04B |
| Energy price rises | The extra cost of gas, $3.4B, is taken off. | The cold alone would partly have caused it. |  |  |
| Freeze damage | The overlap between insured interruption of business and lost output is left in. | Interruption of business was 7.9 percent of the insured loss in Texas. If the same share is in the whole damage, about $0.9B of this row could be counted again as lost output. The source does not say which part came from lost power and which from burst pipes, and the second kind is not in the value of the power not delivered. | Take it off. | −$1.08B |

## Lives and injuries

Deaths: 111 / 210 / 210 (low / central / high). FERC-NERC: at least 210 people died in the storm, most of them because of the power outages, so 210 is somewhat high for the blackout alone. The final state count of storm deaths is 246, of which 22 were traffic accidents. Dallas Fed: at least 111

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The comparison is the same cold with the power on. No study separates freeze damage caused by the lost power, so the central share of 60 percent is our assumption and the range runs from none to all of it. With none of it the total would be about $13B, with all of it about $36B. Do not use $80B to $130B as the loss: it includes long-run effects from multipliers. Price rises are money moved to sellers.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Dallas Fed](https://www.dallasfed.org/research/economics/2021/0415) | total_economic | USD 105,000,000,000 (2021) | Direct and indirect, multi-year effects included. |
| [Dallas Fed (VoLL)](https://www.dallasfed.org/research/economics/2021/0415) | business_interruption | USD 4,300,000,000 (2021) | Value of lost load: $6,733/MWh firms, $117.60 households. |
| [Perryman Group](https://www.perrymangroup.com/media/uploads/brief/perryman-preliminary-estimates-of-economic-costs-of-the-february-2021-texas-winter-storm-02-25-21.pdf) | gdp_output | USD 107,000,000,000 (2021) | Long-run gross product $85.8-128.7B from a preliminary multiplier model. |
| [Sprintson and Oughton](https://pmc.ncbi.nlm.nih.gov/articles/PMC13536504/) | gdp_output | USD 3,240,000,000 (2021) | Input-output estimate for the blackout alone. |
| [Texas Department of Insurance](https://www.tdi.texas.gov/reports/documents/feb2021-tx-winter-weather-summary-jun2022.pdf) | insured | USD 11,500,000,000 (2021) | Expected insurance payments in Texas from the whole storm, from insurers with about 94 percent of the property market. Not limited to damage from lost power. |
| [NOAA National Centers for Environmental Information](https://www.ncei.noaa.gov/access/billions/state-summary/TX) | direct_damage | USD 27,200,000,000 (2024) | Whole storm, all states, not only the part from lost power. |
| [State Farm, via Insurance Journal](https://www.insurancejournal.com/news/southcentral/2022/01/25/650780.htm) | insured | USD 343,000,000 (2021) | One insurer, frozen pipes only, Texas in 2021. The same article gives $21M for Oklahoma. Used to compare the two states. |
| [Forbes (Robert Bryce), storm debt to be repaid by customers](https://www.forbes.com/sites/robertbryce/2022/08/24/texas-consumers-on-hook-for-10-billion-in-debt-incurred-during-winter-storm-uri/) | victim_financial_loss | USD 10,100,000,000 (2021) | Money moved from customers to sellers of gas and electricity. |
| [Swiss Re, via Reinsurance News](https://www.swissre.com/media/press-release/nr-20211214-sigma-full-year-2021-preliminary-natcat-loss-estimates.html) | insured | USD 15,000,000,000 (2021) | Whole storm, all states. Preliminary estimate of December 2021. |
