# Fukushima Daiichi nuclear accident

`fukushima-daiichi-2011` · energy_nuclear · started 2011-03-11 · confidence medium

Tsunami knocked out cooling at three reactors, causing meltdowns and mass evacuation. Tsunami damage itself is excluded here.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $163B | $215B | $374B |
| Loss to society | $146B | $194B | $351B |
| Loss to those harmed, lives and injuries priced | $163B | $216B | $379B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Decommissioning, spent: response_cleanup | 27,713.6 | 27,713.6 | 27,713.6 | 1 | adopted |
| 2 | Decommissioning, to come: response_cleanup | 18,709.3 | 38,436.3 | 58,482.0 | 1 | calculated |
| 3 | Decontamination, spent: response_cleanup | 44,646.1 | 44,646.1 | 44,646.1 | 1 | calculated |
| 4 | Decontamination, to come: response_cleanup | 3,625.6 | 5,258.0 | 109,449.6 | 1 | calculated |
| 5 | Interim storage of soil, spent: response_cleanup | 6,547.1 | 6,547.1 | 6,547.1 | 1 | calculated |
| 6 | Interim storage of soil, to come: response_cleanup | 6,785.5 | 11,152.1 | 11,152.1 | 1 | calculated |
| 7 | Land, houses and goods: property_damage | 9,315.1 | 18,630.3 | 27,734.6 | 1 | adjusted |
| 8 | Reactors 1 to 4 written off: property_damage | 1,822.1 | 2,625.5 | 3,330.3 | 1 | adopted |
| 9 | Lost profit of firms and farms: business_interruption | 33,668.9 | 43,683.1 | 45,477.1 | 0.5 | adjusted |
| 10 | Power that reactors 1 to 4 would have made: business_interruption | 3,128.1 | 9,384.4 | 31,281.5 | 1 | calculated |
| 11 | Lost wages of evacuees: output_loss | 3,401.8 | 3,401.8 | 3,410.4 | 1 | adopted |
| 12 | Evacuation: relocation | 3,643.4 | 3,643.4 | 4,409.1 | 1 | adopted |
| 13 | Health checks: health_care | 308.2 | 308.2 | 308.2 | 1 | adopted |
| 14 | Payments for distress: death_injury_compensation (beside the loss, not added) | 22,434.0 | 22,434.0 | 22,912.4 | 0 | calculated |
| 15 | Fuel to replace the reactors that were shut by decision: induced_response (beside the loss, not added) | 154,122.9 | 205,438.6 | 349,720.1 | 1 | calculated |

### 1. Decommissioning, spent

Decommissioning and contaminated water, money spent up to March 2026: 2.2477 trillion yen (Board of Audit of Japan, November 2026). Priced in 2016 yen, which gives the same dollar amount as converting TEPCO's yearly payments year by year.

| | Formula | Gives | Stored, JPY of 2016 |
|---|---|---|---|
| low | `decom_spent` | 2,247,700,000,000 | 2,247,700,000,000 |
| central | `decom_spent` | 2,247,700,000,000 | 2,247,700,000,000 |
| high | `decom_spent` | 2,247,700,000,000 | 2,247,700,000,000 |

To 2025 US dollars: divide by 108.8 JPY for a dollar, then multiply by 1.3414 (US consumer prices).

### 2. Decommissioning, to come

Decommissioning still to come. Central is the official total of 8 trillion yen less 2.2477 trillion spent, not discounted. Low is the 3.59 trillion of future work that the Board of Audit could put a number on, discounted at 2 percent over 25 years. High is the Japan Center for Economic Research total of 11 trillion with release of treated water to the sea, less the money spent. Discounting the central figure in the same way would give about 4.5 trillion.

| | Formula | Gives | Stored, JPY of 2025 |
|---|---|---|---|
| low | `decom_future_audited * spread(discount_rate, discount_years)` | 2,803,568,349,607 | 2,800,000,000,000 |
| central | `decom_total - decom_spent` | 5,752,300,000,000 | 5,752,300,000,000 |
| high | `decom_total_high - decom_spent` | 8,752,300,000,000 | 8,752,300,000,000 |

To 2025 US dollars: divide by 149.7 JPY for a dollar, then multiply by 1.0000 (US consumer prices).

### 3. Decontamination, spent

Decontamination, money spent up to March 2026: 3.2131 trillion yen charged to TEPCO plus 0.4079 trillion paid by the state in the special zones (Board of Audit of Japan 2026).

| | Formula | Gives | Stored, JPY of 2016 |
|---|---|---|---|
| low | `decon_tepco + decon_state` | 3,621,000,000,000 | 3,621,000,000,000 |
| central | `decon_tepco + decon_state` | 3,621,000,000,000 | 3,621,000,000,000 |
| high | `decon_tepco + decon_state` | 3,621,000,000,000 | 3,621,000,000,000 |

To 2025 US dollars: divide by 108.8 JPY for a dollar, then multiply by 1.3414 (US consumer prices).

### 4. Decontamination, to come

Decontamination still to come. Central is the official total of 4.0 trillion yen less 3.2131 trillion spent. Low is the March 2026 estimate of 3.7557 trillion less the same. High is the Japan Center for Economic Research (2019) total of 20 trillion, which includes final disposal of the removed soil, less all money spent.

| | Formula | Gives | Stored, JPY of 2025 |
|---|---|---|---|
| low | `decon_estimate_2026 - decon_tepco` | 542,600,000,000 | 542,600,000,000 |
| central | `decon_total - decon_tepco` | 786,900,000,000 | 786,900,000,000 |
| high | `decon_total_high - decon_tepco - decon_state` | 16,379,000,000,000 | 16,380,000,000,000 |

To 2025 US dollars: divide by 149.7 JPY for a dollar, then multiply by 1.0000 (US consumer prices).

### 5. Interim storage of soil, spent

Interim storage of contaminated soil, money spent up to March 2026: 0.5310 trillion yen (Board of Audit of Japan 2026).

| | Formula | Gives | Stored, JPY of 2016 |
|---|---|---|---|
| low | `storage_spent` | 531,000,000,000 | 531,000,000,000 |
| central | `storage_spent` | 531,000,000,000 | 531,000,000,000 |
| high | `storage_spent` | 531,000,000,000 | 531,000,000,000 |

To 2025 US dollars: divide by 108.8 JPY for a dollar, then multiply by 1.3414 (US consumer prices).

### 6. Interim storage of soil, to come

Interim storage still to come. Central is the official total of 2.2 trillion yen less the 0.531 trillion spent. Low is the March 2026 estimate of 1.5465 trillion less the same. Not discounted.

| | Formula | Gives | Stored, JPY of 2025 |
|---|---|---|---|
| low | `storage_estimate_2026 - storage_spent` | 1,015,500,000,000 | 1,015,500,000,000 |
| central | `storage_total - storage_spent` | 1,669,000,000,000 | 1,669,000,000,000 |
| high | `storage_total - storage_spent` | 1,669,000,000,000 | 1,669,000,000,000 |

To 2025 US dollars: divide by 149.7 JPY for a dollar, then multiply by 1.0000 (US consumer prices).

### 7. Land, houses and goods

TEPCO compensation agreed by October 2026 for property lost or reduced in value, 1.511 trillion yen. It stands in for land, houses and goods in the evacuated area, at values before the accident. Low takes half, because most of the evacuated land has been reopened (our assumption). High is the March 2026 estimate of 1.5652 trillion plus 0.6842 trillion for replacement housing, which is partly an upgrade.

| | Formula | Gives | Stored, JPY of 2016 |
|---|---|---|---|
| low | `property_agreed * property_low_share` | 755,500,000,000 | 755,500,000,000 |
| central | `property_agreed` | 1,511,000,000,000 | 1,511,000,000,000 |
| high | `property_needed + housing_needed` | 2,249,400,000,000 | 2,249,400,000,000 |

To 2025 US dollars: divide by 108.8 JPY for a dollar, then multiply by 1.3414 (US consumer prices).

### 8. Reactors 1 to 4 written off

Write-off of reactors 1 to 4 in TEPCO's accounts for the year to March 2011: ¥101.6 billion for the plant and ¥44.8 billion for its fuel. The same charge of ¥207.0 billion also held ¥45.8 billion for decommissioning and ¥14.6 billion for disposal of fuel, which are in the rows above. Low is the plant alone. High adds ¥39.3 billion for the cancelled units 7 and 8.

| | Formula | Gives | Stored, JPY of 2011 |
|---|---|---|---|
| low | `plant_written_off` | 101,600,000,000 | 101,600,000,000 |
| central | `plant_written_off + fuel_written_off` | 146,400,000,000 | 146,400,000,000 |
| high | `plant_written_off + fuel_written_off + units_7_8` | 185,700,000,000 | 185,700,000,000 |

To 2025 US dollars: divide by 79.81 JPY for a dollar, then multiply by 1.4312 (US consumer prices).

### 9. Lost profit of firms and farms

TEPCO compensation agreed by October 2026 for lost profit of firms and farms, including shipping bans and lost custom through fear of contamination: 3.5429 trillion yen. It stands in for lost margin. Low leaves out lump sums and indirect losses. High is the March 2026 estimate. Share 0.5 because growers and firms elsewhere supplied part of the lost sales.

| | Formula | Gives | Stored, JPY of 2016 |
|---|---|---|---|
| low | `firms_agreed - lump_sums - indirect` | 2,730,800,000,000 | 2,730,700,000,000 |
| central | `firms_agreed` | 3,542,900,000,000 | 3,542,900,000,000 |
| high | `firms_needed` | 3,688,400,000,000 | 3,688,400,000,000 |

To 2025 US dollars: divide by 108.8 JPY for a dollar, then multiply by 1.3414 (US consumer prices).

### 10. Power that reactors 1 to 4 would have made

Fuel to replace the power of reactors 1 to 4 themselves. They had 2,812 MW of Japan's 48,960 MW, 5.7 percent of the ¥3.1 trillion a year for all idle reactors (Neidell, Uchida and Veronesi 2019) = ¥178 billion a year. Central takes three years: four as at Three Mile Island, less one for repairs that the earthquake and the flood would have required anyway (our assumption). Low is one year, high ten. Share 1: this is extra fuel.

| | Formula | Gives | Stored, JPY of 2012 |
|---|---|---|---|
| low | `fuel_all_reactors * mw_1_to_4 / mw_japan * years_low` | 178,047,385,621 | 178,000,000,000 |
| central | `fuel_all_reactors * mw_1_to_4 / mw_japan * years_central` | 534,142,156,863 | 534,000,000,000 |
| high | `fuel_all_reactors * mw_1_to_4 / mw_japan * years_high` | 1,780,473,856,209 | 1,780,000,000,000 |

To 2025 US dollars: divide by 79.79 JPY for a dollar, then multiply by 1.4022 (US consumer prices).

### 11. Lost wages of evacuees

TEPCO compensation agreed by October 2026 for lost wages of evacuees who could not work: 0.2759 trillion yen.

| | Formula | Gives | Stored, JPY of 2016 |
|---|---|---|---|
| low | `wages_agreed` | 275,900,000,000 | 275,900,000,000 |
| central | `wages_agreed` | 275,900,000,000 | 275,900,000,000 |
| high | `wages_needed` | 276,600,000,000 | 276,600,000,000 |

To 2025 US dollars: divide by 108.8 JPY for a dollar, then multiply by 1.3414 (US consumer prices).

### 12. Evacuation

TEPCO compensation agreed by October 2026 for evacuation costs, temporary returns and radiation checks: 0.2955 trillion yen. High is the March 2026 estimate.

| | Formula | Gives | Stored, JPY of 2016 |
|---|---|---|---|
| low | `evacuation_agreed` | 295,500,000,000 | 295,500,000,000 |
| central | `evacuation_agreed` | 295,500,000,000 | 295,500,000,000 |
| high | `evacuation_needed` | 357,600,000,000 | 357,600,000,000 |

To 2025 US dollars: divide by 108.8 JPY for a dollar, then multiply by 1.3414 (US consumer prices).

### 13. Health checks

Contribution to the Fukushima fund for health checks: 25 billion yen (TEPCO 2026).

| | Formula | Gives | Stored, JPY of 2016 |
|---|---|---|---|
| low | `health_fund` | 25,000,000,000 | 25,000,000,000 |
| central | `health_fund` | 25,000,000,000 | 25,000,000,000 |
| high | `health_fund` | 25,000,000,000 | 25,000,000,000 |

To 2025 US dollars: divide by 108.8 JPY for a dollar, then multiply by 1.3414 (US consumer prices).

### 14. Payments for distress

Payments for distress of evacuees, 1.3455 trillion yen, and to people who left voluntarily or stayed in fear, 0.4740 trillion (TEPCO, October 2026). Shown beside the loss.

| | Formula | Gives | Stored, JPY of 2016 |
|---|---|---|---|
| low | `distress_agreed + voluntary_agreed` | 1,819,500,000,000 | 1,819,500,000,000 |
| central | `distress_agreed + voluntary_agreed` | 1,819,500,000,000 | 1,819,500,000,000 |
| high | `distress_needed + voluntary_needed` | 1,858,300,000,000 | 1,858,300,000,000 |

To 2025 US dollars: divide by 108.8 JPY for a dollar, then multiply by 1.3414 (US consumer prices).

### 15. Fuel to replace the reactors that were shut by decision

Replacement fossil fuel after Japan shut its other reactors: about 3.1 trillion yen a year (Neidell, Uchida and Veronesi 2019) for 3 (low) or 4 years (central), less the 5.7 percent of capacity that was in the damaged reactors. High is 1.7 times the central amount: most reactors stayed shut after 2014, but the study stops there. The other reactors worked, so this is a response to the accident and is shown beside the loss.

| | Formula | Gives | Stored, JPY of 2012 |
|---|---|---|---|
| low | `fuel_all_reactors * years_shut_low * (1 - mw_1_to_4 / mw_japan)` | 8,765,857,843,137 | 8,770,000,000,000 |
| central | `fuel_all_reactors * years_shut * (1 - mw_1_to_4 / mw_japan)` | 11,687,810,457,516 | 11,690,000,000,000 |
| high | `fuel_all_reactors * years_shut * (1 - mw_1_to_4 / mw_japan) * range_estimate_high` | 19,869,277,777,778 | 19,900,000,000,000 |

To 2025 US dollars: divide by 79.79 JPY for a dollar, then multiply by 1.4022 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `decom_spent` | 2,247,700,000,000 | JPY | [Board of Audit of Japan 2026](https://www.jbaudit.go.jp/report/new/all/pdf/fy07_09_01.pdf) “2兆2477億円” Fiscal years 2012 to 2025. |
| `decom_total` | 8,000,000,000,000 | JPY | [Asahi Shimbun, on the estimate of the economy ministry (2023)](https://www.asahi.com/ajw/articles/17029278) Official total for decommissioning and contaminated water. |
| `decom_total_high` | 11,000,000,000,000 | JPY | [Japan Center for Economic Research 2019, release of treated water to the sea](https://www.jcer.or.jp/jcer_download_log.php?file_post_id=49662&post_id=49661) |
| `decom_future_audited` | 3,590,000,000,000 | JPY | [Board of Audit of Japan 2026](https://www.jbaudit.go.jp/report/new/all/pdf/fy07_09_01.pdf) The part of the future work that the board could put a number on. |
| `discount_rate` | 0.02 | a year | **Our judgement.** A low real rate, for the low case only. |
| `discount_years` | 25 | years | **Our judgement.** Assumed even spending over 25 years. |
| `decon_tepco` | 3,213,100,000,000 | JPY | [Board of Audit of Japan 2026](https://www.jbaudit.go.jp/report/new/all/pdf/fy07_09_01.pdf) “除染関係3兆2131億円” Charged to TEPCO to March 2026. |
| `decon_state` | 407,900,000,000 | JPY | [Board of Audit of Japan 2026](https://www.jbaudit.go.jp/report/new/all/pdf/fy07_09_01.pdf) Paid by the state in the special zones. |
| `decon_total` | 4,000,000,000,000 | JPY | [Asahi Shimbun, on the estimate of the economy ministry (2023)](https://www.asahi.com/ajw/articles/17029278) |
| `decon_estimate_2026` | 3,755,700,000,000 | JPY | [JPJJ on the report of the Board of Audit](https://jpjj.jp/articles/jbaudit-tepco-fukushima-compensation-recovery/) “除染3兆7557億余円” Estimate of March 2026. |
| `decon_total_high` | 20,000,000,000,000 | JPY | [Japan Center for Economic Research 2019](https://www.jcer.or.jp/english/accident-cleanup-costs-rising-to-35-80-trillion-yen-in-40-years) Includes final disposal of the removed soil. |
| `storage_spent` | 531,000,000,000 | JPY | [Board of Audit of Japan 2026](https://www.jbaudit.go.jp/report/new/all/pdf/fy07_09_01.pdf) “中間貯蔵施設関連5310億円” |
| `storage_total` | 2,200,000,000,000 | JPY | [Asahi Shimbun, on the estimate of the economy ministry (2023)](https://www.asahi.com/ajw/articles/17029278) |
| `storage_estimate_2026` | 1,546,500,000,000 | JPY | [JPJJ on the report of the Board of Audit](https://jpjj.jp/articles/jbaudit-tepco-fukushima-compensation-recovery/) “中間貯蔵施設1兆5465億余円” |
| `property_agreed` | 1,511,000,000,000 | JPY | [TEPCO, compensation agreed by item, end of October 2026](https://www.tepco.co.jp/fukushima_hq/compensation/images/jisseki03-j.pdf) “財物価値の喪失又は減少等 \| 15,110億円” |
| `property_low_share` | 0.5 | share | **Our judgement.** Most of the evacuated land has been reopened. |
| `property_needed` | 1,565,200,000,000 | JPY | [TEPCO, compensation needed (application of March 2026) and agreed](https://www.tepco.co.jp/fukushima_hq/images/261214_01_j.pdf) “財物価値の喪失又は減少等 \| 15,652億円” |
| `housing_needed` | 684,200,000,000 | JPY | [TEPCO, compensation needed (application of March 2026) and agreed](https://www.tepco.co.jp/fukushima_hq/images/261214_01_j.pdf) “住居確保損害 \| 6,842億円” Partly an upgrade, so only in the high case. |
| `plant_written_off` | 101,600,000,000 | JPY | [TEPCO, results for the year to March 2011](https://www.tepco.co.jp/en/corpinfo/ir/tool/presen/pdf/110520-e.pdf) “Loss on impairment of the damaged nuclear facilities: \101.6 billion” |
| `fuel_written_off` | 44,800,000,000 | JPY | [TEPCO, results for the year to March 2011](https://www.tepco.co.jp/en/corpinfo/ir/tool/presen/pdf/110520-e.pdf) “Loss on nuclear fuels: \44.8 billion” |
| `units_7_8` | 39,300,000,000 | JPY | [TEPCO, results for the year to March 2011](https://www4.tepco.co.jp/en/wp-content/uploads/hd05-02-03-001-001-110526-e.pdf) “cancellation of Fukushima Daiichi Units 7 and 8 construction plan” |
| `firms_agreed` | 3,542,900,000,000 | JPY | [TEPCO, compensation agreed by item, end of October 2026](https://www.tepco.co.jp/fukushima_hq/compensation/images/jisseki03-j.pdf) “法人・個人事業主の方に係る項目 \| 35,429億円” |
| `lump_sums` | 268,100,000,000 | JPY | [TEPCO, compensation agreed by item, end of October 2026](https://www.tepco.co.jp/fukushima_hq/compensation/images/jisseki03-j.pdf) “一括賠償（営業損害、風評被害等） \| 2,681億円” |
| `indirect` | 544,000,000,000 | JPY | [TEPCO, compensation agreed by item, end of October 2026](https://www.tepco.co.jp/fukushima_hq/compensation/images/jisseki03-j.pdf) “間接損害等その他 \| 5,440億円” |
| `firms_needed` | 3,688,400,000,000 | JPY | [TEPCO, compensation needed (application of March 2026) and agreed](https://www.tepco.co.jp/fukushima_hq/images/261214_01_j.pdf) “36,884億円” |
| `fuel_all_reactors` | 3,100,000,000,000 | JPY a year | [Neidell, Uchida and Veronesi 2019](https://www.nber.org/system/files/working_papers/w26395/w26395.pdf) Extra fossil fuel while all reactors stood still, 2011 to 2014. |
| `mw_1_to_4` | 2,812 | MW | [International Atomic Energy Agency, mission report 2011](https://www-pub.iaea.org/mtcd/meetings/pdfplus/2011/cn200/documentation/cn200_final-fukushima-mission_report.pdf) “Unit 1 (BWR3) 460 MW(e), Units 2, 3, 4 and 5 (4-BWR4) 784 MW(e)” 460 + 784 + 784 + 784 MW. |
| `mw_japan` | 48,960 | MW | [Bloomberg, 25 July 2011](https://www.bloomberg.com/news/articles/2011-07-25/japan-has-14-355-megawatts-of-nuclear-capacity-online-table) “the 54 nuclear reactors, with total capacity of 48,960 megawatts” |
| `years_low` | 1 | years | **Our judgement.** Low case. |
| `years_central` | 3 | years | **Our judgement.** Four years as at Three Mile Island, less one for repairs that the earthquake and the flood would have required anyway. |
| `years_high` | 10 | years | **Our judgement.** High case. |
| `wages_agreed` | 275,900,000,000 | JPY | [TEPCO, compensation agreed by item, end of October 2026](https://www.tepco.co.jp/fukushima_hq/compensation/images/jisseki03-j.pdf) “就労不能損害 \| 2,759億円” |
| `wages_needed` | 276,600,000,000 | JPY | [TEPCO, compensation needed (application of March 2026) and agreed](https://www.tepco.co.jp/fukushima_hq/images/261214_01_j.pdf) “就労不能損害 \| 2,766億円” |
| `evacuation_agreed` | 295,500,000,000 | JPY | [TEPCO, compensation agreed by item, end of October 2026](https://www.tepco.co.jp/fukushima_hq/compensation/images/jisseki03-j.pdf) “検査費用等 \| 2,955億円” |
| `evacuation_needed` | 357,600,000,000 | JPY | [TEPCO, compensation needed (application of March 2026) and agreed](https://www.tepco.co.jp/fukushima_hq/images/261214_01_j.pdf) “検査費用等 \| 3,576億円” |
| `health_fund` | 25,000,000,000 | JPY | [TEPCO, compensation agreed by item, end of October 2026](https://www.tepco.co.jp/fukushima_hq/compensation/images/jisseki03-j.pdf) “福島県民健康管理基金 \| 250億円” |
| `distress_agreed` | 1,345,500,000,000 | JPY | [TEPCO, compensation agreed by item, end of October 2026](https://www.tepco.co.jp/fukushima_hq/compensation/images/jisseki03-j.pdf) “精神的損害 \| 13,455億円” |
| `voluntary_agreed` | 474,000,000,000 | JPY | [TEPCO, compensation agreed by item, end of October 2026](https://www.tepco.co.jp/fukushima_hq/compensation/images/jisseki03-j.pdf) “自主的避難等 \| 4,740億円” |
| `distress_needed` | 1,367,100,000,000 | JPY | [TEPCO, compensation needed (application of March 2026) and agreed](https://www.tepco.co.jp/fukushima_hq/images/261214_01_j.pdf) “精神的損害 \| 13,671億円” |
| `voluntary_needed` | 491,200,000,000 | JPY | [TEPCO, compensation needed (application of March 2026) and agreed](https://www.tepco.co.jp/fukushima_hq/images/261214_01_j.pdf) “自主的避難等 \| 4,912億円” |
| `years_shut_low` | 3 | years | **Our judgement.** Low case. |
| `years_shut` | 4 | years | **Our judgement.** 2011 to 2014, the years the study covers. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Decommissioning, to come | Future clean-up counts in full, not discounted. | The official totals are given in this way. | Discount it at 2 percent over 25 years. | −$8.42B |
| Decontamination, to come | The official total is the central case, not that of the research institute. | The institute includes final disposal of the soil, which has not been decided. | Use 20 trillion yen. | +$104B |
| Land, houses and goods | What TEPCO agreed to pay stands in for the value of the property. | Nobody has published a separate valuation. |  |  |
| Lost profit of firms and farms | Half is a loss to society. | Growers and firms elsewhere supplied part of the lost sales. |  |  |
| Power that reactors 1 to 4 would have made | Only these four reactors count. The fuel for the rest of the fleet is shown beside the loss. | The other reactors worked. Shutting them was a decision made after the accident. | Count the whole fleet. | +$209B |
| Payments for distress | Not part of the loss. | Payments for death, illness and distress are never counted, in any record. |  |  |
| the whole record | Spending is priced in 2016 yen and future costs in 2025 yen. | The yen fell. Converting TEPCO's yearly payments year by year gives the same dollars as the 2016 rate. |  |  |

## Lives and injuries

Deaths: 1 / 1232 / 2300 (low / central / high). low: the single radiation death the government later recognised is not sourced here, treat low as nominal; central: 1,232 evacuation deaths to March 2015 (Neidell et al); high: Fukushima prefecture disaster-related deaths 2,286, which include quake and tsunami evacuees. About 130 further radiation cancer deaths are projected. Mostly frail elderly evacuees, so 5 life-years per death (our assumption)

Serious injuries: not known (low / central / high). not sourced

Priced at 5 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Money already spent or agreed by 2026 is about $150B in 2025 prices, so the total exceeds $100B without any forecast. The rest is official estimates of future clean-up, which are not discounted; a 2 percent discount rate would lower the total by about $8B. The yen has fallen since the forecasts were made, which makes future costs look smaller in dollars. Payments for distress are shown beside the loss. Evacuation deaths exceed direct radiation deaths, so the response caused harm of its own.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Asahi Shimbun citing METI estimate](https://www.asahi.com/ajw/articles/17029278) | total_economic | JPY 23,400,000,000,000 (2023) | Government estimate: compensation, decommissioning, decontamination, interim storage |
| [Japan Center for Economic Research](https://www.jcer.or.jp/english/accident-cleanup-costs-rising-to-35-80-trillion-yen-in-40-years) | total_economic | JPY 35,000,000,000,000 to 80,000,000,000,000 (2019) | Three scenarios, 40 years; headline range 35-80 trillion (table total up to 81); differs from government mainly on contaminated water and soil disposal |
| [Sovacool/Wheatley/Sornette nuclear events data set (GitHub mirror)](https://raw.githubusercontent.com/Vatshayan/Nuclear-Power-Plant-Accident-/master/C_id_35_NuclearPowerAccidents2016%20(1).csv) | total_economic | USD 166,089,000,000 (2013) | CSV cost column in millions of 2013 USD; fatalities column 573. The authors add US$6M per fatality (inference checked on Chernobyl: 259,336 minus 4,056 x 6 = 235,000, the Belarus figure) |
| [Neidell, Uchida, Veronesi, NBER w26395 (citing METI 2015)](https://www.nber.org/system/files/working_papers/w26395/w26395.pdf) | policy_induced | JPY 3,100,000,000,000 (2012) | ANNUAL fossil fuel replacement cost 2011-2014 after national reactor shutdown; policy-induced, not accident loss |
| [Board of Audit of Japan](https://www.jbaudit.go.jp/report/new/all/pdf/fy07_09_01.pdf) | response_cleanup | JPY 2,247,700,000,000 (2016) | Decommissioning and contaminated water, spent in fiscal years 2012 to 2025. The same report gives 3.2131 trillion yen for decontamination and 0.5310 trillion for interim storage. |
| [TEPCO, compensation agreed by item](https://www.tepco.co.jp/fukushima_hq/compensation/images/jisseki03-j.pdf) | settlement_compensation | JPY 1,511,000,000,000 (2016) | Property lost or reduced in value, agreed by the end of October 2026. The same table gives 3.5429 trillion yen for firms and farms and 1.3455 trillion for distress. |
| [TEPCO, results for the year to March 2011](https://www4.tepco.co.jp/en/wp-content/uploads/hd05-02-03-001-001-110526-e.pdf) | direct_damage | JPY 207,000,000,000 (2011) | Special loss for scrapping reactors 1 to 4. Part of it may be dismantling cost. |
| [Japan Center for Economic Research, scenario with release to the sea](https://www.jcer.or.jp/jcer_download_log.php?file_post_id=49662&post_id=49661) | response_cleanup | JPY 11,000,000,000,000 (2019) | Decommissioning and contaminated water if treated water is released to the sea, as has happened since 2023. The 51 trillion of the first scenario assumes that tritium is removed. |
| [TEPCO, results for the year to March 2011](https://www.tepco.co.jp/en/corpinfo/ir/tool/presen/pdf/110520-e.pdf) | direct_damage | JPY 146,400,000,000 (2011) | Write-off of reactors 1 to 4 and their fuel. Sum of the two items worked out by us. |
