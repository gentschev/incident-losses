# Vale Brumadinho tailings dam failure

`brumadinho-2019` · environmental · started 2019-01-25 · confidence medium

A tailings dam liquefied and killed 270, mostly workers.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $7.1B | $9.5B | $14.8B |
| Loss to society | $5.89B | $7.78B | $11.9B |
| Loss to those harmed, lives and injuries priced | $7.66B | $10.9B | $18.7B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Repair of river, land and water supply: environmental_damage | 2,290.6 | 2,863.2 | 4,889.5 | 1 | adjusted |
| 2 | Lost income of residents: victim_financial_loss | 270.9 | 680.6 | 1,358.9 | 1 | assumed |
| 3 | Rescue, housing and other direct spending: response_cleanup | 2,685.1 | 3,362.4 | 4,324.7 | 1 | adjusted |
| 4 | Mine and dams written off: property_damage | 236.7 | 295.9 | 295.9 | 1 | adopted |
| 5 | Lost margin of the mine: business_interruption | 1,617.1 | 2,299.2 | 3,927.3 | 0.25 | calculated |
| 6 | Other dams dismantled and mines stopped: induced_response (beside the loss, not added) | 5,702.9 | 6,605.9 | 9,172.2 | 1 | calculated |
| 7 | Payments for deaths and distress: death_injury_compensation (beside the loss, not added) | 958.6 | 958.6 | 1,197.2 | 0 | calculated |

### 1. Repair of river, land and water supply

Parts of the R$37.7B agreement of 2021 that repair the damage: environmental plan R$5.0B, compensation for lost nature R$1.55B, water supply R$2.05B and repair work done before the agreement R$4.39B. High adds half of the R$18.5B that is left after repair and income support. R$15.6B of that is named for roads, public services and community projects, which are not tied to damage. Low is 0.8 times the central amount.

| | Formula | Gives | Stored, BRL of 2021 |
|---|---|---|---|
| low | `repair * range_reported_low` | 10,394,066,938 | 10,400,000,000 |
| central | `repair` | 12,992,583,672 | 13,000,000,000 |
| high | `repair + public_share_high * (agreement_total - repair - income_support)` | 22,249,056,050 | 22,200,000,000 |

To 2025 US dollars: divide by 5.394 BRL for a dollar, then multiply by 1.1881 (US consumer prices).

### 2. Lost income of residents

Lost income of residents: half of R$6.17B of emergency aid and income support in the agreement. The payments went to everyone in the area, so the share is our assumption. Low counts a fifth, high all of it.

| | Formula | Gives | Stored, BRL of 2021 |
|---|---|---|---|
| low | `income_share * income_support * range_allowance_low` | 1,234,894,315 | 1,230,000,000 |
| central | `income_share * income_support` | 3,087,235,786 | 3,090,000,000 |
| high | `income_support` | 6,174,471,573 | 6,170,000,000 |

To 2025 US dollars: divide by 5.394 BRL for a dollar, then multiply by 1.1881 (US consumer prices).

### 3. Rescue, housing and other direct spending

Vale's other expenses in 2019-2025, $3,645M: rescue, housing, water, equipment, lawyers and communication, with some taxes. Less $814M (R$4.39B) of repair before February 2021 that is already in the agreement. Legal cost is inside this figure. High takes nothing off, in case that repair is not in Vale's figure. Low is 0.8 times the central amount.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `(vale_expenses - repair_before / fx("BRL", 2021)) * range_reported_low` | 2,264,571,403 | 2,260,000,000 |
| central | `vale_expenses - repair_before / fx("BRL", 2021)` | 2,830,714,254 | 2,830,000,000 |
| high | `vale_expenses` | 3,645,000,000 | 3,640,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 4. Mine and dams written off

Vale wrote off $235M for the mine and other dams of the same type (Form 20-F 2019). The amount is as booked. Low is 0.8 times that, because part of it is for other dams.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `write_off * range_reported_low` | 188,000,000 | 188,000,000 |
| central | `write_off` | 235,000,000 | 235,000,000 |
| high | `write_off` | 235,000,000 | 235,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 5. Lost margin of the mine

The mine made 8.5M tonnes in 2018. It stood still from 25 January 2019 to July 2025, when the neighbouring pit of the same complex was opened again by a company that leases it for 15 years. Each lost tonne is priced at Vale's operating profit before depreciation on iron ore of that year, from $98 in 2021 to $42 in 2025. The ore is still in the ground, so it is sold later: after the lease ends in 2040, about 18 years after the middle of the stop. At 5 percent a year that loses 58 percent of the profit. Low uses 3 percent a year. High counts all of the profit as lost. Output below the old level after July 2025 is not counted, because it is not published. Other mines supplied the ore.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `margin_lost * waiting(rate_low, lease_end - 2022)` | 1,472,523,879 | 1,470,000,000 |
| central | `margin_lost * waiting(wait_rate, lease_end - 2022)` | 2,085,915,038 | 2,090,000,000 |
| high | `margin_lost` | 3,568,843,031 | 3,570,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

### 6. Other dams dismantled and mines stopped

Dismantling other dams of the same type $4.8B and stoppage of mines closed as a precaution in 2019 $759M (Vale). High adds the lost profit of those mines in 2019: Vale made 82.6M tonnes less than in 2018, 8.5M of them from the mine that failed, at $50 a tonne, with the ore sold later as in the row for the mine.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `other_dams` | 4,800,000,000 | 4,800,000,000 |
| central | `other_dams + stoppage_2019` | 5,559,000,000 | 5,560,000,000 |
| high | `other_dams + stoppage_2019 + (tonnes_vale - tonnes_vale_2019 - tonnes_mine) * fines_unit_2019 * waiting(wait_rate, lease_end - 2022)` | 7,724,495,974 | 7,720,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 7. Payments for deaths and distress

Paid to about 17,700 people in civil and labour cases by December 2026, R$4.1B, and collective moral damages of R$400M (Form 20-F 2019). Low is the amount paid. High is 1.25 times that, for cases still open.

| | Formula | Gives | Stored, BRL of 2022 |
|---|---|---|---|
| low | `payments_people + collective_damages` | 4,500,000,000 | 4,500,000,000 |
| central | `payments_people + collective_damages` | 4,500,000,000 | 4,500,000,000 |
| high | `(payments_people + collective_damages) * range_reported_high` | 5,625,000,000 | 5,620,000,000 |

To 2025 US dollars: divide by 5.164 BRL for a dollar, then multiply by 1.1001 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `environment_plan` | 5,000,000,000 | BRL | [G1, 4 February 2021](https://g1.globo.com/mg/minas-gerais/noticia/2021/02/04/acordo-da-vale-veja-onde-serao-aplicados-os-r-37680-bilhoes-para-reparar-tragedia-de-brumadinho.ghtml) “A estimativa inicial de investimentos é de R$ 5 bilhões” A first estimate. The obligation has no ceiling. |
| `nature_compensation` | 1,550,000,000 | BRL | [G1, 4 February 2021](https://g1.globo.com/mg/minas-gerais/noticia/2021/02/04/acordo-da-vale-veja-onde-serao-aplicados-os-r-37680-bilhoes-para-reparar-tragedia-de-brumadinho.ghtml) “O valor de R$ 1,55 bilhão será utilizado na compensação de danos ambientais já conhecidos” |
| `water_supply` | 2,050,000,000 | BRL | [State of Minas Gerais, on the annexes of the agreement](https://www.mg.gov.br/pro-brumadinho/pagina/reparacao-brumadinho-esclarecendo-os-anexos-do-acordo-judicial) Annex II.3, water supply projects. |
| `repair_before` | 4,392,583,672 | BRL | [State of Minas Gerais, on the annexes of the agreement](https://www.mg.gov.br/pro-brumadinho/pagina/reparacao-brumadinho-esclarecendo-os-anexos-do-acordo-judicial) “R$ 4.392.583.672,00 referente a medidas reparatórias executadas pela Vale” Repair work done before the agreement. |
| `repair` | 12,992,583,672 | BRL | `environment_plan + nature_compensation + water_supply + repair_before` The parts of the agreement that repair the damage. |
| `agreement_total` | 37,680,000,000 | BRL | [Agência Brasil, February 2021](https://agenciabrasil.ebc.com.br/justica/noticia/2021-02/vale-pagara-r-37-bilhoes-para-reparar-tragedia-de-brumadinho) “O valor acordado de R$ 37,68 bilhões” |
| `public_share_high` | 0.5 | share | **Our judgement.** High adds half of what is left for roads, public services and community projects. They are not tied to damage. The half is ours. |
| `income_transfer` | 4,400,000,000 | BRL | [G1, 4 February 2021](https://g1.globo.com/mg/minas-gerais/noticia/2021/02/04/acordo-da-vale-veja-onde-serao-aplicados-os-r-37680-bilhoes-para-reparar-tragedia-de-brumadinho.ghtml) “R$ 4,4 bilhões em recursos destinados ao programa” Income support after the agreement. |
| `emergency_aid` | 1,774,471,573 | BRL | [State of Minas Gerais, on the annexes of the agreement](https://www.mg.gov.br/pro-brumadinho/pagina/reparacao-brumadinho-esclarecendo-os-anexos-do-acordo-judicial) “R$ 1.774.471.573,00 com pagamento emergencial” Paid before the agreement. |
| `income_support` | 6,174,471,573 | BRL | `income_transfer + emergency_aid`  |
| `income_share` | 0.5 | share | **Our judgement.** The payments went to everyone in the area, so only part replaces lost income. Assumed. |
| `vale_expenses` | 3,645,000,000 | USD | [Vale, results for the fourth quarter of 2025](https://www.sec.gov/Archives/edgar/data/917851/000129281426000369/valepr4q25_6k.htm) “3,645” Incurred expenses of 2019 to 2025 outside the agreements. Includes legal cost and some taxes. |
| `write_off` | 235,000,000 | USD of 2019 | [Vale, Form 20-F 2019](https://www.sec.gov/Archives/edgar/data/917851/000104746920002065/a2240808z20-f.htm) “attributable to the write-off of the Córrego do Feijão mine and other upstream dams” |
| `tonnes_mine` | 8,500,000 | tonnes a year | [Vale, Form 6-K, January 2019](https://www.sec.gov/Archives/edgar/data/917851/000110465919037159/a19-11119_126k.htm) “in 2018 produced 8.5 Mt” |
| `tonnes_vale` | 384,600,000 | tonnes | [Vale, Form 20-F 2018](https://vale.com/documents/d/guest/vale_20-f-fy2018-final_i) “Total ... \| \| 348.8 \| 366.5 \| 384.6” Iron ore made in 2018. |
| `other_dams` | 4,800,000,000 | USD | [Vale, results for the fourth quarter of 2025](https://www.sec.gov/Archives/edgar/data/917851/000129281426000369/valepr4q25_6k.htm) “Decharacterization 4,800” Dismantling of other dams of the same type, 2019 to 2025. |
| `stoppage_2019` | 759,000,000 | USD of 2019 | [Vale, Form 20-F 2019](https://www.sec.gov/Archives/edgar/data/917851/000104746920002065/a2240808z20-f.htm) “We recorded a loss of US$759 million related to operational” Mines closed as a precaution. |
| `fines_unit_2019` | 50 | USD a tonne | [Vale, results for the fourth quarter of 2020](https://www.bolsasymercados.es/dam/descargas/latibex/avisos-hr/2021/vale-ifrs-4q20-i-v20210225-vf.pdf) “Adjusted EBITDA (US$/t) 96 78 47 72 50” Operating profit before depreciation on a tonne of iron ore fines. |
| `fines_unit_2020` | 72 | USD a tonne | [Vale, results for the fourth quarter of 2020](https://www.bolsasymercados.es/dam/descargas/latibex/avisos-hr/2021/vale-ifrs-4q20-i-v20210225-vf.pdf) “Adjusted EBITDA (US$/t) 96 78 47 72 50” As for 2019. |
| `fines_profit_2021` | 26,471,000,000 | USD | [Vale, results for the fourth quarter of 2022](https://api.mziq.com/mzfilemanager/v2/d/53207d1c-63b4-48f1-96b7-19869fae19fe/a1e2ae36-c4b1-efd8-250e-947e32c05ea0?origin=1) “Iron ore fines 3,955 2,806 5,145 15,670 26,471” Operating profit before depreciation. |
| `fines_tonnes_2021` | 270,935,000 | tonnes sold | [Vale, results for the fourth quarter of 2022](https://api.mziq.com/mzfilemanager/v2/d/53207d1c-63b4-48f1-96b7-19869fae19fe/a1e2ae36-c4b1-efd8-250e-947e32c05ea0?origin=1) |
| `fines_profit_2022` | 15,670,000,000 | USD | [Vale, results for the fourth quarter of 2022](https://api.mziq.com/mzfilemanager/v2/d/53207d1c-63b4-48f1-96b7-19869fae19fe/a1e2ae36-c4b1-efd8-250e-947e32c05ea0?origin=1) “Iron ore fines 3,955 2,806 5,145 15,670 26,471” |
| `fines_tonnes_2022` | 260,663,000 | tonnes sold | [Vale, results for the fourth quarter of 2022](https://api.mziq.com/mzfilemanager/v2/d/53207d1c-63b4-48f1-96b7-19869fae19fe/a1e2ae36-c4b1-efd8-250e-947e32c05ea0?origin=1) |
| `fines_profit_2023` | 14,888,000,000 | USD | [Vale, results for the fourth quarter of 2023](https://api.mziq.com/mzfilemanager/v2/d/53207d1c-63b4-48f1-96b7-19869fae19fe/7140753b-d3cd-5978-436d-56f2bd510ad0?origin=1) “Iron ore fines \| 5,467 \| 3,955 \| 3,696 \| 14,888 \| 15,670” |
| `fines_tonnes_2023` | 256,789,000 | tonnes sold | [Vale, results for the fourth quarter of 2023](https://api.mziq.com/mzfilemanager/v2/d/53207d1c-63b4-48f1-96b7-19869fae19fe/7140753b-d3cd-5978-436d-56f2bd510ad0?origin=1) |
| `fines_profit_2024` | 11,600,000,000 | USD | [Stock Analysis, from the reports of Vale](https://stockanalysis.com/stocks/vale/financials/metrics) “Iron Ore Adjusted EBITDA \| 10.50B \| 11.56B \| 11.60B” |
| `fines_tonnes_2024` | 260,314,000 | tonnes sold | [Vale, results for the fourth quarter of 2025](https://www.sec.gov/Archives/edgar/data/917851/000129281426000369/valepr4q25_6k.htm) “Fines 73,566 69,912 5 % 75,020 -2 % 273,027 260,314” |
| `fines_profit_2025` | 11,560,000,000 | USD | [Stock Analysis, from the reports of Vale](https://stockanalysis.com/stocks/vale/financials/metrics) “Iron Ore Adjusted EBITDA \| 10.50B \| 11.56B \| 11.60B” |
| `fines_tonnes_2025` | 273,027,000 | tonnes sold | [Vale, results for the fourth quarter of 2025](https://www.sec.gov/Archives/edgar/data/917851/000129281426000369/valepr4q25_6k.htm) “Fines 73,566 69,912 5 % 75,020 -2 % 273,027 260,314” |
| `part_2019` | 0.93 | of a year | **Our judgement.** 25 January to the end of the year. |
| `part_2025` | 0.58 | of a year | **Our judgement.** January to July. The neighbouring pit of the same complex was opened again on 1 August 2025 (https://reporterbrasil.org.br/2025/11/comunidade-brumadinho-impacto-agua-mineracao). |
| `margin_lost` | 3,568,843,031 | USD of 2022 | `tonnes_mine * (part_2019 * fines_unit_2019 * cpi(2019, 2022) + fines_unit_2020 * cpi(2020, 2022) + fines_profit_2021 / fines_tonnes_2021 * cpi(2021, 2022) + fines_profit_2022 / fines_tonnes_2022 * cpi(2022, 2022) + fines_profit_2023 / fines_tonnes_2023 * cpi(2023, 2022) + fines_profit_2024 / fines_tonnes_2024 * cpi(2024, 2022) + part_2025 * fines_profit_2025 / fines_tonnes_2025 * cpi(2025, 2022))` Profit on 8.5M tonnes a year from the failure to July 2025, each year at its own profit a tonne. |
| `lease_end` | 2,040 | year | [Revista Fórum](https://revistaforum.com.br/meio-ambiente-e-sustentabilidade/brumadinho-mineracao-e-retomada-na-mesma-regiao-da-tragedia-que-deixou-272-mortos) “A empresa obteve o direito de explorar a área por 15 anos” Fifteen years from 2025. It stands for the end of mining there: ore that was not dug is sold after that. |
| `rate_low` | 0.03 | a year | **Our judgement.** A lower rate than the standard 5 percent, for the low case. |
| `tonnes_vale_2019` | 302,000,000 | tonnes | [Vale, Form 6-K, production in the fourth quarter of 2019](https://www.sec.gov/Archives/edgar/data/917851/000110465920016131/tm206441-2_6k.htm) “totalled 302.0 Mt, 21.5% lower than in 2018” Only for the high value of the row for other mines. |
| `payments_people` | 4,100,000,000 | BRL | [UOL and Agência Estado, 19 December 2026](https://noticias.uol.com.br/ultimas-noticias/agencia-estado/2026/12/19/stf-marca-audiencia-sobre-brumadinho.htm) “Cerca de 17,7 mil pessoas foram indenizadas, somando R$ 4,1 bilhões em ações cíveis e trabalhistas” Paid in 2019 to 2026. |
| `collective_damages` | 400,000,000 | BRL | [Vale, Form 20-F 2019](https://www.sec.gov/Archives/edgar/data/917851/000104746920002065/a2240808z20-f.htm) “the payment of R$400 million as collective moral damages” |

Standard values from `data/cost_model.toml`: `range_allowance_low` = 0.4, `range_reported_high` = 1.25, `range_reported_low` = 0.8, `wait_rate` = 0.05.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Repair of river, land and water supply | Money for roads, public services and community projects is left out of the central case. | It is not tied to damage. | Count half, as in the high case. | +$2.04B |
| Lost margin of the mine | The ore is taken as sold after 2040. | The complex was opened again in August 2025 on a lease of 15 years, and ore that was not dug is still there. The Samarco record is done in the same way. | Count all of the profit as lost. | +$1.63B |
| Lost income of residents | Half of the income support replaces lost income. | The payments went to everyone in the area. The half is assumed. | Count all of it. | +$680M |
| Other dams dismantled and mines stopped | Shown beside the loss and not in it. | These dams did not fail. Closing them was a reaction. | Count it as part of the loss. That would add more than half to the central total. | not worked out |
| Lost margin of the mine | A quarter is a loss to society. | Other mines supplied the ore. | Count half. | not worked out |
| Rescue, housing and other direct spending | Legal cost stays inside this row and has no row of its own. | The figure of Vale includes it. | Add 3 percent of the agreement for legal cost. | not worked out |

## Lives and injuries

Deaths: 270 / 270 / 272 (low / central / high). Vale filings

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Close to $10B: the year in which the ore of the mine is sold, here 2040, and the split of the R$37.7B agreement decide the class. Mines that Vale closed as a precaution, 92.8 million tonnes a year for a time, and the dismantling of other dams are shown as a reaction.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Vale SEC filing](https://www.sec.gov/Archives/edgar/data/917851/000129281425004048/vale20251119_6k.htm) | settlement_compensation | BRL 37,700,000,000 (2021) | Judicial settlement for integral reparation |
| [Vale, results for the fourth quarter of 2025](https://www.sec.gov/Archives/edgar/data/917851/000129281426000369/valepr4q25_6k.htm) | response_cleanup | USD 3,645,000,000 (2021) | Incurred expenses 2019 to 2025, outside the agreements ($9,532M) and the dismantling of other dams ($4,800M). |
