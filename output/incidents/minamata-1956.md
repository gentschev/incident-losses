# Minamata mercury poisoning

`minamata-1956` · environmental · started 1956 · confidence low

A chemical plant discharged methylmercury for years, poisoning residents through seafood.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.39B | $3.27B | $5.93B |
| Loss to society | $1.34B | $3.19B | $5.8B |
| Loss to those harmed, lives and injuries priced | $1.88B | $4.45B | $10.3B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Medical care and nursing: health_care | 484.4 | 1,459.9 | 2,438.8 | 1 | calculated |
| 2 | Lost work of certified patients: output_loss | 359.1 | 897.7 | 2,244.2 | 1 | assumed |
| 3 | Dredging and landfill of the bay: environmental_damage | 415.1 | 653.2 | 653.2 | 1 | adopted |
| 4 | Lost catch of fishermen: business_interruption | 94.7 | 157.1 | 267.8 | 0.5 | adjusted |
| 5 | Lawyers and claims handling: legal_admin | 32.9 | 98.7 | 329.1 | 1 | calculated |
| 6 | Payments to certified patients: death_injury_compensation (beside the loss, not added) | 2,154.4 | 2,154.4 | 2,154.4 | 0 | adopted |
| 7 | Lump sums under the 2009 relief law: death_injury_compensation (beside the loss, not added) | 1,328.6 | 1,328.6 | 1,328.6 | 0 | adopted |

### 1. Medical care and nursing

Certified patients: a fifth of the 144B yen paid to them, about 29B, taken as medical care and nursing. Plus half of the public medical programmes for people with milder symptoms, about 116B yen in three prefectures. That total takes what Kumamoto paid for treatment in fiscal 2018 and 2023 (4.6B and 4.2B yen), scales it by the number of people under the relief law of 2009 (Kumamoto has 68 percent) and counts 14 years, with 18 earlier years for the 12,374 people of the settlement of 1995. Half, because the patients are old and would need part of this care anyway. The fifth and the half are assumed. Low leaves the programmes out, high counts them in full.

| | Formula | Gives | Stored, JPY of 2010 |
|---|---|---|---|
| low | `care_share * patients_paid` | 28,800,000,000 | 28,800,000,000 |
| central | `care_share * patients_paid + public_care_share * public_care` | 86,802,617,370 | 86,800,000,000 |
| high | `care_share * patients_paid + public_care` | 144,805,234,740 | 145,000,000,000 |

To 2025 US dollars: divide by 87.78 JPY for a dollar, then multiply by 1.4764 (US consumer prices).

### 2. Lost work of certified patients

Lost work of about 2,000 certified patients of working age at 1.5M yen a year over 20 years. All three numbers are assumed, so the range is wide. The company pays up to 169,000 yen a month as a living allowance.

| | Formula | Gives | Stored, JPY of 2001 |
|---|---|---|---|
| low | `work * range_allowance_low` | 24,000,000,000 | 24,000,000,000 |
| central | `work` | 60,000,000,000 | 60,000,000,000 |
| high | `work * range_allowance_high` | 150,000,000,000 | 150,000,000,000 |

To 2025 US dollars: divide by 121.5 JPY for a dollar, then multiply by 1.8182 (US consumer prices).

### 3. Dredging and landfill of the bay

Dredging and landfill of Minamata Bay from 1974 to 1990, 48B yen, the final cost (Ministry of the Environment). Low is the company's share.

| | Formula | Gives | Stored, JPY of 1983 |
|---|---|---|---|
| low | `dredging_company` | 30,500,000,000 | 30,500,000,000 |
| central | `dredging_total` | 48,000,000,000 | 48,000,000,000 |
| high | `dredging_total` | 48,000,000,000 | 48,000,000,000 |

To 2025 US dollars: divide by 237.5 JPY for a dollar, then multiply by 3.2324 (US consumer prices).

### 4. Lost catch of fishermen

Closed fishing grounds: the company paid fishermen 0.14B yen in fiscal 1959, 3.93B in 1973 and 1974 and 0.95B from 1992 to 1998. Raised with Japanese consumer prices that is 10.5B yen of 2001. The payment stands in for the lost catch.

| | Formula | Gives | Stored, JPY of 2001 |
|---|---|---|---|
| low | `fishing * range_estimate_low` | 6,329,539,506 | 6,330,000,000 |
| central | `fishing` | 10,549,232,510 | 10,500,000,000 |
| high | `fishing * range_estimate_high` | 17,933,695,267 | 17,900,000,000 |

To 2025 US dollars: divide by 121.5 JPY for a dollar, then multiply by 1.8182 (US consumer prices).

### 5. Lawyers and claims handling

3 percent (1 to 10) of about 220B yen of compensation.

| | Formula | Gives | Stored, JPY of 2001 |
|---|---|---|---|
| low | `legal_other_low * (patients_paid + relief_2009)` | 2,196,000,000 | 2,200,000,000 |
| central | `legal_other_central * (patients_paid + relief_2009)` | 6,588,000,000 | 6,600,000,000 |
| high | `legal_other_high * (patients_paid + relief_2009)` | 21,960,000,000 | 22,000,000,000 |

To 2025 US dollars: divide by 121.5 JPY for a dollar, then multiply by 1.8182 (US consumer prices).

### 6. Payments to certified patients

Paid by Chisso and Showa Denko to 2,955 certified patients by March 2001 (Ministry of the Environment).

| | Formula | Gives | Stored, JPY of 2001 |
|---|---|---|---|
| low | `patients_paid` | 144,000,000,000 | 144,000,000,000 |
| central | `patients_paid` | 144,000,000,000 | 144,000,000,000 |
| high | `patients_paid` | 144,000,000,000 | 144,000,000,000 |

To 2025 US dollars: divide by 121.5 JPY for a dollar, then multiply by 1.8182 (US consumer prices).

### 7. Lump sums under the 2009 relief law

Chisso's lump sums of 2.1M yen to 30,433 people under the 2009 relief law, with payments to groups (Chisso).

| | Formula | Gives | Stored, JPY of 2012 |
|---|---|---|---|
| low | `relief_2009` | 75,600,000,000 | 75,600,000,000 |
| central | `relief_2009` | 75,600,000,000 | 75,600,000,000 |
| high | `relief_2009` | 75,600,000,000 | 75,600,000,000 |

To 2025 US dollars: divide by 79.79 JPY for a dollar, then multiply by 1.4022 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `patients_paid` | 144,000,000,000 | JPY | [Ministry of the Environment of Japan 2002](https://www.env.go.jp/en/chemi/hs/minamata2002/summary.html) “144 billion yen” To 2,955 certified patients by March 2001, by Chisso and Showa Denko. A second page of the ministry says 144.1. |
| `care_share` | 0.2 | share | **Our judgement.** The part of the payments taken as medical care and nursing. Assumed; no split is on record. |
| `public_care_share` | 0.5 | share | **Our judgement.** The patients are old and would need part of this care anyway. |
| `working_patients` | 2,000 | people | **Our judgement.** Certified patients of working age, of 2,955. Assumed. |
| `income_year` | 1,500,000 | JPY of 2001 a year | **Our judgement.** Allowance. A modest yearly income at the prices of 2001. The company pays a living allowance of up to 169,000 yen a month, or 2.0M yen a year. Income per person in Kumamoto was about 2.4M yen a year in the 2000s and much lower in the 1950s and 1960s. |
| `work_years` | 20 | years | **Our judgement.** Assumed: from the first illness in the 1950s and 1960s to retirement, for people of all ages. |
| `dredging_company` | 30,500,000,000 | JPY | [Ministry of the Environment of Japan 2002](https://www.env.go.jp/en/chemi/hs/minamata2002/ch4.html) “of this total, the responsible company bore 30.5 billion yen” |
| `dredging_total` | 48,000,000,000 | JPY | [Ministry of the Environment of Japan 2002](https://www.env.go.jp/en/chemi/hs/minamata2002/ch4.html) “at a total cost 48 billion yen” Work from 1974 to 1990. |
| `fishermen_1959` | 140,000,000 | JPY at prices of the time | [Ministry of the Environment of Japan 2002](https://www.env.go.jp/en/chemi/hs/minamata2002/ch4.html) Paid by the company to fishermen in fiscal 1959. |
| `fishermen_1973` | 3,930,000,000 | JPY at prices of the time | [Ministry of the Environment of Japan 2002](https://www.env.go.jp/en/chemi/hs/minamata2002/ch4.html) Fiscal 1973 and 1974. |
| `fishermen_1992` | 950,000,000 | JPY at prices of the time | [Ministry of the Environment of Japan 2002](https://www.env.go.jp/en/chemi/hs/minamata2002/ch4.html) Fiscal 1992 to 1998. |
| `relief_2009` | 75,600,000,000 | JPY | [Chisso Corporation](https://www.chisso.co.jp/minamata/torikumi.html) “一時金対象者は、30,433名に上り、団体加算金と合せて約756億円の負担をいたしました” Lump sums to 30,433 people, with payments to groups. |
| `kumamoto_2018` | 4,595,168,000 | JPY a year | [Kumamoto prefecture, report on Minamata disease](https://www.pref.kumamoto.jp/uploaded/attachment/24293.pdf) Treatment paid in fiscal 2018 for people outside the certified group: 567.4M and 4,027.8M yen. |
| `kumamoto_2023` | 4,225,412,000 | JPY a year | [Kumamoto prefecture, report on Minamata disease](https://www.pref.kumamoto.jp/uploaded/life/214629_581070_misc.pdf) The same in fiscal 2023: 465.5M and 3,759.9M yen. |
| `holders_2018` | 41,213 | people | [Kumamoto prefecture, report on Minamata disease](https://www.pref.kumamoto.jp/uploaded/attachment/24293.pdf) 3,920 and 37,293 people. |
| `holders_2023` | 36,015 | people | [Kumamoto prefecture, report on Minamata disease](https://www.pref.kumamoto.jp/uploaded/life/214629_581070_misc.pdf) 2,990 and 33,025 people. |
| `relief_kumamoto` | 37,613 | people | [Ministry of the Environment of Japan, results under the relief law](https://www.env.go.jp/content/000161039.pdf) People given medical care under the law of 2009 in Kumamoto: 19,306 + 3,510 + 14,797. |
| `relief_all` | 55,144 | people | [Ministry of the Environment of Japan, results under the relief law](https://www.env.go.jp/content/000161039.pdf) The same in all three prefectures: 32,249 + 6,071 + 16,824. |
| `settled_1995` | 12,374 | people | [Research office of the Upper House of Japan 2011](https://www.sangiin.go.jp/japanese/annai/chousa/rippou_chousa/backnumber/2011pdf/20110308102.pdf) People given medical care after the settlement of 1995: 11,152 + 1,222. |
| `years_late` | 14 | years | **Our judgement.** Fiscal 2011 to 2024, after the law of 2009. The payment of 2018 and 2023 is taken for every year. |
| `years_early` | 18 | years | **Our judgement.** Fiscal 1993 to 2010, for the smaller earlier group. |
| `public_care` | 116,005,234,740 | JPY | `mean(kumamoto_2018, kumamoto_2023) * relief_all / relief_kumamoto * years_late + settled_1995 * mean(kumamoto_2018 / holders_2018, kumamoto_2023 / holders_2023) * years_early` Public medical programmes in three prefectures. |
| `prices_1959` | 17.4 | index | [Consumer price index of Japan, Charting the Globe](https://chartingtheglobe.com/region/japan/economy/inflation-index?indicator=consumer-price-index&visual=table) |
| `prices_1973` | 38.6 | index | [Consumer price index of Japan, Charting the Globe](https://chartingtheglobe.com/region/japan/economy/inflation-index?indicator=consumer-price-index&visual=table) |
| `prices_1974` | 47.5 | index | [Consumer price index of Japan, Charting the Globe](https://chartingtheglobe.com/region/japan/economy/inflation-index?indicator=consumer-price-index&visual=table) |
| `prices_1992` | 94.2 | index | [Consumer price index of Japan, Charting the Globe](https://chartingtheglobe.com/region/japan/economy/inflation-index?indicator=consumer-price-index&visual=table) |
| `prices_1998` | 98.3 | index | [Consumer price index of Japan, Charting the Globe](https://chartingtheglobe.com/region/japan/economy/inflation-index?indicator=consumer-price-index&visual=table) |
| `prices_2001` | 96.6 | index | [Consumer price index of Japan, Charting the Globe](https://chartingtheglobe.com/region/japan/economy/inflation-index?indicator=consumer-price-index&visual=table) |
| `fishing` | 10,549,232,510 | JPY of 2001 | `fishermen_1959 * prices_2001 / prices_1959 + fishermen_1973 * prices_2001 / mean(prices_1973, prices_1974) + fishermen_1992 * prices_2001 / mean(prices_1992, prices_1998)` The payments at the prices of 2001. |
| `work` | 60,000,000,000 | JPY of 2001 | `working_patients * income_year * work_years`  |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Medical care and nursing | A fifth of the payments to certified patients is taken as medical care and nursing. | The payments also cover distress and income. No split is on record; the fifth is assumed. | Take a third. | +$323M |
| Medical care and nursing | Half of the public medical programmes counts. | The patients are old and would need part of this care anyway. | Count all of it. | +$976M |
| Lost catch of fishermen | Payments to fishermen stand in for the lost catch, and half is a loss to society. | The value of the lost catch was not found. | Use the payments without raising them for prices. | −$82.7M |
| the whole record | The ministry's total of 378.9B yen is not used. | No reason on record. |  |  |
| Payments to certified patients | The total of March 2001 is used. | No reason on record. It covers both companies. Chisso alone reports 168.9B yen to 2,284 people by March 2023, which was not used. | Use the later total of Chisso. | not worked out |

## Lives and injuries

Deaths: not known (low / central / high). not sourced

Serious injuries: 2955 / 2955 / 2955 (low / central / high). certified patients

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Commonly cited lesson: 12.6bn yen a year of damage against 0.1bn yen of prevention cost. Payments to patients are shown beside the loss; medical care and lost work are our estimates.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Japan Ministry of the Environment](https://www.env.go.jp/en/chemi/hs/minamata2002/summary.html) | settlement_compensation | JPY 144,000,000,000 (2001) | Paid to certified patients |
| [Japan Ministry of the Environment](https://www.env.go.jp/en/focus/docs/files/20100824-47.pdf) | total_economic | JPY 378,900,000,000 (2010) | Total damages as stated |
| [Chisso Corporation](https://www.chisso.co.jp/minamata/torikumi.html) | settlement_compensation | JPY 75,600,000,000 (2012) | Lump sums to 30,433 people under the 2009 relief law. |
| [Kumamoto Prefecture, results for fiscal 2023](https://www.pref.kumamoto.jp/uploaded/life/214629_581070_misc.pdf) | health | JPY 6,567,000,000 (2023) | One year of public medical support for 33,025 holders of the victims' card; 3.76B yen is treatment, the rest allowances. |
