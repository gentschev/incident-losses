# Saigon Commercial Bank fraud (Truong My Lan)

`saigon-commercial-bank-2012` · fraud · started 2012 · confidence medium

A property developer secretly controlled a bank and took almost all its lending for her own companies.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $9.65B | $15.1B | $23.6B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $9.65B | $15.1B | $23.6B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Bank, principal less collateral: victim_financial_loss | 8,887.1 | 14,375.4 | 22,874.9 | 0 | calculated |
| 2 | Bond buyers not yet repaid: victim_financial_loss | 765.8 | 765.8 | 765.8 | 0 | calculated |
| 3 | Lawyers and administration: legal_admin | not measured | not measured | not measured | 1 |  |

### 1. Bank, principal less collateral

Bank. Central: principal the courts found embezzled from 2018 to 2022, 415.7 trillion dong less 111.6 trillion of collateral. High: all unpaid principal, no value for collateral. Low: the same less 295.9 trillion, the valuer's figure for 726 of 1,166 assets. Unpaid interest is left out.

| | Formula | Gives | Stored, VND of 2022 |
|---|---|---|---|
| low | `unpaid_principal - collateral_valuer` | 188,060,000,000,000 | 188,000,000,000,000 |
| central | `embezzled - collateral_court` | 304,096,000,000,000 | 304,100,000,000,000 |
| high | `unpaid_principal` | 484,000,000,000,000 | 483,900,000,000,000 |

To 2025 US dollars: divide by 2.327e+04 VND for a dollar, then multiply by 1.1001 (US consumer prices).

### 2. Bond buyers not yet repaid

Bond buyers. The court ordered 30.08 trillion dong for 43,108 people, and 13.92 trillion had been paid by the end of October 2026 (government news site).

| | Formula | Gives | Stored, VND of 2022 |
|---|---|---|---|
| low | `bonds_ordered - bonds_paid` | 16,160,000,000,000 | 16,200,000,000,000 |
| central | `bonds_ordered - bonds_paid` | 16,160,000,000,000 | 16,200,000,000,000 |
| high | `bonds_ordered - bonds_paid` | 16,160,000,000,000 | 16,200,000,000,000 |

To 2025 US dollars: divide by 2.327e+04 VND for a dollar, then multiply by 1.1001 (US consumer prices).

### 3. Lawyers and administration

The cost of courts, lawyers and liquidators was not looked up. The other large frauds have such a row, so this total is a little too low beside them.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `embezzled` | 415,666,000,000,000 | VND | [VietNamNet, on the appeal hearing](https://vietnamnet.vn/khac-phuc-duoc-hon-3-4-thiet-hai-ba-truong-my-lan-co-thoat-an-tu-2346274.html) “415.666 tỷ đồng là số tiền dư nợ gốc” Principal embezzled from 2018 to 2022, before collateral. |
| `collateral_court` | 111,570,000,000,000 | VND | [VietNamNet, on the appeal hearing](https://vietnamnet.vn/khac-phuc-duoc-hon-3-4-thiet-hai-ba-truong-my-lan-co-thoat-an-tu-2346274.html) “số tiền còn lại quy buộc bà Lan chiếm đoạt là 304.096 tỷ đồng” The quote gives what is left after collateral, 304.096 trillion. |
| `unpaid_principal` | 484,000,000,000,000 | VND | [Thanh Nien, April 2024](https://thanhnien.vn/vu-an-truong-my-lan-van-thinh-phat-tranh-cai-ve-thiet-hai-cua-scb-va-ai-chiu-trach-nhiem-boi-thuong-185240411001334223.htm) “gần 484.000 tỉ đồng dư nợ gốc, hơn 193.000 tỉ tiền lãi” Nearly 484 trillion. |
| `collateral_valuer` | 295,940,000,000,000 | VND | [VietNamNet, on the appeal hearing](https://vietnamnet.vn/khac-phuc-duoc-hon-3-4-thiet-hai-ba-truong-my-lan-co-thoat-an-tu-2346274.html) “295.940 tỷ đồng là giá trị định giá 726/1.166 mã tài” Valuer's figure for 726 of 1,166 assets. |
| `bonds_ordered` | 30,081,000,000,000 | VND | [Vietnam government news site](https://tphcm.chinhphu.vn/vu-an-truong-my-lan-thads-tphcm-da-chi-tra-hon-13921-ty-dong-cho-cac-bi-hai-101261103154619113.htm) “toàn bộ số tiền hơn 30.081 tỷ đồng cho các bị hại” Ordered by the court for 43,108 people. |
| `bonds_paid` | 13,921,000,000,000 | VND | [Vietnam government news site](https://tphcm.chinhphu.vn/vu-an-truong-my-lan-thads-tphcm-da-chi-tra-hon-13921-ty-dong-cho-cac-bi-hai-101261103154619113.htm) “đã chi trả cho các bị hại số tiền hơn 13.921 tỷ đồng” Paid by the end of October 2026. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Bank, principal less collateral | Unpaid interest of 193 trillion dong is left out. | It is not money that the bank handed over. The $27 billion headline includes it. |  |  |
| Bank, principal less collateral | The court's value of the collateral is taken off. | The courts used it to set the amount embezzled. | Take nothing off. *Disputed:* A reviewer would say that the collateral is a valuation and not money received. The difference is about $5.3 billion. | +$5.27B |
| Bank, principal less collateral | Only money embezzled from 2018 to 2022 is in the central amount. | That is what the courts found to be embezzled. Older loans were charged as a different offence. | Count all unpaid principal. | +$3.23B |
| Bond buyers not yet repaid | What had been paid by October 2026 is taken off. | It was paid from the wrongdoers' assets. |  |  |
| Bank, principal less collateral | Nothing counts as a loss to society. | The borrower gained what the bank lost. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). Zero by type of event: a loss of money with no accident or violence. Illness from stress was not researched.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The headline figures of $12.5 billion and $27 billion describe the same loans, first without and then with interest, and must not be added. The main doubt is the value of the seized property. A second trial covered bonds sold to about 43,000 people. A state newspaper wrongly calls the whole $27 billion embezzled.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Associated Press (embezzled)](https://apnews.com/article/vietnam-truong-my-lan-death-sentence-a51f557f092de27163b7c2baf1f803b4) | victim_financial_loss | USD 12,500,000,000 (2022) | Embezzlement and bribery found by the court. |
| [Associated Press (bank losses)](https://apnews.com/article/vietnam-truong-my-lan-death-sentence-a51f557f092de27163b7c2baf1f803b4) | victim_financial_loss | USD 27,000,000,000 (2022) | All her outstanding loans plus interest, before the value of collateral. |
| [VnExpress International](https://e.vnexpress.net/news/business/companies/lawyers-appeal-for-reconsideration-of-embezzlement-charge-against-truong-my-lan-4724628.html) | victim_financial_loss | VND 498,000,000,000,000 (2022) | Damage alleged by prosecutors, about $20 billion. The 677 trillion figure is the repayment claim with interest. |
| [VietNamNet (appeal hearing)](https://vietnamnet.vn/khac-phuc-duoc-hon-3-4-thiet-hai-ba-truong-my-lan-co-thoat-an-tu-2346274.html) | victim_financial_loss | VND 304,096,000,000,000 (2022) | Principal embezzled from 2018 to 2022, after 111.57 trillion of collateral. |
| [Thanh Nien (unpaid principal)](https://thanhnien.vn/vu-an-truong-my-lan-van-thinh-phat-tranh-cai-ve-thiet-hai-cua-scb-va-ai-chiu-trach-nhiem-boi-thuong-185240411001334223.htm) | other | VND 484,000,000,000,000 (2022) | All unpaid principal, before any value for collateral. Interest of 193 trillion is separate. |
| [Vietnam government news site (bond buyers)](https://tphcm.chinhphu.vn/vu-an-truong-my-lan-thads-tphcm-da-chi-tra-hon-13921-ty-dong-cho-cac-bi-hai-101261103154619113.htm) | settlement_compensation | VND 13,921,000,000,000 (2022) | Paid to bond buyers by the end of October 2026, out of 30,081 billion dong ordered. Entered at the price year of the bonds |
