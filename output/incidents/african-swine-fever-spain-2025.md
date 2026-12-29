# African swine fever in wild boar, Spain

`african-swine-fever-spain-2025` · biological · started 2025-11-28 · confidence low

The virus was found in wild boar near Barcelona after 31 years; no farm was infected, but export bans and falling prices hit Europe's largest pork exporter.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $655M | $1.2B | $1.45B |
| Loss to society | $109M | $109M | $137M |
| Loss to those harmed, lives and injuries priced | $655M | $1.2B | $1.45B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lower prices paid to pig farmers: victim_financial_loss | 546.1 | 1,092.2 | 1,310.7 | 0 | adjusted |
| 2 | Fencing, culling, search and testing: response_cleanup | 109.2 | 109.2 | 136.5 | 1 | adopted |

### 1. Lower prices paid to pig farmers

Pig farmers' loss from lower prices after the export bans. Published range 826M to 1.2bn euros (Netherlands agricultural attache); the farmers' union gives 1,172M to early August 2026 against its own reference price. Central is the middle. Low allows for overproduction and weak demand, which also lowered prices (our judgement). No farm was infected. Buyers in Spain and abroad paid less, so it is a transfer.

| | Formula | Gives | Stored, EUR of 2026 |
|---|---|---|---|
| low | `farmers_loss_low` | 500,000,000 | 500,000,000 |
| central | `mean(published_low, published_high)` | 1,013,000,000 | 1,000,000,000 |
| high | `published_high` | 1,200,000,000 | 1,200,000,000 |

To 2025 US dollars: divide by 0.885 EUR for a dollar, then multiply by 0.9666 (US consumer prices).

### 2. Fencing, culling, search and testing

Fencing, culling of wild boar, search for carcasses and testing. The operation in Catalonia had cost more than 100M euros after one year (Tiempo.com). Low is equal to central because the published figure is a minimum. High is the standard range for a reported cost.

| | Formula | Gives | Stored, EUR of 2026 |
|---|---|---|---|
| low | `operation_cost` | 100,000,000 | 100,000,000 |
| central | `operation_cost` | 100,000,000 | 100,000,000 |
| high | `operation_cost * range_reported_high` | 125,000,000 | 125,000,000 |

To 2025 US dollars: divide by 0.885 EUR for a dollar, then multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `farmers_loss_low` | 500,000,000 | EUR | **Our judgement.** Below the published range. It allows for overproduction and weak demand, which also lowered prices (our judgement). |
| `published_low` | 826,000,000 | EUR | [Netherlands agricultural attaché, one-year review, December 2026](https://www.agroberichtenbuitenland.nl/actueel/nieuws/2026/12/21/one-year-on-spains-ongoing-battle-against-african-swine-fever) “The total economic impact has been estimated at between €826 million and €1.2 billion.” No method given. |
| `published_high` | 1,200,000,000 | EUR | [Netherlands agricultural attaché, one-year review, December 2026](https://www.agroberichtenbuitenland.nl/actueel/nieuws/2026/12/21/one-year-on-spains-ongoing-battle-against-african-swine-fever) “The total economic impact has been estimated at between €826 million and €1.2 billion.” No method given. |
| `union_figure` | 1,172,470,000 | EUR | [Unió de Pagesos (farmers' union), via El País, August 2026](https://elpais.com/espana/catalunya/2026-08-20/unio-de-pagesos-denuncia-que-la-peste-porcina-ha-disparado-las-perdidas-del-sector-1172-millones-en-espana-y-338-millones-en-cataluna.html) “las pérdidas acumuladas estimadas alcanzan los 1.172,47 millones de euros en España” November 2025 to early August 2026, against the union's own reference price. |
| `operation_cost` | 100,000,000 | EUR | [Tiempo.com, one year after the first case, late 2026](https://www.tiempo.com/noticias/actualidad/de-20-jabalies-por-km-cuadrado-a-solo-uno-asi-ha-cambiado-collserola-tras-un-ano-de-peste-porcina-africana.html) “El coste del dispositivo supera los 100 millones de euros” The whole operation in Catalonia in its first year. A minimum. |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lower prices paid to pig farmers | The middle of the published range is used. | The review names no method for either end, and the union assumes that prices would have risen without the disease. | Use the figure of the farmers' union. | +$188M |
| Lower prices paid to pig farmers | It is a loss to farmers and not to society. | No farm was infected, and buyers in Spain and abroad paid less. | Count the part gained by foreign buyers as a loss to Spain. *Disputed:* A reviewer would fix one boundary for who is counted and keep the whole price effect for that group. | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). Does not infect people.

Serious injuries: 0 / 0 / 0 (low / central / high). None.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Nearly all of the loss to those harmed is lower pig prices, which buyers in Spain and abroad gained, so the loss to society is small. Overproduction and weak demand also lowered prices. Spanish authorities investigated a nearby research laboratory as a possible source; preliminary results did not confirm a link (Swine Health Information Center, January 2026).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Unió de Pagesos (farmers' union), via El País](https://elpais.com/espana/catalunya/2026-08-20/unio-de-pagesos-denuncia-que-la-peste-porcina-ha-disparado-las-perdidas-del-sector-1172-millones-en-espana-y-338-millones-en-cataluna.html) | victim_financial_loss | EUR 1,172,000,000 (2026) | Producers' price shortfall against the union's own reference price, November 2025 to early August 2026. Assumes prices would have risen without the disease. Lower pork prices were a gain for buyers, so most of this is a transfer. |
| [Netherlands agricultural attaché, one-year review](https://www.agroberichtenbuitenland.nl/actueel/nieuws/2026/12/21/one-year-on-spains-ongoing-battle-against-african-swine-fever) | total_economic | EUR 1,000,000,000 (2026) | Range of published estimates, no method given. Notes that overproduction and weaker demand also lowered prices. |
| [Anprogapor (pig farmers), via La Vanguardia](https://www.lavanguardia.com/economia/20261122/11689983/ano-peste-porcina-perdidas-caida-exportaciones-trabajadores-erte.html) | victim_financial_loss | EUR 820,000,000 (2026) | Farmers' loss against production cost to October 2026, with 1,000M forecast for the year. Not all of it is due to the disease. |
