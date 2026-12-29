# New World screwworm return, Mexico and United States

`screwworm-north-america-2024` · biological · started 2024-11 · confidence medium

A flesh-eating fly eradicated decades ago spread north through Mexico; the US closed its border to Mexican cattle, and cases reached Texas in June 2026.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.13B | $1.78B | $2.84B |
| Loss to society | $772M | $1.24B | $1.92B |
| Loss to those harmed, lives and injuries priced | $1.13B | $1.78B | $2.84B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Cattle that could not cross the border: business_interruption | 715.3 | 1,082.6 | 1,836.5 | 0.5 | calculated |
| 2 | Treatment and inspection of herds: response_cleanup | 150.8 | 290.0 | 493.0 | 1 | calculated |
| 3 | Sterile flies, surveillance and control: response_cleanup | 263.9 | 405.0 | 506.5 | 1 | calculated |

### 1. Cattle that could not cross the border

Mexican ranchers' loss while the US border was closed: $2.8B of cattle that were not exported (Mexican Meat Council), times 40 percent, because calves lost up to half of their value but were still sold in Mexico. Low uses the council's figure for May 2026, $1.85B. High is the standard range. US feedlots that ran short of cattle are not included, because no figure was found. Share 0.5: part is a lower price that Mexican buyers gained.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `exports_missed_may_2026 * loss_share` | 740,000,000 | 740,000,000 |
| central | `exports_missed * loss_share` | 1,120,000,000 | 1,120,000,000 |
| high | `exports_missed * loss_share * range_estimate_high` | 1,904,000,000 | 1,900,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

### 2. Treatment and inspection of herds

Treatment, inspection and papers for cattle that were moved inside Mexico: about 3bn pesos in the 13 months to December 2025 (national cattle growers' association), carried forward to December 2026 at the same cost a month. Low is the published amount alone. High is the standard range. Treatment on US farms is not included.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `treatment_pesos / fx("MXN", 2025)` | 155,945,352 | 156,000,000 |
| central | `treatment_pesos * months_all / months_treated / fx("MXN", 2025)` | 299,894,907 | 300,000,000 |
| high | `treatment_pesos * months_all / months_treated / fx("MXN", 2025) * range_estimate_high` | 509,821,342 | 510,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

### 3. Sterile flies, surveillance and control

Release of sterile flies, surveillance and control. The US committed $999M to May 2026, of which $726M is a new fly factory that is left out, so $273M (Congressional Research Service). The operation of the Mexican government cost 1.13bn pesos in its first ten months and is carried forward to December 2026 at the same cost a month, about $147M. Low is the US part alone. High is the standard range for spending that was booked.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `us_obligations - us_factory` | 272,827,868 | 273,000,000 |
| central | `us_obligations - us_factory + mexican_state_pesos * months_all / months_state / fx("MXN", 2025)` | 419,416,498 | 419,000,000 |
| high | `(us_obligations - us_factory + mexican_state_pesos * months_all / months_state / fx("MXN", 2025)) * range_reported_high` | 524,270,623 | 524,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `exports_missed` | 2,800,000,000 | USD | [Mexican Meat Council (Comecarne), via Bloomberg, 2026](https://www.farmprogress.com/cattle-news/screwworm-costs-mexican-ranchers-2-8b-as-u-s-cattle-ban-continues) “estimates the value of lost cattle exports at nearly $2.8 billion” Since November 2024. Gross: most animals were sold in Mexico. |
| `loss_share` | 0.4 | share | **Our judgement.** Calves lost up to half of their value but were still sold. |
| `us_obligations` | 999,233,837 | USD | [Congressional Research Service, R49124, 2026](https://www.congress.gov/crs-product/R49124) “Total obligations \| $54,343,922 \| $119,100,025 \| $825,789,890 \| $999,233,837” Fiscal 2024 to May 2026. |
| `us_factory` | 726,405,969 | USD | [Congressional Research Service, R49124, 2026](https://www.congress.gov/crs-product/R49124) “Moore Air Base Production Facility Construction \| $726,405,969” |
| `exports_missed_may_2026` | 1,850,000,000 | USD | [Mexican Meat Council (Comecarne), via La Silla Rota, 19 May 2026](https://lasillarota.com/negocios/2026/5/19/gusano-barrenador-deja-perdidas-por-1850-mdd-mexico-tras-cierre-fronterizo-de-eu-al-ganado-600003.html) “se han dejado de captar alrededor de mil 850 millones de dólares” 1.8 million animals from November 2024 to May 2026. |
| `treatment_pesos` | 3,000,000,000 | MXN | [National cattle growers (CNOG), via Diario de Yucatán, 27 December 2025](https://www.yucatan.com.mx/mexico/2025/12/27/plaga-del-gusano-barrenador-golpea-a-la-ganaderia-con-perdidas-por-15-mil-mdp.html) More than 2.2 million animals moved inside Mexico, 1,200 to 2,000 pesos each for treatment, inspection and papers. Thirteen months to December 2025. |
| `months_treated` | 13 | months | **Our judgement.** December 2024 to December 2025. |
| `months_all` | 25 | months | **Our judgement.** December 2024 to December 2026, at the same cost a month. |
| `mexican_state_pesos` | 1,128,000,000 | MXN | [Vanguardia, 2025](https://vanguardia.com.mx/coahuila/1-mil-128-millones-ha-costado-hasta-ahora-el-combate-al-gusano-barrenador-del-ganado-JJ17695048) Federal operation in Mexico, November 2024 to August 2025. More than 1,128 million. The page itself could not be read. |
| `months_state` | 10 | months | **Our judgement.** November 2024 to August 2025. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Cattle that could not cross the border | About 40 percent of the value of missed exports is counted. | The animals were sold in Mexico at lower prices or fattened there. | Count the missed exports in full. | +$1.62B |
| Cattle that could not cross the border | Half is a loss to society. | Part is a lower price that Mexican buyers gained. |  |  |
| Sterile flies, surveillance and control | The new fly factory in Texas is left out. | It is mostly prevention. | Count US spending without the factory and nothing for Mexico. *Disputed:* A reviewer would also separate surveillance and preventive work from the response. | −$141M |
| the whole record | The forecast of $1.8B for an outbreak across Texas is not used. | It is a scenario scaled from the 1970s. By 19 December 2026 there were 311 confirmed animal cases in the US. |  |  |

## Lives and injuries

Deaths: not known (low / central / high). Human cases have occurred; not compiled.

Serious injuries: not known (low / central / high). No count compiled.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The border began to reopen in stages from August 2026. Listed under natural cause because no release or breach has been shown.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Mexican Meat Council (Comecarne), via Bloomberg](https://www.farmprogress.com/cattle-news/screwworm-costs-mexican-ranchers-2-8b-as-u-s-cattle-ban-continues) | business_interruption | USD 2,800,000,000 (2026) | Value of cattle not exported since November 2024. Gross: most animals were sold in Mexico at lower prices or fattened there, and Mexican beef exports to the US rose more than 10%. The same group said $1.8B in May 2026. |
| [USDA, potential loss in Texas](https://texasfarmbureau.org/usda-expands-sterile-fly-dispersal-area-to-combat-nws/) | predicted_loss | USD 1,800,000,000 (2024) | A yearly scenario for a full Texas outbreak, scaled from the 1970s. Not a measured loss: 311 US animal cases were confirmed by 19 December 2026. |
| [Congressional Research Service R49124](https://www.congress.gov/crs-product/R49124) | mitigation_pre | USD 1,000,000,000 (2026) | US spending from fiscal 2024 to May 2026: $726M of it is a new sterile-fly factory in Texas. Mostly prevention. |
