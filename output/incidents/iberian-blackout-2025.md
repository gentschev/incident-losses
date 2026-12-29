# Iberian blackout

`iberian-blackout-2025` · power_infrastructure · started 2025-04-28 · confidence medium

Overvoltage cascade blacked out mainland Spain and Portugal.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $537M | $596M | $2.29B |
| Loss to society | $537M | $596M | $2.29B |
| Loss to those harmed, lives and injuries priced | $553M | $636M | $4.78B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Net lost output, Spain and Portugal: output_loss | 536.7 | 595.5 | 2,293.9 | 1 | calculated |

### 1. Net lost output, Spain and Portugal

Spain: net cost of about EUR 415 million after catching up (Economy Ministry). Portugal: EUR 75 million to 150 million, central EUR 112 million (Forum para a Competitividade). Low uses under EUR 400 million for Spain (CaixaBank Research). High is the employers' gross EUR 1.6 billion for Spain, with Portugal added in the same proportion as in the net figures. The net figures allow for output made up later.

| | Formula | Gives | Stored, EUR of 2025 |
|---|---|---|---|
| low | `spain_low + portugal_low` | 475,000,000 | 475,000,000 |
| central | `spain_net + mean(portugal_low, portugal_high)` | 527,500,000 | 527,000,000 |
| high | `spain_gross * (1 + mean(portugal_low, portugal_high) / spain_net)` | 2,033,734,940 | 2,030,000,000 |

To 2025 US dollars: divide by 0.885 EUR for a dollar, then multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `spain_net` | 415,000,000 | EUR | [Spain Economy Ministry (Spain in English)](https://www.spainenglish.com/2026/11/16/repsol-seeks-e120-million-from-power-companies-over-iberian-blackout/) “make last year’s blackout information public. Spain’s Economy Ministry put the net cost to the Spanish economy at around” |
| `spain_low` | 400,000,000 | EUR | [CaixaBank Research, via Spain in English](https://www.spainenglish.com/2026/11/16/repsol-seeks-e120-million-from-power-companies-over-iberian-blackout/) “CaixaBank Research estimated the net impact at under €400 million” An upper bound, used here as the low value. |
| `portugal_low` | 75,000,000 | EUR | [Forum para a Competitividade, via Publico](https://www.publico.pt/2025/05/08/economia/noticia/economia-afundou-dia-apagao-mostra-banco-portugal-2132349) “do segundo trimestre entre 0,1% e 0,2%”, o que, a preços de mercado, corresponde a 75 e 150 milhões de euros” |
| `portugal_high` | 150,000,000 | EUR | [Forum para a Competitividade, via Publico](https://www.publico.pt/2025/05/08/economia/noticia/economia-afundou-dia-apagao-mostra-banco-portugal-2132349) “do segundo trimestre entre 0,1% e 0,2%”, o que, a preços de mercado, corresponde a 75 e 150 milhões de euros” |
| `spain_gross` | 1,600,000,000 | EUR | [CEOE employers (Reuters)](https://www.spainenglish.com/2026/11/16/repsol-seeks-e120-million-from-power-companies-over-iberian-blackout/) “around €1.6 billion” |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Net lost output, Spain and Portugal | Net figures, after output made up later, are central. The gross employer figure is only the high. | Net figures measure lost output after catching up. | Use the gross figure. | +$1.7B |

## Lives and injuries

Deaths: 8 / 8 / 175 (low / central / high). reported deaths; excess-mortality study gives +167 (28-300) in Spain

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Excess deaths are a model estimate (Nature Communications 2026).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Spain Economy Ministry (Spain in English)](https://www.spainenglish.com/2026/11/16/repsol-seeks-e120-million-from-power-companies-over-iberian-blackout/) | total_economic | EUR 415,000,000 (2025) | Net cost about €415M, down from an initial estimate of up to €800M. CaixaBank under €400M. |
| [CEOE employers (Reuters)](https://www.spainenglish.com/2026/11/16/repsol-seeks-e120-million-from-power-companies-over-iberian-blackout/) | business_interruption | EUR 1,600,000,000 (2025) | Gross direct business cost. |
| [RBC (via EPRINC)](https://eprinc.org/wp-content/uploads/2025/06/EPRINC-Chart2025-22-IberianPowerFailure.pdf) | total_economic | EUR 3,400,000,000 (2025) | Early bank estimate €2.25-4.5B. |
| [Morningstar DBRS (Reinsurance News)](https://www.reinsurancene.ws/iberian-peninsula-power-outage-could-drive-insured-losses-of-e300m/) | insured | EUR 300,000,000 (2025) | Insured upper figure. |
| [Forum para a Competitividade, via Publico](https://www.publico.pt/2025/05/08/economia/noticia/economia-afundou-dia-apagao-mostra-banco-portugal-2132349) | gdp_output | EUR 75,000,000 to 150,000,000 (2025) | Portugal only, 0.1 to 0.2 percent of one quarter's output, after catching up. |
