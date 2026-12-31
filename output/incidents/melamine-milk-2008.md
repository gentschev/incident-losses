# Melamine-tainted milk, China

`melamine-milk-2008` · product_health · started 2007-12 · confidence low

Milk was laced with an industrial chemical to fake protein content; about 300,000 infants were poisoned and imports of Chinese dairy were banned worldwide.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.07B | $1.82B | $3.46B |
| Loss to society | $629M | $1.14B | $2.32B |
| Loss to those harmed, lives and injuries priced | $9.77B | $23B | $84B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Treatment and checks of children: health_care | 185.7 | 464.8 | 1,159.9 | 1 | calculated |
| 2 | Lost profit of dairies and farmers: business_interruption | 882.3 | 1,345.0 | 2,281.0 | 0.5 | calculated |
| 3 | Lawyers and administration: legal_admin | 2.4 | 7.1 | 23.9 | 1 | calculated |
| 4 | Payments to families: death_injury_compensation (beside the loss, not added) | 238.9 | 238.9 | 238.9 | 0 | adopted |

### 1. Treatment and checks of children

53,000 hospital stays at about 15,000 yuan, 241,000 other sick children at about 1,500 yuan, and free checks of 20 million children at about 50 yuan. The state paid. Unit costs are assumed; no total was found. Low and high are the standard range for our own assumptions (0.4 and 2.5 times).

| | Formula | Gives | Stored, CNY of 2008 |
|---|---|---|---|
| low | `(stays * cost_stay + other_sick * cost_other + children_checked * cost_check) * range_allowance_low` | 862,600,000 | 863,000,000 |
| central | `stays * cost_stay + other_sick * cost_other + children_checked * cost_check` | 2,156,500,000 | 2,160,000,000 |
| high | `(stays * cost_stay + other_sick * cost_other + children_checked * cost_check) * range_allowance_high` | 5,391,250,000 | 5,390,000,000 |

To 2025 US dollars: divide by 6.949 CNY for a dollar, then multiply by 1.4953 (US consumer prices).

### 2. Lost profit of dairies and farmers

Mengniu's profit before interest and depreciation fell by 2.1B yuan in 2008 (from 1,667M to minus 462M); Yili lost 1.69B and Bright Dairy 0.29B (China Daily). Destroyed stock is inside. These three are the low value. Central adds Sanlu, which went bankrupt: Fonterra wrote off $114M for its 43 percent, so the whole firm was worth about 1.8B yuan. It also adds the 300M yuan that the state set aside for farmers who poured milk away. High is the standard range for estimates (1.7 times); it stays below the 20B yuan of lost sales that the industry claimed. Eighteen smaller makers are not counted, because no figures were found. Foreign brands took part of the market.

| | Formula | Gives | Stored, CNY of 2008 |
|---|---|---|---|
| low | `ebitda_2007 - ebitda_2008 + loss_yili + loss_bright` | 4,105,000,000 | 4,100,000,000 |
| central | `ebitda_2007 - ebitda_2008 + loss_yili + loss_bright + fonterra_written_off / fonterra_share * fx("CNY", 2008) + farmers_aid` | 6,247,201,558 | 6,250,000,000 |
| high | `(ebitda_2007 - ebitda_2008 + loss_yili + loss_bright + fonterra_written_off / fonterra_share * fx("CNY", 2008) + farmers_aid) * range_estimate_high` | 10,620,242,649 | 10,600,000,000 |

To 2025 US dollars: divide by 6.949 CNY for a dollar, then multiply by 1.4953 (US consumer prices).

### 3. Lawyers and administration

3 percent (1 to 10) of the compensation.

| | Formula | Gives | Stored, CNY of 2008 |
|---|---|---|---|
| low | `(paid_families + medical_fund) * legal_other_low` | 11,100,000 | 11,000,000 |
| central | `(paid_families + medical_fund) * legal_other_central` | 33,300,000 | 33,000,000 |
| high | `(paid_families + medical_fund) * legal_other_high` | 111,000,000 | 111,000,000 |

To 2025 US dollars: divide by 6.949 CNY for a dollar, then multiply by 1.4953 (US consumer prices).

### 4. Payments to families

910M yuan paid to families and a medical fund of 200M yuan, by 22 dairies.

| | Formula | Gives | Stored, CNY of 2008 |
|---|---|---|---|
| low | `paid_families + medical_fund` | 1,110,000,000 | 1,110,000,000 |
| central | `paid_families + medical_fund` | 1,110,000,000 | 1,110,000,000 |
| high | `paid_families + medical_fund` | 1,110,000,000 | 1,110,000,000 |

To 2025 US dollars: divide by 6.949 CNY for a dollar, then multiply by 1.4953 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `stays` | 53,000 | children in hospital | [The Lancet, 2009](https://www.thelancet.com/journals/lancet/article/PIIS0140-6736(09)60114-8/abstract) Almost 53,000. |
| `cost_stay` | 15,000 | CNY of 2008 | **Our judgement.** Assumed. No total was found. |
| `other_sick` | 241,000 | children | **Our judgement.** 294,000 sick children (Ministry of Health, http://www.china.org.cn/business/2008-12/30/content_17029998.htm) less the 53,000 in hospital. |
| `cost_other` | 1,500 | CNY of 2008 | **Our judgement.** Assumed. No total was found. |
| `ebitda_2007` | 1,667,300,000 | CNY | [China Mengniu Dairy, results for 2008](https://www.hkexnews.hk/listedco/listconews/sehk/2009/0429/ltn200904291603.pdf) “LBITDA for 2008 was RMB461.7 million (2007 EBITDA: RMB1,667.3 million)” Profit before interest, tax and depreciation. |
| `ebitda_2008` | -461,700,000 | CNY | [China Mengniu Dairy, results for 2008](https://www.hkexnews.hk/listedco/listconews/sehk/2009/0429/ltn200904291603.pdf) A loss. |
| `loss_yili` | 1,690,000,000 | CNY | [China Daily, June 2009](https://www.chinadaily.com.cn/bizchina/2009-06/15/content_8283182.htm) “Yili incurred losses of 1.69 billion yuan; Bright Dairy lost 286 million yuan” Loss for the year 2008, not the fall from 2007. |
| `loss_bright` | 286,000,000 | CNY | [China Daily, June 2009](https://www.chinadaily.com.cn/bizchina/2009-06/15/content_8283182.htm) Loss for the year 2008. |
| `paid_families` | 910,000,000 | CNY | [China Daily, May 2012](http://www.chinadaily.com.cn/china/2012-05/17/content_15314388.htm) Paid by 22 dairies. |
| `medical_fund` | 200,000,000 | CNY | [China Daily, May 2012](http://www.chinadaily.com.cn/china/2012-05/17/content_15314388.htm) “These companies altogether allocated 1.11 billion yuan” |
| `children_checked` | 20,000,000 | children | [Case study of the melamine milk scandal, 2008](https://scubanuke.github.io/publications/cikr/edition-2/DBA-FA-RE-3_Melamine_Adulteration_of_Milk_in_China_v0_2_Public_Edition.pdf) “more than 20 million children were examined free of charge within three months” A secondary source that cites a scientific paper. |
| `cost_check` | 50 | CNY of 2008 | **Our judgement.** Assumed: a visit with an ultrasound of the kidneys or a urine test at a public hospital. |
| `fonterra_written_off` | 114,000,000 | USD of 2008 | [France 24 (Reuters), December 2008](https://www.france24.com/en/20081225-tainted-milk-scandal-gives-sanlu-financial-headache-) “completely written off its NZ$201 million ($114 million) investment in Sanlu” |
| `fonterra_share` | 0.43 | share of Sanlu | [France 24 (Reuters), December 2008](https://www.france24.com/en/20081225-tainted-milk-scandal-gives-sanlu-financial-headache-) “in which Fonterra has a 43 percent shareholding” |
| `farmers_aid` | 300,000,000 | CNY | [Mo and co-authors, dairy farms near Beijing](https://ccap.pku.edu.cn/docs/20171229202002358806.pdf) “up to 300 million yuan was launched by the Ministry of Finance to compensate dairy farmers” For milk that was poured away. Stands for the loss of the farmers. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost profit of dairies and farmers | Sanlu counts at the value that its part owner wrote off, and farmers at the state's aid. | Both are published. Nothing was found for the eighteen smaller makers, so they are left out. | Only the three listed companies. | −$461M |
| Lost profit of dairies and farmers | For Mengniu the fall in profit counts, for Yili and Bright Dairy the loss of the year. | No reason on record. | The fall in profit for all three. The profit of the other two in 2007 is not on record. | not worked out |
| Treatment and checks of children | 15,000 yuan for a hospital stay, 1,500 for other sick children and 50 for a check. | The state paid and no total was found. | A cost from Chinese hospital statistics. | not worked out |
| Lost profit of dairies and farmers | The lasting switch of parents to foreign formula is not a loss to society. | It moves sales from one maker to another. |  |  |

## Lives and injuries

Deaths: 6 / 6 / 6 (low / central / high). Ministry of Health.

Serious injuries: 52000 / 53000 / 54000 (low / central / high). Almost 53,000 hospital admissions of 296,000 affected (Lancet).

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

In dollars, about $2B, and about half of that to society. Chinese parents' lasting switch to foreign formula is a transfer between producers.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [China Daily, compensation by 22 dairies](http://www.chinadaily.com.cn/china/2012-05/17/content_15314388.htm) | settlement_compensation | CNY 1,110,000,000 (2008) | 910M yuan paid to families and a 200M yuan medical fund. Most families got 2,000 yuan ($292). |
| [China Mengniu Dairy, annual report 2008](https://www.hkexnews.hk/listedco/listconews/sehk/2009/0429/ltn200904291603.pdf) | business_interruption | CNY 948,600,000 (2008) | Net loss for 2008 after a profit of 935.8M yuan in 2007. Stock written off 655M. |
