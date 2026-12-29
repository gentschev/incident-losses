# Lac-Mégantic oil train derailment

`lac-megantic-2013` · transport · started 2013-07-06 · confidence low

Unattended oil train ran away and destroyed the town centre.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $348M | $478M | $742M |
| Loss to society | $336M | $458M | $709M |
| Loss to those harmed, lives and injuries priced | $446M | $715M | $1.41B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Clean-up and recovery: response_cleanup | 246.2 | 283.1 | 443.2 | 1 | adjusted |
| 2 | Buildings, rail cars and oil: property_damage | 73.9 | 141.6 | 184.6 | 1 | calculated |
| 3 | Lost trade: business_interruption | 22.9 | 38.3 | 65.0 | 0.5 | calculated |
| 4 | Payments for death and distress: death_injury_compensation (beside the loss, not added) | 121.1 | 174.2 | 217.7 | 0 | adopted |
| 5 | Lawyers and administration: legal_admin | 4.7 | 14.7 | 48.9 | 1 | calculated |

### 1. Clean-up and recovery

Quebec's final bill of C$280M (Journal de Quebec, 2019) less C$50M spent by Municipal Affairs, taken here as the buy-out of contaminated buildings and counted as property. Low is Transport Canada's figure of more than C$200M. High is Quebec's C$409M claim less the same C$50M.

| | Formula | Gives | Stored, CAD of 2014 |
|---|---|---|---|
| low | `transport_canada_cleanup` | 200,000,000 | 200,000,000 |
| central | `quebec_bill - buyout_in_bill` | 230,000,000 | 230,000,000 |
| high | `quebec_claim - buyout_in_bill` | 359,000,000 | 360,000,000 |

To 2025 US dollars: divide by 1.105 CAD for a dollar, then multiply by 1.3599 (US consumer prices).

### 2. Buildings, rail cars and oil

C$50M of insurers' claims (Intact 25, Promutuel 18, Desjardins 7) plus C$50M for buying contaminated buildings that were then demolished, plus about C$15M for 63 tank cars, oil and uninsured property (judgement). Low is insured claims plus C$10M. High uses the C$60M grant and C$40M uninsured.

| | Formula | Gives | Stored, CAD of 2014 |
|---|---|---|---|
| low | `intact + promutuel + desjardins + low_extra` | 60,000,000 | 60,000,000 |
| central | `intact + promutuel + desjardins + buyout_in_bill + cars_oil_uninsured` | 115,000,000 | 115,000,000 |
| high | `intact + promutuel + desjardins + building_grant + uninsured_high` | 150,000,000 | 150,000,000 |

To 2025 US dollars: divide by 1.105 CAD for a dollar, then multiply by 1.3599 (US consumer prices).

### 3. Lost trade

The settlement plan gives property and economic claims 9.0% of about C$460M, or C$41M. About three quarters is taken as lost trade, for 115 businesses and a rail line cut until December 2013. Low and high are the standard range for an estimate (0.6 and 1.7 times). Shops outside the closed centre took part of the trade, so the share is 0.5.

| | Formula | Gives | Stored, CAD of 2014 |
|---|---|---|---|
| low | `(trade_part * plan_share * settlement_fund_round) * range_estimate_low` | 18,630,000 | 18,600,000 |
| central | `trade_part * plan_share * settlement_fund_round` | 31,050,000 | 31,100,000 |
| high | `(trade_part * plan_share * settlement_fund_round) * range_estimate_high` | 52,785,000 | 52,800,000 |

To 2025 US dollars: divide by 1.105 CAD for a dollar, then multiply by 1.3599 (US consumer prices).

### 4. Payments for death and distress

C$114M for wrongful deaths plus about C$50M for moral damages, both from the C$460M settlement fund. The rest of the fund went to governments, insurers, property and economic claims. Low is the wrongful death part alone. High adds a quarter, the standard for reported amounts.

| | Formula | Gives | Stored, CAD of 2015 |
|---|---|---|---|
| low | `wrongful_death` | 114,000,000 | 114,000,000 |
| central | `wrongful_death + moral_damages` | 164,000,000 | 164,000,000 |
| high | `(wrongful_death + moral_damages) * range_reported_high` | 205,000,000 | 205,000,000 |

To 2025 US dollars: divide by 1.279 CAD for a dollar, then multiply by 1.3583 (US consumer prices).

### 5. Lawyers and administration

Lawyers and administration: 3 percent (1 to 10) of the settlement fund of about C$460 million, the rate for settlements outside US injury suits.

| | Formula | Gives | Stored, CAD of 2015 |
|---|---|---|---|
| low | `settlement_fund * legal_other_low` | 4,460,000 | 4,460,000 |
| central | `settlement_fund_round * legal_other_central` | 13,800,000 | 13,800,000 |
| high | `settlement_fund_round * legal_other_high` | 46,000,000 | 46,000,000 |

To 2025 US dollars: divide by 1.279 CAD for a dollar, then multiply by 1.3583 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `transport_canada_cleanup` | 200,000,000 | CAD | [Transport Canada, 2014](https://tc.canada.ca/sites/default/files/migrated/transportation_in_canada_2013_eng_access.pdf) “Clean-up and decontamination costs are currently estimated at more than $200 million.” Cleanup over C$200M. |
| `quebec_bill` | 280,000,000 | CAD | [Journal de Quebec, 2019](https://www.journaldequebec.com/2019/05/31/le-drame-a-coute-280m) “la facture pour la décontamination et le rétablissement atteint 280 M$” Spending by 21 ministries, 2013-2019. Includes C$50M by Municipal Affairs and C$86M by Public Security. |
| `buyout_in_bill` | 50,000,000 | CAD | [Journal de Quebec, Municipal Affairs spending](https://www.journaldequebec.com/2019/05/31/le-drame-a-coute-280m) Taken by us to be the buy-out of contaminated buildings. |
| `quebec_claim` | 409,000,000 | CAD | [Le Devoir, 2015](https://www.ledevoir.com/actualites/societe/456469/quebec-poursuit-le-canadien-pacifique-pour-409-millions) “Québec poursuit le Canadien Pacifique pour 409 millions” Quebec's claim against Canadian Pacific; amount as stated in the headline. |
| `intact` | 25,000,000 | CAD | [Insurer claims, via Wikipedia](https://en.wikipedia.org/wiki/Lac-M%C3%A9gantic_rail_disaster) “$25 million for Intact Financial, $18 million for Promutuel and $7 million for Desjardins Group” Intact. |
| `promutuel` | 18,000,000 | CAD | [Insurer claims, via Wikipedia](https://en.wikipedia.org/wiki/Lac-M%C3%A9gantic_rail_disaster) “$25 million for Intact Financial, $18 million for Promutuel and $7 million for Desjardins Group” Promutuel. |
| `desjardins` | 7,000,000 | CAD | [Insurer claims, via Wikipedia](https://en.wikipedia.org/wiki/Lac-M%C3%A9gantic_rail_disaster) “$25 million for Intact Financial, $18 million for Promutuel and $7 million for Desjardins Group” Desjardins. |
| `low_extra` | 10,000,000 | CAD | **Our judgement.** Low is insured claims plus C$10M. |
| `cars_oil_uninsured` | 15,000,000 | CAD | **Our judgement.** Judgement: 63 tank cars, oil and uninsured property. |
| `building_grant` | 60,000,000 | CAD | [Norois (journal),](https://journals.openedition.org/norois/7201) “une subvention de 60 millions $CAN” Provincial grant to buy contaminated buildings. |
| `uninsured_high` | 40,000,000 | CAD | **Our judgement.** High case uninsured amount. |
| `wrongful_death` | 114,000,000 | CAD | [Canadian Underwriter, 2015](https://canadianunderwriter.ca/news/claims/460-million-settlement-for-victims-of-lac-mgantic-disaster-fully-funded) “About $114 million will be transferred this week to a trust for the holders of wrongful death claims” Wrongful death part of the C$460M fund. |
| `moral_damages` | 50,000,000 | CAD | [CBC, 2016](https://www.cbc.ca/news/canada/montreal/lac-mégantic-settlement-fund-payment-contested-1.3530578) “about $50 million has been set aside for moral damages” Moral damages part of the fund. |
| `settlement_fund` | 446,000,000 | CAD | [Bankruptcy trustee plan memo, 2015](http://bankrupt.com/misc/Montreal_M_1684_Plan_Memo.pdf) “The Settlement Funds constitute, as of the date hereof, approximately CAD$446 million.” Settlement fund. |
| `settlement_fund_round` | 460,000,000 | CAD | **Our judgement.** The fund of about C$460M, as announced. |
| `plan_share` | 0.09 | share | Settlement plan of the bankruptcy trustee, as given in the basis (no link kept) Part of the fund for property and economic claims. No page kept. |
| `trade_part` | 0.75 | share | **Our judgement.** Three quarters of that is taken as lost trade, for 115 businesses and a rail line cut until December 2013. The rest is property. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Clean-up and recovery | Municipal Affairs spending of C$50M is moved from clean-up to property. | It is taken to be the buy-out of contaminated buildings. |  |  |
| Lost trade | Half is a loss to society. | Shops outside the closed centre took part of the trade. |  |  |

## Lives and injuries

Deaths: 47 / 47 / 47 (low / central / high). Canadian records

Serious injuries: not known (low / central / high). Not known. Almost everyone in the fire zone died; no count of people in hospital was found.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Some figures here are snippet-level.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Transport Canada](https://tc.canada.ca/sites/default/files/migrated/transportation_in_canada_2013_eng_access.pdf) | response_cleanup | CAD 200,000,000 (2014) | Cleanup over C$200M. |
| [Bankruptcy trustee plan memo](http://bankrupt.com/misc/Montreal_M_1684_Plan_Memo.pdf) | settlement_compensation | CAD 446,000,000 (2015) | Settlement fund. |
| [Journal de Quebec](https://www.journaldequebec.com/2019/05/31/le-drame-a-coute-280m) | response_cleanup | CAD 280,000,000 (2019) | Spending by 21 ministries, 2013-2019. Includes C$50M by Municipal Affairs and C$86M by Public Security. |
| [Le Devoir](https://www.ledevoir.com/actualites/societe/456469/quebec-poursuit-le-canadien-pacifique-pour-409-millions) | response_cleanup | CAD 409,000,000 (2015) | Quebec's claim against Canadian Pacific; amount as stated in the headline. |
| [Wikipedia](https://en.wikipedia.org/wiki/Lac-M%C3%A9gantic_rail_disaster) | insured | CAD 50,000,000 (2013) | Sum of three local insurers' claims. |
| [Norois (journal)](https://journals.openedition.org/norois/7201) | direct_damage | CAD 60,000,000 (2014) | Provincial grant to buy contaminated buildings. |
| [Canadian Underwriter](https://canadianunderwriter.ca/news/claims/460-million-settlement-for-victims-of-lac-mgantic-disaster-fully-funded) | settlement_compensation | CAD 114,000,000 (2015) | Wrongful death part of the C$460M fund. |
| [CBC](https://www.cbc.ca/news/canada/montreal/lac-mégantic-settlement-fund-payment-contested-1.3530578) | settlement_compensation | CAD 50,000,000 (2015) | Moral damages part of the fund. |
| [Plan of arrangement, Richter (monitor)](https://www.richter.ca/wp-content/uploads/Insolvency-Cases/fr/M/Montreal-Maine-and-Atlantic-Canada-Co/CCAA-Proceedings---Montreal-Maine-and-Atlantic-Canada-Co/Plan-of-compromise-and-arrangement/03-Plan-arrangement.pdf) | settlement_compensation | CAD 41,400,000 (2015) | Property and economic claims; amount derived by us as 9.0% of C$460M. |
