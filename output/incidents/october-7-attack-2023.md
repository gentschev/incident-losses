# Hamas attack on Israel, 7 October 2023 (attack only)

`october-7-attack-2023` · terrorism_cbrn · started 2023-10-07 · confidence low

Armed groups from Gaza killed about 1,200 people, took 251 hostages and burned or looted border communities. The war that followed is excluded.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.01B | $2.41B | $3.36B |
| Loss to society | $1.01B | $2.41B | $3.36B |
| Loss to those harmed, lives and injuries priced | $3.6B | $9.04B | $22.5B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Homes, farms, vehicles, public buildings: property_damage | 374.5 | 710.2 | 915.4 | 1 | calculated |
| 2 | Housing the evacuees: relocation | 346.8 | 1,167.9 | 1,292.7 | 1 | calculated |
| 3 | Rescue, identification and site clearing: response_cleanup | 55.5 | 138.7 | 277.4 | 1 | assumed |
| 4 | Farms and businesses, first months: business_interruption | 160.9 | 268.2 | 640.8 | 1 | calculated |
| 5 | Treatment and trauma care: health_care | 69.4 | 121.5 | 233.9 | 1 | calculated |

### 1. Homes, farms, vehicles, public buildings

Rebuilding the 1,700 houses that were hit was put at NIS 2B (Calcalist, January 2024). Added: 1,200 cars that were written off, at NIS 100,000, and farm equipment, greenhouses and crops in 22 attacked communities at NIS 20M each, both our assumptions. Low is the damage to the 388 destroyed homes alone, NIS 1.35B (Tekuma administration). High is all direct damage that the state fund paid for in the first campaign, NIS 3.3B, which includes rocket damage elsewhere. State payments for homes stand for their value. As a check, NIS 1.47B had been spent on physical rebuilding by mid 2026.

| | Formula | Gives | Stored, ILS of 2024 |
|---|---|---|---|
| low | `homes_damage` | 1,350,000,000 | 1,350,000,000 |
| central | `property_sum` | 2,560,000,000 | 2,560,000,000 |
| high | `fund_direct` | 3,300,000,000 | 3,300,000,000 |

To 2025 US dollars: divide by 3.7 ILS for a dollar, then multiply by 1.0263 (US consumer prices).

### 2. Housing the evacuees

Housing for people from the strip around Gaza until they could return. Hotels cost NIS 3.2B in the first half year and NIS 5.26B to July 2024 for south and north together. The south was 52 percent of those entitled to leave and 22 percent of those still in hotels in April 2024; the middle of the two is used for the first half year and 22 percent after it: NIS 1.65B. Grants to people who found their own housing were NIS 1.3B in the south; a third is taken off for Ashkelon, which was hit by rockets and not entered. Interim housing for communities with destroyed homes cost NIS 1.71B. Low is the south's share of what was paid to January 2024, because the later war kept many away longer. High keeps the grants for Ashkelon.

| | Formula | Gives | Stored, ILS of 2024 |
|---|---|---|---|
| low | `evacuation_january * south_first` | 1,250,349,650 | 1,250,000,000 |
| central | `housing_sum` | 4,213,334,881 | 4,210,000,000 |
| high | `housing_sum + grants_south * ashkelon_people / grants_people` | 4,659,899,767 | 4,660,000,000 |

To 2025 US dollars: divide by 3.7 ILS for a dollar, then multiply by 1.0263 (US consumer prices).

### 3. Rescue, identification and site clearing

Rescue, identification of the dead, clearing of sites and first help for communities. No figure was found. The Tekuma administration was set up on 19 October 2023 with a first budget of NIS 1B. Central takes half of it, our split, because it also paid for housing and repairs that are counted above. Low is the standard range for an allowance. High is the whole budget.

| | Formula | Gives | Stored, ILS of 2024 |
|---|---|---|---|
| low | `first_budget * response_share * range_allowance_low` | 200,000,000 | 200,000,000 |
| central | `first_budget * response_share` | 500,000,000 | 500,000,000 |
| high | `first_budget` | 1,000,000,000 | 1,000,000,000 |

To 2025 US dollars: divide by 3.7 ILS for a dollar, then multiply by 1.0263 (US consumer prices).

### 4. Farms and businesses, first months

State payments for lost business near Gaza, NIS 2.31B over three years (Tax Authority). The first campaign was 74 percent of such payments in the whole country, and October to December 2023 was 57 percent of that (State Comptroller). Central applies both shares: NIS 0.97B for the first three months. Later losses belong to the war. Low is the standard range for an estimate, high the full three years. The area was closed, so nobody replaced the work and the share is 1.

| | Formula | Gives | Stored, ILS of 2024 |
|---|---|---|---|
| low | `business_sum * range_estimate_low` | 580,164,799 | 580,000,000 |
| central | `business_sum` | 966,941,332 | 967,000,000 |
| high | `claims_envelope` | 2,310,000,000 | 2,310,000,000 |

To 2025 US dollars: divide by 3.7 ILS for a dollar, then multiply by 1.0263 (US consumer prices).

### 5. Treatment and trauma care

National Insurance has recognized 5,526 people with injuries and 37,233 with psychological harm since the attack; 85 percent of all victims are from the day itself. Hospital: ten days each (assumed) at the state tariff of NIS 2,902. Therapy: one course of 24 sessions at $2,560 each (ZAKA). Low is the NIS 250M the cabinet set aside for treating people hurt that day. High gives a course to all 74,593 people recognized for that day. Care over a lifetime for the worst hurt is not included.

| | Formula | Gives | Stored, ILS of 2024 |
|---|---|---|---|
| low | `care_budget` | 250,000,000 | 250,000,000 |
| central | `care_sum` | 437,710,763 | 438,000,000 |
| high | `stays + victims_day * therapy` | 843,318,020 | 843,000,000 |

To 2025 US dollars: divide by 3.7 ILS for a dollar, then multiply by 1.0263 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `homes_damage` | 1,350,000,000 | ILS | [Tekuma administration damage figure, via Globes](https://en.globes.co.il/en/article-tekuma-administration-unveils-gaza-envelope-plan-1001475634) “388 homes in the Gaza Envelope were destroyed. The damage is assessed at NIS 1.35 billion.” |
| `homes_all` | 2,000,000,000 | ILS | [Calcalist, Ctech, January 2024](https://www.calcalistech.com/ctechnews/article/h1iofbdoa) “Reconstruction of 1,700 destroyed homes in Gaza periphery to cost NIS 2 billion” All 1,700 houses that were damaged, with the streets and pipes around them. |
| `cars_lost` | 1,200 | vehicles | [Tax Authority official, in Documenting Our Decline](https://documentingourdecline.substack.com/p/october-7th-festival-cars) “About 400 vehicles that were damaged in a superficial manner were repaired” About 1,600 vehicles were collected and 400 of them repaired; the rest were total losses. |
| `car_value` | 100,000 | ILS | **Our judgement.** A used car of average age, assumed. |
| `communities` | 22 | communities | [ZAKA](https://give.zakaworld.org/pathway/october-7th) “over 1,200 people were murdered across 22 communities in southern Israel” |
| `farm_damage` | 20,000,000 | ILS a community | **Our judgement.** Greenhouses, tractors, irrigation, sheds and crops. One attacked kibbutz put its direct damage at 'tens of millions of shekels' (Times of Israel, November 2024). Others lost less. |
| `fund_direct` | 3,300,000,000 | ILS | [Israel Tax Authority, in Calcalist](https://www.calcalistech.com/ctechnews/article/hjhvwdmifg) “compared with NIS 3.3 billion ($1.08 billion) for direct damage” All direct damage of the first campaign, in the whole country. A significant part of it was on 7 October. |
| `hotels_half_year` | 3,200,000,000 | ILS | [Tourism Ministry, in the Jerusalem Post, April 2024](https://www.jpost.com/israel-hamas-war/article-795871) “a total of NIS 3.2 billion was paid to hotels housing evacuees from Israel's north and south” |
| `hotels_july` | 5,260,000,000 | ILS | [State Comptroller of Israel, 2026](https://library.mevaker.gov.il/sites/DigitalLibrary/Documents/2026/Evacuation/EN/2026-Evacuation-301-Taktzir-EN.pdf) “NIS 5.26 billion” Hotels for all evacuees to the end of July 2024. |
| `evacuees_south` | 74,500 | people | [Israel, reply to the UN Committee on the Rights of the Child](https://www.un.org/unispal/sites/default/files/2024/09/G2414896.pdf) “approximately 74,500 are from localities in the region surrounding Gaza” Entitled to leave their homes. |
| `evacuees_north` | 68,500 | people | [Israel, reply to the UN Committee on the Rights of the Child](https://www.un.org/unispal/sites/default/files/2024/09/G2414896.pdf) “about 68,500 of them are from localities in northern Israel” |
| `hotel_april` | 27,000 | people | [Tourism Ministry, in the Jerusalem Post, April 2024](https://www.jpost.com/israel-hamas-war/article-795871) “currently 27,000 evacuees being housed in hotels, 21,000 of whom are from the” |
| `hotel_april_north` | 21,000 | people | [Tourism Ministry, in the Jerusalem Post, April 2024](https://www.jpost.com/israel-hamas-war/article-795871) “currently 27,000 evacuees being housed in hotels, 21,000 of whom are from the” |
| `grants_south` | 1,300,000,000 | ILS | [National Insurance Institute of Israel, October 2026](https://www.btl.gov.il/English%20Homepage/About/PressReleases/Pages/Oct7-info2026.aspx) “accommodation grants of approximately NIS 1.3 billion were paid to 131,000 citizens” For people from the south who found their own housing. |
| `grants_people` | 131,000 | people | [National Insurance Institute of Israel, October 2026](https://www.btl.gov.il/English%20Homepage/About/PressReleases/Pages/Oct7-info2026.aspx) “accommodation grants of approximately NIS 1.3 billion were paid to 131,000 citizens” |
| `ashkelon_people` | 45,000 | people | [Calcalist, Ctech, January 2024](https://www.calcalistech.com/ctechnews/article/h1iofbdoa) People from Ashkelon who got grants. The city was hit by rockets and was not entered. |
| `interim_housing` | 1,713,000,000 | ILS | [Tekuma administration, in the Jerusalem Post, July 2026](https://www.jpost.com/israel-news/article-901165) “NIS 1.465 billion for physical reconstruction and NIS 1.713 billion for interim housing” Temporary homes for communities whose houses could not be used. |
| `evacuation_january` | 2,400,000,000 | ILS | [Calcalist, Ctech, January 2024](https://www.calcalistech.com/ctechnews/article/h1iofbdoa) Hotels and grants for south and north together, to January 2024. |
| `first_budget` | 1,000,000,000 | ILS | [Globes, October 2023 and April 2024](https://www.globes.co.il/news/article.aspx?did=1001461285) “תקציב המינהלת הוא, לעת עתה, מיליארד שקלים” First budget of the Tekuma administration, set up on 19 October 2023. |
| `response_share` | 0.5 | share | **Our judgement.** Our split. The first budget also paid for housing and the first repairs, which are counted in other rows. |
| `claims_envelope` | 2,310,000,000 | ILS | [Israel Tax Authority, in Maariv via baba](http://news.itsbaba.com/211225/israel-s-compensation-fund-pays-billions-for-war-damage-211225) “those in the Gaza envelope received about 2.31 billion shekels” Lost business near Gaza, 12,400 claims over three years. |
| `fund_indirect_first` | 22,400,000,000 | ILS | [Israel Tax Authority, in Calcalist](https://www.calcalistech.com/ctechnews/article/hjhvwdmifg) “NIS 22.4 billion ($7.3 billion) was paid for indirect damage” Whole country, first campaign. |
| `fund_indirect_all` | 30,340,000,000 | ILS | [Israel Tax Authority, in Maariv via baba](http://news.itsbaba.com/211225/israel-s-compensation-fund-pays-billions-for-war-damage-211225) Whole country, three years. |
| `paid_2023` | 12,700,000,000 | ILS | [State Comptroller of Israel, 2025](https://library.mevaker.gov.il/sites/DigitalLibrary/Documents/2025/Swords-of-Iron-3/2025.6-North-and-Small-Businesses-ALL-EN.pdf) “paid approximately NIS 4 billion to businesses for claims related to October 2023, and by June 2024 ... an additional NIS 8.7 billion” Whole country, for October to December 2023: 4 billion plus 8.7 billion. |
| `victims_day` | 74,593 | people | [National Insurance Institute of Israel, October 2026](https://www.btl.gov.il/English%20Homepage/About/PressReleases/Pages/Oct7-info2026.aspx) “74,593 people were recognized as victims of hostile actions” Recognized for the day of the attack. |
| `victims_all` | 87,425 | people | [National Insurance Institute of Israel, October 2026](https://www.btl.gov.il/English%20Homepage/About/PressReleases/Pages/Oct7-info2026.aspx) “87,425 new victims of hostile actions have been recognized” Three years. |
| `hurt_body` | 3,171 | people | [National Insurance Institute, in Ynet](https://www.ynetnews.com/article/syoxxh1omx) “3,171 for physical injuries and 2,355 for combined physical and psychological injuries” |
| `hurt_both` | 2,355 | people | [National Insurance Institute, in Ynet](https://www.ynetnews.com/article/syoxxh1omx) “3,171 for physical injuries and 2,355 for combined physical and psychological injuries” |
| `hurt_mind` | 34,878 | people | [National Insurance Institute, in Ynet](https://www.ynetnews.com/article/syoxxh1omx) “34,878 were approved on psychological grounds” |
| `hospital_day` | 2,902 | ILS a day | [Ministry of Health price list, via Travel-Ins](https://travel-ins.tours/medical-costs-in-israel-for-tourists) “previous tariff ₪2,902” Day in a general ward before April 2025. |
| `hospital_days` | 10 | days | **Our judgement.** Assumed. Gunshot and blast wounds, with later operations. |
| `therapy_usd` | 2,560 | USD a course | [ZAKA](https://give.zakaworld.org/pathway/october-7th) “(24 Sessions) Cost: $2,560/Volunteer” Trauma therapy for one person, 24 sessions. |
| `care_budget` | 250,000,000 | ILS | [Israeli cabinet, in Globes](https://en.globes.co.il/en/article-cabinet-approves-extra-nis-33b-budget-for-evacuees-1001487612) Budget for treating people hurt on 7 October. |
| `property_sum` | 2,560,000,000 | ILS | `homes_all + cars_lost * car_value + communities * farm_damage`  |
| `south_first` | 0.520979 | share | `evacuees_south / (evacuees_south + evacuees_north)` Share of the south among those entitled to leave. |
| `south_april` | 0.222222 | share | `1 - hotel_april_north / hotel_april` Share of the south in hotels after half a year. |
| `hotels_south` | 1,646,899,767 | ILS | `hotels_half_year * mean(south_first, south_april) + (hotels_july - hotels_half_year) * south_april`  |
| `housing_sum` | 4,213,334,881 | ILS | `hotels_south + grants_south * (1 - ashkelon_people / grants_people) + interim_housing`  |
| `business_sum` | 966,941,332 | ILS | `claims_envelope * fund_indirect_first / fund_indirect_all * paid_2023 / fund_indirect_first`  |
| `day_share` | 0.853223 | share | `victims_day / victims_all` Share of all victims who were hurt on the day itself. |
| `therapy` | 9,471 | ILS a course | `therapy_usd * fx("ILS", 2024)`  |
| `stays` | 136,826,659 | ILS | `(hurt_body + hurt_both) * day_share * hospital_days * hospital_day`  |
| `care_sum` | 437,710,763 | ILS | `stays + (hurt_mind + hurt_both) * day_share * therapy`  |

Standard values from `data/cost_model.toml`: `range_allowance_low` = 0.4, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| the whole record | Only the attack is counted, not the war that followed. | The war is listed separately as known missing. |  |  |
| Homes, farms, vehicles, public buildings | State payments for homes stand for their value, and direct payments of the first campaign bound the figure. | About NIS 3.3 billion of direct damage was paid for that campaign, a significant part of it from 7 October. |  |  |
| Homes, farms, vehicles, public buildings | The three-year fund total of NIS 8.3 billion is not used. | It includes later war damage, including missile strikes in 2025 and 2026. |  |  |
| Rescue, identification and site clearing | The NIS 19 billion five-year plan is not adopted. | A quarter is new development, and part of the rest was caused by the later war. | Count the NIS 14 billion rehabilitation part. | not worked out |
| Farms and businesses, first months | All of it is a loss to society. | The area was closed, so nobody replaced the work. |  |  |
| Housing the evacuees | Housing costs are counted until people could return, although the later war kept many away longer. | They left because the attack made their homes unusable or unsafe, and no source separates the two causes. | Count only the south's share of what was paid to January 2024. | −$821M |

## Lives and injuries

Deaths: 1195 / 1200 / 1200 (low / central / high). Around 1,200 (Associated Press, Israeli government).

Serious injuries: 630 / 1457 / not known (low / central / high). 1,457 wounded people were taken to hospital on the first day (Israeli Ministry of Health, in Springer 2024). 630 were admitted according to the trauma registry.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The attack cannot be cleanly separated from the war. The war's cost, in the hundreds of billions of shekels, is in known_missing.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Government five-year plan for the border region](https://www.timesofisrael.com/government-approves-framework-for-nis-19-billion-plan-to-rehabilitate-area-near-gaza/) | response_cleanup | ILS 19,000,000,000 (2024) | A quarter is for new development, not repair. The state auditor splits it into NIS 14B of rehabilitation and NIS 5B of development. The rehabilitation part also covers temporary housing and services over five years, some of it caused by the war that followed. |
| [Tekuma administration damage figure, via Globes](https://en.globes.co.il/en/article-tekuma-administration-unveils-gaza-envelope-plan-1001475634) | direct_damage | ILS 1,350,000,000 (2024) | Homes only. |
| [Israel Tax Authority compensation fund, three-year total](http://www.gov.il/en/pages/sa061026-1) | direct_damage | ILS 8,300,000,000 (2026) | All direct war damage since the attack, including Iranian missile strikes in 2025 and 2026. An upper bound for the attack. About NIS 3.3B relates to the first campaign, a significant part of it from 7 October (Ctech). |
