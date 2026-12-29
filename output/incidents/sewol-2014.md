# Sewol ferry sinking

`sewol-2014` · transport · started 2014-04-16 · confidence low

Overloaded, altered ferry capsized; passengers told to stay put.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $361M | $547M | $2.49B |
| Loss to society | $361M | $547M | $2.49B |
| Loss to those harmed, lives and injuries priced | $994M | $2.08B | $6.8B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Ferry and cargo: property_damage | 17.5 | 29.2 | 49.6 | 1 | adjusted |
| 2 | Search, salvage and handling: response_cleanup | 320.7 | 373.5 | 475.6 | 1 | adjusted |
| 3 | Lost output and fishing: output_loss | 20.7 | 136.9 | 1,918.1 | 1 | assumed |
| 4 | Payments to families: death_injury_compensation (beside the loss, not added) | 171.7 | 255.8 | 433.6 | 0 | adopted |
| 5 | Lawyers and administration: legal_admin | 1.7 | 7.7 | 43.4 | 1 | calculated |

### 1. Ferry and cargo

Hull and machinery insured for up to 11.3bn won plus 13.0bn won of cargo and oil damage in the ministry's estimate. The insured value stands for market value; the ship was 20 years old and bought used. Low and high are the standard range for an estimate (0.6 and 1.7 times).

| | Formula | Gives | Stored, KRW of 2015 |
|---|---|---|---|
| low | `(hull_insured + cargo_oil) * range_estimate_low` | 14,580,000,000 | 14,600,000,000 |
| central | `hull_insured + cargo_oil` | 24,300,000,000 | 24,300,000,000 |
| high | `(hull_insured + cargo_oil) * range_estimate_high` | 41,310,000,000 | 41,300,000,000 |

To 2025 US dollars: divide by 1,131 KRW for a dollar, then multiply by 1.3583 (US consumer prices).

### 2. Search, salvage and handling

Ministry estimate of April 2015: salvage 121.0bn, search and rescue 123.9bn, other handling 44.1bn, local government 20.9bn, support for Jindo fishers 1.1bn. Low leaves out the other handling, whose content is not described. High takes 1.7 times the salvage cost, the standard for an estimate; the ministry said that it could change greatly.

| | Formula | Gives | Stored, KRW of 2015 |
|---|---|---|---|
| low | `salvage + search_rescue + local_government + jindo_fishers` | 266,900,000,000 | 267,000,000,000 |
| central | `salvage + search_rescue + other_handling + local_government + jindo_fishers` | 311,000,000,000 | 311,000,000,000 |
| high | `salvage * range_estimate_high + search_rescue + other_handling + local_government + jindo_fishers` | 395,700,000,000 | 396,000,000,000 |

To 2025 US dollars: divide by 1,131 KRW for a dollar, then multiply by 1.3583 (US consumer prices).

### 3. Lost output and fishing

Judgement: card sales fell 0.12tn won in the first week; six such weeks are 720bn, of which 25% was never made up at 50% value added, or 90bn, plus fishers' losses of 16bn. Low is the fishers alone. High is 0.1% of 2014 GDP, a forecast by Hyundai Research Institute for a three-month shock. Only the part never made up is counted, so the share is 1.

| | Formula | Gives | Stored, KRW of 2014 |
|---|---|---|---|
| low | `fishers_loss` | 16,000,000,000 | 16,000,000,000 |
| central | `card_fall_week * weeks * never_made_up * value_added_share + fishers_loss` | 106,000,000,000 | 106,000,000,000 |
| high | `gdp_shock * gdp_2014` | 1,485,100,000,000 | 1,485,000,000,000 |

To 2025 US dollars: divide by 1,053 KRW for a dollar, then multiply by 1.3599 (US consumer prices).

### 4. Payments to families

Ministry estimate: 142.8bn won for deaths and injuries plus 69.8bn won of support for victims' families. Low is the first part alone. High is the standard for an estimate, 1.7 times, for later court awards.

| | Formula | Gives | Stored, KRW of 2015 |
|---|---|---|---|
| low | `death_injury` | 142,800,000,000 | 143,000,000,000 |
| central | `death_injury + family_support` | 212,600,000,000 | 213,000,000,000 |
| high | `(death_injury + family_support) * range_estimate_high` | 361,420,000,000 | 361,000,000,000 |

To 2025 US dollars: divide by 1,131 KRW for a dollar, then multiply by 1.3583 (US consumer prices).

### 5. Lawyers and administration

Lawyers and administration: 3 percent (1 to 10) of the payments to victims, the rate for settlements outside US injury suits.

| | Formula | Gives | Stored, KRW of 2015 |
|---|---|---|---|
| low | `(death_injury) * legal_other_low` | 1,428,000,000 | 1,430,000,000 |
| central | `(death_injury + family_support) * legal_other_central` | 6,378,000,000 | 6,380,000,000 |
| high | `(payments_high) * legal_other_high` | 36,142,000,000 | 36,100,000,000 |

To 2025 US dollars: divide by 1,131 KRW for a dollar, then multiply by 1.3583 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `hull_insured` | 11,300,000,000 | KRW | [Korea Herald, 2014](https://www.koreaherald.com/article/3643736) “up to 11.3 billion won for hull and machinery damage” Hull and machinery cover, upper limit. |
| `cargo_oil` | 13,000,000,000 | KRW | [Yonhap, 2015](https://www.yna.co.kr/view/AKR20150408114051003) “인명피해에 대한 배상금이 1천428억원, 화물·유류오염 피해 130억원, 어업인 피해 보상금이 160억원” Cargo and oil damage in the ministry estimate. |
| `salvage` | 121,000,000,000 | KRW | [Hankyoreh (Ministry of Oceans and Fisheries), 2015](https://www.hani.co.kr/arti/economy/economy_general/686082.html) “인양과 인양 컨설팅 1210억원, 수색·구조 1239억원, 배상·보상 1740억원” Salvage and consulting. |
| `search_rescue` | 123,900,000,000 | KRW | [Hankyoreh (Ministry of Oceans and Fisheries), 2015](https://www.hani.co.kr/arti/economy/economy_general/686082.html) “인양과 인양 컨설팅 1210억원, 수색·구조 1239억원, 배상·보상 1740억원” Search and rescue. |
| `other_handling` | 44,100,000,000 | KRW | [Ministry of Oceans and Fisheries estimate of April 2015, via Hankyoreh](https://www.hani.co.kr/arti/economy/economy_general/686082.html) Other handling. |
| `local_government` | 20,900,000,000 | KRW | [Ministry of Oceans and Fisheries estimate of April 2015, via Hankyoreh](https://www.hani.co.kr/arti/economy/economy_general/686082.html) Local government. |
| `jindo_fishers` | 1,100,000,000 | KRW | [Ministry of Oceans and Fisheries estimate of April 2015, via Hankyoreh](https://www.hani.co.kr/arti/economy/economy_general/686082.html) Support for Jindo fishers. |
| `fishers_loss` | 16,000,000,000 | KRW | [Yonhap, ministry estimate](https://www.yna.co.kr/view/AKR20150408114051003) “어업인 피해 보상금이 160억원” |
| `card_fall_week` | 120,000,000,000 | KRW a week | [Korea Times, 2014](https://www.koreatimes.co.kr/business/companies/20140501/sewol-to-cast-long-shadow-on-economy) “combined sales dropped by about 4 percent to 2.97 trillion won during the week between April 16 and 22” Fall in card sales in the first week; difference derived by us from 3.09tn and 2.97tn won. |
| `weeks` | 6 | weeks | **Our judgement.** Six weeks like the first one. |
| `never_made_up` | 0.25 | share | **Our judgement.** Share of lost sales never made up. |
| `value_added_share` | 0.5 | share | **Our judgement.** Value added as a share of sales. |
| `gdp_2014` | 1,485,100,000,000,000 | KRW | [Bank of Korea, 2014 GDP](http://www.korea.kr/goNews/resources/attaches/2015.08/10/7bc7cc7810eb92a92349ff123ea7b301.pdf) “1,485,078” The table is in billion won. |
| `gdp_shock` | 0.001 | share | [Hyundai Research Institute, 2014](https://www.hri.co.kr/upload/board/20145128328[1].pdf) “2014년에 민간소비 증가율은 0.3%p, GDP 증가율은 0.1%p 하락” Forecast of 0.1 points lower GDP growth if the shock lasted three months. |
| `death_injury` | 142,800,000,000 | KRW | [Yonhap, 2015](https://www.yna.co.kr/view/AKR20150408114051003) “인명피해에 대한 배상금이 1천428억원, 화물·유류오염 피해 130억원, 어업인 피해 보상금이 160억원” Payments for deaths and injuries. The same sentence gives 13.0bn for cargo and oil and 16.0bn for fishers. |
| `family_support` | 69,800,000,000 | KRW | [Hankyoreh (Ministry of Oceans and Fisheries), 2015](https://www.hani.co.kr/arti/economy/economy_general/686082.html) “인양과 인양 컨설팅 1210억원, 수색·구조 1239억원, 배상·보상 1740억원” Support for victims' families. |
| `payments_high` | 361,420,000,000 | KRW | `(death_injury + family_support) * range_estimate_high` Payments, high case. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost output and fishing | Only the part of lost spending never made up counts. | Most delayed spending comes back. The shares are assumed. | The institute forecast for a three-month shock. | +$1.78B |
| Ferry and cargo | The insured value stands for market value. | No other value was found. The ship was 20 years old and bought used. |  |  |

## Lives and injuries

Deaths: 304 / 304 / 304 (low / central / high). Yonhap

Serious injuries: not known (low / central / high). 172 people were rescued. How many were in hospital was not found.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Maritime Executive (Reuters)](https://maritime-executive.com/article/skorea-380000-per-death-in-ferry-disaster) | settlement_compensation | KRW 105,000,000,000 (2015) | Students only; total derived (250 x 420M). |
| [NamuWiki](https://en.namu.wiki/w/%EC%B2%AD%ED%95%B4%EC%A7%84%ED%95%B4%EC%9A%B4%20%EC%84%B8%EC%9B%94%ED%98%B8%20%EC%B9%A8%EB%AA%B0%20%EC%82%AC%EA%B3%A0) | total_economic | KRW 2,000,000,000,000 (2015) | Wiki: 550B direct compensation, possibly 2T including indirect. |
| [Hankyoreh (Ministry of Oceans and Fisheries)](https://www.hani.co.kr/arti/economy/economy_general/686082.html) | total_economic | KRW 554,800,000,000 (2015) | Government cost in all, of which salvage 121.0bn, search 123.9bn, compensation 174.0bn, victim support 69.8bn. |
| [Yonhap](https://www.yna.co.kr/view/AKR20150408114051003) | settlement_compensation | KRW 142,800,000,000 (2015) | Payments for deaths and injuries. The same sentence gives 13.0bn for cargo and oil and 16.0bn for fishers. |
| [Korea Herald](https://www.koreaherald.com/article/3643736) | insured | KRW 11,300,000,000 (2014) | Hull and machinery cover, upper limit. |
| [Hyundai Research Institute](https://www.hri.co.kr/upload/board/20145128328[1].pdf) | gdp_output | KRW 1,485,000,000,000 (2014) | Forecast if the shock lasts three months: GDP growth 0.1 points lower. Amount derived by us from 2014 GDP of 1,485.1tn won (Bank of Korea). |
| [Korea Times](https://www.koreatimes.co.kr/business/companies/20140501/sewol-to-cast-long-shadow-on-economy) | other | KRW 120,000,000,000 (2014) | Fall in card sales in the first week; difference derived by us from 3.09tn and 2.97tn won. |
