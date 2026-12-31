# Samarco Fundao tailings dam failure

`samarco-mariana-2015` · environmental · started 2015-11-05 · confidence medium

A tailings dam collapsed, burying villages and polluting the Doce River to the Atlantic.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $15.2B | $27.6B | $44.7B |
| Loss to society | $10.3B | $15.8B | $29.8B |
| Loss to those harmed, lives and injuries priced | $15.3B | $27.7B | $45B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Clean-up and new villages, 2016 to 2024: environmental_damage | 4,427.0 | 4,427.0 | 4,427.0 | 1 | adjusted |
| 2 | Work still owed under the 2024 agreement: response_cleanup | 1,542.6 | 2,571.1 | 12,093.5 | 1 | adjusted |
| 3 | Lost homes and income, foundation payments: victim_financial_loss | 1,497.7 | 2,334.6 | 3,149.6 | 1 | assumed |
| 4 | Lost homes and income, final programme: victim_financial_loss | 876.1 | 1,761.6 | 2,647.2 | 1 | assumed |
| 5 | Lost margin while the mine stood still: business_interruption | 6,655.0 | 15,797.9 | 19,902.9 | 0.25 | calculated |
| 6 | Lawyers and claims handling: legal_admin | 251.4 | 754.2 | 2,513.9 | 1 | calculated |
| 7 | Distress part of the foundation payments: death_injury_compensation (beside the loss, not added) | 830.3 | 1,660.7 | 2,488.8 | 0 | assumed |
| 8 | Distress part of the final programme: death_injury_compensation (beside the loss, not added) | 876.1 | 1,761.6 | 2,647.2 | 0 | assumed |

### 1. Clean-up and new villages, 2016 to 2024

Clean-up, new villages and river work by the Renova Foundation: R$38.2B spent from 2016 to October 2024 (audited statements) less R$18.1B of compensation and aid. The work of the foundation is closed, so low and high equal the central amount.

| | Formula | Gives | Stored, BRL of 2021 |
|---|---|---|---|
| low | `renova_spent - foundation_damages - foundation_aid` | 20,100,000,000 | 20,100,000,000 |
| central | `renova_spent - foundation_damages - foundation_aid` | 20,100,000,000 | 20,100,000,000 |
| high | `renova_spent - foundation_damages - foundation_aid` | 20,100,000,000 | 20,100,000,000 |

To 2025 US dollars: divide by 5.394 BRL for a dollar, then multiply by 1.1881 (US consumer prices).

### 2. Work still owed under the 2024 agreement

Work still owed under the October 2024 agreement: about R$32B of direct obligations less R$18.5B of compensation and aid paid by September 2026 (Samarco). High adds half of the R$100B that goes to governments over 20 years for public programmes; it is left out of the central value because it is not tied to damage. Low is 0.6 times the central amount.

| | Formula | Gives | Stored, BRL of 2024 |
|---|---|---|---|
| low | `(owed_direct - final_paid) * range_estimate_low` | 8,100,000,000 | 8,100,000,000 |
| central | `owed_direct - final_paid` | 13,500,000,000 | 13,500,000,000 |
| high | `owed_direct - final_paid + public_share_high * public_money` | 63,500,000,000 | 63,500,000,000 |

To 2025 US dollars: divide by 5.389 BRL for a dollar, then multiply by 1.0263 (US consumer prices).

### 3. Lost homes and income, foundation payments

Lost homes, belongings, fishing and farm income. The foundation paid R$3.03B of monthly aid for lost income, which counts in full, and R$15.07B of compensation for goods, income and distress together. No split of the compensation was found, so half of it counts (a quarter to three quarters), the same shares as in the final programme. The payment stands in for the loss.

| | Formula | Gives | Stored, BRL of 2021 |
|---|---|---|---|
| low | `foundation_aid + final_share_low * foundation_damages` | 6,797,500,000 | 6,800,000,000 |
| central | `foundation_aid + final_share * foundation_damages` | 10,565,000,000 | 10,600,000,000 |
| high | `foundation_aid + final_share_high * foundation_damages` | 14,332,500,000 | 14,300,000,000 |

To 2025 US dollars: divide by 5.394 BRL for a dollar, then multiply by 1.1881 (US consumer prices).

### 4. Lost homes and income, final programme

The same for the final programme: half of R$18.5B, mostly equal payments of R$35,000 a person. The share is our assumption.

| | Formula | Gives | Stored, BRL of 2024 |
|---|---|---|---|
| low | `final_share_low * final_paid` | 4,625,000,000 | 4,600,000,000 |
| central | `final_share * final_paid` | 9,250,000,000 | 9,250,000,000 |
| high | `final_share_high * final_paid` | 13,875,000,000 | 13,900,000,000 |

To 2025 US dollars: divide by 5.389 BRL for a dollar, then multiply by 1.0263 (US consumer prices).

### 5. Lost margin while the mine stood still

Samarco made 25.1M tonnes in 2014, stood still from November 2015 to December 2020 and has worked below its old level since: 7.9M tonnes in 2021, 15.1M in 2025, about 16M in 2026. While it stood still, each lost tonne is priced at Vale's operating profit before depreciation on pellets of that year ($39 to $84); Vale owns half of Samarco and sells the same product. After the restart, the missing tonnes are priced at what Samarco itself earned ($54 to $161). The ore is still in the ground, so it is sold later, after 2053, the last year of the mine plan before the failure. That is 35 years after the middle of the stop and 30 after the middle of the restart. At 5 percent a year 82 and 77 percent of the profit is lost. Low counts only the full stop, at 3 percent a year. High counts all of the profit as lost. Losses after 2026 are not counted; full capacity is planned for 2028. Other mines supplied the ore.

| | Formula | Gives | Stored, USD of 2020 |
|---|---|---|---|
| low | `idle_margin * waiting(rate_low, mine_end - 2018)` | 5,349,565,786 | 5,350,000,000 |
| central | `idle_margin * waiting(wait_rate, mine_end - 2018) + restart_margin * waiting(wait_rate, mine_end - 2023)` | 12,716,187,501 | 12,700,000,000 |
| high | `idle_margin + restart_margin` | 16,003,332,788 | 16,000,000,000 |

To 2025 US dollars: multiply by 1.2439 (US consumer prices).

### 6. Lawyers and claims handling

3 percent (1 to 10) of about R$132B of compensation, repair and government payments under the agreement of October 2024.

| | Formula | Gives | Stored, BRL of 2024 |
|---|---|---|---|
| low | `legal_other_low * (public_money + owed_direct)` | 1,320,000,000 | 1,320,000,000 |
| central | `legal_other_central * (public_money + owed_direct)` | 3,960,000,000 | 3,960,000,000 |
| high | `legal_other_high * (public_money + owed_direct)` | 13,200,000,000 | 13,200,000,000 |

To 2025 US dollars: divide by 5.389 BRL for a dollar, then multiply by 1.0263 (US consumer prices).

### 7. Distress part of the foundation payments

The other half of the foundation's compensation of R$15.07B, for moral damage. Our split.

| | Formula | Gives | Stored, BRL of 2021 |
|---|---|---|---|
| low | `(1 - final_share_high) * foundation_damages` | 3,767,500,000 | 3,770,000,000 |
| central | `(1 - final_share) * foundation_damages` | 7,535,000,000 | 7,540,000,000 |
| high | `(1 - final_share_low) * foundation_damages` | 11,302,500,000 | 11,300,000,000 |

To 2025 US dollars: divide by 5.394 BRL for a dollar, then multiply by 1.1881 (US consumer prices).

### 8. Distress part of the final programme

The other half of the final programme. Our split.

| | Formula | Gives | Stored, BRL of 2024 |
|---|---|---|---|
| low | `(1 - final_share_high) * final_paid` | 4,625,000,000 | 4,600,000,000 |
| central | `(1 - final_share) * final_paid` | 9,250,000,000 | 9,250,000,000 |
| high | `(1 - final_share_low) * final_paid` | 13,875,000,000 | 13,900,000,000 |

To 2025 US dollars: divide by 5.389 BRL for a dollar, then multiply by 1.0263 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `renova_spent` | 38,200,000,000 | BRL | [Renova Foundation, financial statements 2025](https://www.reparacaobaciariodoce.com/wp-content/uploads/2025/10/Demonstracoes-Financeiras-Renova-2025.pdf) “Renova aportou R$ 38,2 bilhões em ações voltadas à reparação dos danos” 2016 to October 2024. Yearly spending is priced in 2021. |
| `owed_direct` | 32,000,000,000 | BRL | [Vale, page on the Mariana repair](https://vale.com/pt/esg/reparacao-mariana) Direct obligations of Samarco under the agreement of October 2024. The same split is in a Vale filing: https://www.sec.gov/Archives/edgar/data/917851/000129281426001844/R35.htm |
| `public_money` | 100,000,000,000 | BRL | [Rio Doce repair programme, on the new agreement](https://www.reparacaobaciariodoce.com/novo-acordo-do-rio-doce/) “R$ 100 bilhões: repassados pela Samarco aos governos federal, estadual e municipal para ações convergentes com políticas públicas” Over 20 years. |
| `final_paid` | 18,500,000,000 | BRL | [Samarco, page on the repair](https://www.samarco.com/reparacao/) “357,2 mil pessoas receberam R$ 18,5 bilhões” By September 2026. |
| `public_share_high` | 0.5 | share | **Our judgement.** High adds half of the money for public programmes, which is not tied to damage. The half is ours. |
| `final_share_low` | 0.25 | share | **Our judgement.** A quarter, half and three quarters. Assumed. The same shares are used for the payments of the foundation. |
| `final_share` | 0.5 | share | **Our judgement.** Mostly equal payments of R$35,000 a person. Assumed. |
| `final_share_high` | 0.75 | share | **Our judgement.** See the low share. |
| `profit_2014` | 3,762,000,000 | BRL a year | [Samarco, management report 2014](https://www.samarco.com/wp-content/uploads/2020/12/2014-Management-Report-and-Financial-Statements.pdf) “EBITDA \| 3,762 \| 3,870 \| 3,554 \| 4,113 \| 3,671” Operating profit before depreciation. Only for the alternative below. |
| `years_idle` | 5.1 | years | [Mining.com, 23 December 2020](https://www.mining.com/operations-restarted-at-samarco) “has met the licensing requirements to restart operations at its Germano complex” From 5 November 2015 to December 2020. Only for the alternative below. |
| `foundation_damages` | 15,070,000,000 | BRL | [Rio Doce repair programme](https://www.reparacaobaciariodoce.com/reparacao-em-numeros/) “R$ 15,07 bilhões em indenizações” Paid to October 2024. |
| `foundation_aid` | 3,030,000,000 | BRL | [Rio Doce repair programme](https://www.reparacaobaciariodoce.com/reparacao-em-numeros/) “R$ 3,03 bilhões em Auxílios Financeiros Emergenciais” Monthly aid for lost income, paid to October 2024. |
| `tonnes_2014` | 25,075,000 | tonnes | [Samarco, management report 2014](https://www.samarco.com/wp-content/uploads/2020/12/2014-Management-Report-and-Financial-Statements.pdf) Pellets and fines made in the last full year before the failure. |
| `pellet_profit_2016` | 1,858,000,000 | USD | [Vale, Form 20-F 2018](https://www.sec.gov/Archives/edgar/data/917851/000104746919002391/a2238479z20-f.htm) “Pellets... \| 1,858 \| 2,823 \| 3,356” Operating profit before depreciation on pellets of Vale, which owns half of Samarco. |
| `pellet_profit_2017` | 2,823,000,000 | USD | [Vale, Form 20-F 2018](https://www.sec.gov/Archives/edgar/data/917851/000104746919002391/a2238479z20-f.htm) “Pellets... \| 1,858 \| 2,823 \| 3,356” Operating profit before depreciation on pellets of Vale, which owns half of Samarco. |
| `pellet_profit_2018` | 3,356,000,000 | USD | [Vale, Form 20-F 2018](https://www.sec.gov/Archives/edgar/data/917851/000104746919002391/a2238479z20-f.htm) “Pellets... \| 1,858 \| 2,823 \| 3,356” Operating profit before depreciation on pellets of Vale, which owns half of Samarco. |
| `pellet_tonnes_2016` | 47,709,000 | tonnes sold | [Vale, Form 20-F 2018](https://www.sec.gov/Archives/edgar/data/917851/000104746919002391/a2238479z20-f.htm) |
| `pellet_tonnes_2017` | 51,775,000 | tonnes sold | [Vale, Form 20-F 2018](https://www.sec.gov/Archives/edgar/data/917851/000104746919002391/a2238479z20-f.htm) |
| `pellet_tonnes_2018` | 56,592,000 | tonnes sold | [Vale, Form 20-F 2018](https://www.sec.gov/Archives/edgar/data/917851/000104746919002391/a2238479z20-f.htm) |
| `pellet_unit_2019` | 79 | USD a tonne | [Vale, results for the fourth quarter of 2020](https://www.bolsasymercados.es/dam/descargas/latibex/avisos-hr/2021/vale-ifrs-4q20-i-v20210225-vf.pdf) Operating profit before depreciation on a tonne of pellets. |
| `pellet_unit_2020` | 84 | USD a tonne | [Vale, results for the fourth quarter of 2020](https://www.bolsasymercados.es/dam/descargas/latibex/avisos-hr/2021/vale-ifrs-4q20-i-v20210225-vf.pdf) As for 2019. |
| `part_2015` | 0.15 | of a year | **Our judgement.** 5 November to the end of 2015, at the profit of 2016. |
| `idle_margin` | 8,298,833,396 | USD of 2020 | `tonnes_2014 * ((part_2015 + 1) * pellet_profit_2016 / pellet_tonnes_2016 * cpi(2016, 2020) + pellet_profit_2017 / pellet_tonnes_2017 * cpi(2017, 2020) + pellet_profit_2018 / pellet_tonnes_2018 * cpi(2018, 2020) + pellet_unit_2019 * cpi(2019, 2020) + pellet_unit_2020)` Profit on the output lost while the mine stood still, November 2015 to December 2020. |
| `tonnes_2021` | 7,879,000 | tonnes | [Samarco, management report 2021](https://www.samarco.com/wp-content/uploads/2023/01/Samarco-Management-Report-and-Financial-Statements_2021.pdf) “7.879 million of tons produced” |
| `sold_2021` | 7,440,000 | tonnes sold | [Samarco, management report 2021](https://www.samarco.com/wp-content/uploads/2023/01/Samarco-Management-Report-and-Financial-Statements_2021.pdf) “7.06 million tons - sales abroad (pellets + fines) 0.379 million tons” The two sales figures added. |
| `profit_2021_brl` | 6,480,000,000 | BRL | [Revista MT, on the results of Samarco](https://revistamt.com.br/Noticias/Exibir/samarco-alcanca-a-producao-de-10-milhoes-de-toneladas-de-pelotas-e-finos-de-minerio) “Em 2021, o Ebitda gerencial ajustado da Samarco alcançou R$ 6,48 bilhões” |
| `profit_2021` | 1,201,245,560 | USD | `profit_2021_brl / fx("BRL", 2021)`  |
| `tonnes_2022` | 8,300,000 | tonnes | [Samarco, presentation of the results of 2023](https://api.mziq.com/mzfilemanager/v2/d/2a7a3391-0deb-4199-b9a9-3c0bfff59b11/d75494cf-f1e0-bcd7-0b7b-049ac8e504a6?origin=1) “PELLET/FINES PRODUCTION 9.4 Mt (vs 8.3 Mt 2022)” |
| `sold_2022` | 8,200,000 | tonnes sold | [Samarco, presentation of the results of 2023](https://api.mziq.com/mzfilemanager/v2/d/2a7a3391-0deb-4199-b9a9-3c0bfff59b11/d75494cf-f1e0-bcd7-0b7b-049ac8e504a6?origin=1) “PELLET/FINES SALES 9.3 Mt (vs 8.2 Mt 2022)” |
| `profit_2022` | 1,018,000,000 | USD | [Samarco, presentation of the results of 2023](https://api.mziq.com/mzfilemanager/v2/d/2a7a3391-0deb-4199-b9a9-3c0bfff59b11/d75494cf-f1e0-bcd7-0b7b-049ac8e504a6?origin=1) “ADJUSTED EBITDA 1,018 798” Adjusted operating profit before depreciation. |
| `tonnes_2023` | 9,400,000 | tonnes | [Samarco, presentation of the results of 2023](https://api.mziq.com/mzfilemanager/v2/d/2a7a3391-0deb-4199-b9a9-3c0bfff59b11/d75494cf-f1e0-bcd7-0b7b-049ac8e504a6?origin=1) “PELLET/FINES PRODUCTION 9.4 Mt” |
| `sold_2023` | 9,300,000 | tonnes sold | [Samarco, presentation of the results of 2023](https://api.mziq.com/mzfilemanager/v2/d/2a7a3391-0deb-4199-b9a9-3c0bfff59b11/d75494cf-f1e0-bcd7-0b7b-049ac8e504a6?origin=1) “PELLET/FINES SALES 9.3 Mt” |
| `profit_2023` | 798,000,000 | USD | [Samarco, presentation of the results of 2023](https://api.mziq.com/mzfilemanager/v2/d/2a7a3391-0deb-4199-b9a9-3c0bfff59b11/d75494cf-f1e0-bcd7-0b7b-049ac8e504a6?origin=1) “ADJUSTED EBITDA 1,018 798” |
| `tonnes_2024` | 9,700,000 | tonnes | [Samarco, management report 2024](https://www.samarco.com/wp-content/uploads/2025/03/Relatorio-Administracao-e-DFs-PT-2024.pdf) “9,7 milhões de toneladas produzidas” |
| `sold_2024` | 9,400,000 | tonnes sold | [Samarco, management report 2024](https://www.samarco.com/wp-content/uploads/2025/03/Relatorio-Administracao-e-DFs-PT-2024.pdf) “9,4 milhões de toneladas vendidas” |
| `profit_2024` | 834,000,000 | USD | [Samarco, management report 2024](https://www.samarco.com/wp-content/uploads/2025/03/Relatorio-Administracao-e-DFs-PT-2024.pdf) “US$834 milhões de Ebitda ajustado” |
| `tonnes_2025` | 15,100,000 | tonnes | [Samarco, management report 2025](https://www.samarco.com/wp-content/uploads/2026/03/samarco-rad-e-dfs-2025-eng.pdf) “15.1 million tons produced (pellets + fines)” |
| `sold_2025` | 15,900,000 | tonnes sold | [Samarco, management report 2025](https://www.samarco.com/wp-content/uploads/2026/03/samarco-rad-e-dfs-2025-eng.pdf) “15.9 million tons sold (pellets + fines)” |
| `profit_2025` | 1,087,000,000 | USD | [Samarco, management report 2025](https://www.samarco.com/wp-content/uploads/2026/03/samarco-rad-e-dfs-2025-eng.pdf) “USD 1.087 billion in adjusted EBITDA” |
| `tonnes_2026` | 16,000,000 | tonnes | **Our judgement.** Twelve million tonnes in nine months (3.8, 3.9 and 4.3 by quarter, https://ri.samarco.com/en), carried on for the last quarter. |
| `sold_2026` | 12,000,000 | tonnes | [Samarco, results for the third quarter of 2026](https://ri.samarco.com/en) “PRODUCTION: 4.3 Mt of iron ore pellets and fines” Made in nine months. Used with the profit of the same months. |
| `profit_2026` | 649,400,000 | USD | [Samarco, results for the third quarter of 2026](https://ri.samarco.com/en) “ADJ. EBITDA: US$ 222 million” Nine months: 192.7 + 234.7 + 222. |
| `restart_margin` | 7,704,499,392 | USD of 2020 | `(tonnes_2014 - tonnes_2021) * profit_2021 / sold_2021 * cpi(2021, 2020) + (tonnes_2014 - tonnes_2022) * profit_2022 / sold_2022 * cpi(2022, 2020) + (tonnes_2014 - tonnes_2023) * profit_2023 / sold_2023 * cpi(2023, 2020) + (tonnes_2014 - tonnes_2024) * profit_2024 / sold_2024 * cpi(2024, 2020) + (tonnes_2014 - tonnes_2025) * profit_2025 / sold_2025 * cpi(2025, 2020) + (tonnes_2014 - tonnes_2026) * profit_2026 / sold_2026 * cpi(2025, 2020)` Profit on the output still missing after the restart, 2021 to 2026, at what Samarco itself earned on a tonne. The prices of 2026 are treated as those of 2025. |
| `mine_end` | 2,053 | year | [Vale, Form 20-F 2012](https://pages.stern.nyu.edu/~adamodar/pdfiles/acf4E/data/Vale/20F2012.pdf) “Alegria Norte/Centro Open pit 2000 2053 50.0” The planned last year of the mines of Samarco before the failure. Ore that was not dug is sold after that. |
| `rate_low` | 0.03 | a year | **Our judgement.** A lower rate than the standard 5 percent, for the low case. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_estimate_low` = 0.6, `wait_rate` = 0.05.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Work still owed under the 2024 agreement | The R$100B for governments is left out of the central case. | It pays for public programmes and is not tied to damage. | Count half, as in the high case. | +$9.52B |
| Lost homes and income, foundation payments | Half of the compensation replaces property and income, the rest is distress. The monthly aid counts in full. | No published split was found. The share is ours, and it is the same as for the final programme. | Count two thirds. | +$553M |
| Lost homes and income, final programme | Half of the final programme replaces property and income. | Most people got an equal payment of R$35,000. The share is ours. | Count two thirds. | +$587M |
| Lost margin while the mine stood still | Only the value lost by selling the ore after 2053 counts. | The mine reopened, so the ore is sold later. The Brumadinho record is done in the same way. | Count all of the lost profit. | +$4.09B |
| Lost margin while the mine stood still | While the mine stood still, a tonne is priced at Vale's profit on pellets. | Samarco had no sales in those years, and prices moved a lot. Vale sold the same product. | Use Samarco's own profit of 2014 for all five years. | +$627M |
| the whole record | The larger estimate of lost regional output, R$225B to R$267B, is not used. | It compares two states with others during a recession, so the effect of the dam is hard to separate. | Use it instead of the separate parts. | not worked out |

## Lives and injuries

Deaths: 19 / 19 / 19 (low / central / high). Vale filings

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

More than half of the total is profit on ore that was not sold in the five-year shutdown and in the years of lower output to 2026. The ore can be mined later, after the plan ends in 2053, so only the value lost by waiting is counted. A quarter of it is a loss to society. The R$170B headline of the 2024 agreement includes R$100B for government programmes over 20 years, which is only partly in the high value. The larger estimate of lost regional output by a Brazilian institute (FGV) is not used.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Vale SEC filing](https://www.sec.gov/Archives/edgar/data/917851/000129281426001844/R35.htm) | settlement_compensation | BRL 170,000,000,000 (2024) | Definitive Agreement: 100bn to governments over 20 years, 32bn performance obligations, 38bn already spent |
| [Fundacao Getulio Vargas, Projeto Rio Doce](https://projetoriodoce.fgv.br/economia) | gdp_output | BRL 225,000,000,000 to 267,000,000,000 (2020) | Synthetic-control GDP loss for two states 2015-2018; confounded by recession |
| [Rio Doce repair programme](https://www.reparacaobaciariodoce.com/reparacao-em-numeros/) | settlement_compensation | BRL 18,100,000,000 (2021) | Compensation and aid paid by the Renova Foundation 2016 to 2024, within R$38.2B of spending. |
| [Samarco, final compensation programme](https://www.samarco.com/indenizacao/) | settlement_compensation | BRL 11,600,000,000 (2025) | More than 316,000 payments of R$35,000 each. |
