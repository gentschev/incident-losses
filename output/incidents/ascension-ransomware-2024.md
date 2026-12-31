# Ascension hospitals ransomware

`ascension-ransomware-2024` · cyber · started 2024-05-08 · confidence medium

Ransomware locked electronic records at one of the largest US hospital chains for about five weeks. Patient volumes fell 8 to 12 percent.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $390M | $1.33B | $1.43B |
| Loss to society | $195M | $244M | $292M |
| Loss to those harmed, lives and injuries priced | $390M | $1.33B | $1.43B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost patient revenue: business_interruption | 390.0 | 487.5 | 585.0 | 0.5 | calculated |
| 2 | Care given but not billed or paid: victim_financial_loss | 0.0 | 846.7 | 846.7 | 0 | calculated |

### 1. Lost patient revenue

Patient volumes fell 8 to 12 percent in May and June 2024. Two months of revenue are about $4.8 billion, so $380 million to $570 million of revenue was lost while costs stayed almost fixed (operating expenses grew 0.4 percent in the year against 0.5 percent before the attack, Ascension results, September 2024). Some patients went to other hospitals or came later, so the share is 0.5.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `annual_revenue * two_twelfths * fall_low` | 381,333,333 | 380,000,000 |
| central | `annual_revenue * two_twelfths * mean(fall_low, fall_high)` | 476,666,667 | 475,000,000 |
| high | `annual_revenue * two_twelfths * fall_high` | 572,000,000 | 570,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

### 2. Care given but not billed or paid

Care given but not billed or paid. STAT's reading of the accounts puts the whole effect on the operating result at $1.3 billion; the lost volume above explains $475 million and the rest is $825 million. Insurers and patients kept that money. Low assumes it was billed later. Repair costs are inside the operating result and are not added.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `0` | 0 | 0 |
| central | `stat_total - annual_revenue * two_twelfths * mean(fall_low, fall_high)` | 823,333,333 | 825,000,000 |
| high | `stat_total - annual_revenue * two_twelfths * mean(fall_low, fall_high)` | 823,333,333 | 825,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `annual_revenue` | 28,600,000,000 | USD | [Fierce Healthcare on Ascension fiscal 2024](https://www.fiercehealthcare.com/ai-and-machine-learning/ascensions-spring-ransomware-attack-sidelines-fy24s-financial-recovery) “full-year year-to-year revenues were a bit closer at $28.3 billion and $28.6 billion” Found after the estimate. The basis says only that two months of revenue are about $4.8 billion. |
| `two_twelfths` | 0.166667 | share of a year | **Our judgement.** May and June 2024. |
| `fall_low` | 0.08 | share | [Ascension management discussion, fiscal 2024](https://about.ascension.org/-/media/project/ascension/about/section-about/financials/2024/ascension-management-discussion-and-analysis-q4-fy24.pdf) “May and June same facility volumes averaged approximately 8-12% lower” |
| `fall_high` | 0.12 | share | [Ascension management discussion, fiscal 2024](https://about.ascension.org/-/media/project/ascension/about/section-about/financials/2024/ascension-management-discussion-and-analysis-q4-fy24.pdf) “May and June same facility volumes averaged approximately 8-12% lower” |
| `stat_total` | 1,300,000,000 | USD | [STAT analysis of Ascension accounts, via KFF Health News](https://kffhealthnews.org/morning-breakout/ascension-suffered-1-3-billion-hit-from-cyberattack-analysis-finds/) “cost the nonprofit hospital system roughly $1.3 billion” STAT reading of the whole effect on the operating result. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost patient revenue | All lost revenue counts as lost profit. | Costs stayed almost fixed: operating expenses grew 0.4 percent in the year against 0.5 percent before the attack. |  |  |
| Lost patient revenue | Half is a loss to society. | Some patients went to other hospitals or came later. |  |  |
| Care given but not billed or paid | STAT's $1.3 billion is taken as the total, and what lost volume does not explain is treated as unbilled care. | Ascension states no figure. Its revenue growth of 5.2 percent before the attack and 0.7 percent for the year supports the reading. | Count only the lost volume. *Disputed:* A reviewer would say this record is not independent of the published figure, because it splits that figure in two. | −$845M |
| Care given but not billed or paid | It is money moved, with no loss to society. | Insurers and patients kept it. | Assume it was billed later, as in the low case. | −$845M |
| the whole record | Repair costs are not added. | They are inside the operating result. |  |  |
| the whole record | Harm to patients is left out. | It is not measured. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Ascension never published a figure for the attack itself. The $1.3 billion is STAT's reading of the accounts; revenue growth of 5.2 percent before the attack and 0.7 percent for the full year supports it. The total is close to $1 billion in the sense that without the unbilled care it would be about half. Harm to patients is not measured.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [STAT analysis of Ascension accounts, via KFF Health News](https://kffhealthnews.org/morning-breakout/ascension-suffered-1-3-billion-hit-from-cyberattack-analysis-finds/) | total_economic | USD 1,300,000,000 (2024) | Compares results before and after the attack. We can reproduce it: the recurring operating loss went from $79 million for ten months to $1,408 million for twelve. It includes unbilled or unpaid care, so part of it is a gain for insurers. |
| [Ascension, fourth quarter fiscal 2024 results](https://about.ascension.org/news/2024/09/ascension-releases-q4-fy24-financial-results) | other | USD 1,100,000,000 (2024) | Net loss for the whole year from all causes. The same release gives revenue growth of 5.2 percent for the ten months before the attack and 0.7 percent for the full year, which fits a two-month effect of about $1.3 billion. Ascension states no figure for the attack. |
