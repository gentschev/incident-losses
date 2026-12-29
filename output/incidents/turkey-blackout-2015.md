# Turkey national blackout

`turkey-blackout-2015` · power_infrastructure · started 2015-03-31 · confidence low

Grid separation blacked out most of the country for about nine hours.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $98.6M | $247M | $951M |
| Loss to society | $98.6M | $247M | $951M |
| Loss to those harmed, lives and injuries priced | $98.6M | $247M | $951M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost national output: output_loss | 98.6 | 247.2 | 950.8 | 1 | adjusted |

### 1. Lost national output

A press figure of $700 million counts a full day of national output (Hurriyet Daily News, 2015). Firms made part of it up later. No study measured how much in Turkey. In Spain in 2025 the employers put the gross loss at EUR 1.6 billion and the government put the net loss at EUR 415 million, about a quarter. Central applies that share to the Turkish figure. Low is the standard range for an allowance. High is the full day.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `day_of_output * spain_net / spain_gross * range_allowance_low` | 72,625,000 | 72,600,000 |
| central | `day_of_output * spain_net / spain_gross` | 181,562,500 | 182,000,000 |
| high | `day_of_output` | 700,000,000 | 700,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `day_of_output` | 700,000,000 | USD | [Hürriyet Daily News](https://www.hurriyetdailynews.com/blackout-cost-turkey-over-700-million-80469) “2015-04-01T11:46:00.000Z Author: N/A Highlights: Blackout cost Turkey over $700 million - Latest News - April 01 2015” A chamber head's daily output rule of thumb. |
| `spain_net` | 415,000,000 | EUR | [Spain Economy Ministry (Spain in English)](https://www.spainenglish.com/2026/11/16/repsol-seeks-e120-million-from-power-companies-over-iberian-blackout/) “make last year’s blackout information public. Spain’s Economy Ministry put the net cost to the Spanish economy at around” Iberian blackout record of this data set: net cost after output was made up. |
| `spain_gross` | 1,600,000,000 | EUR | [CEOE employers (Reuters)](https://www.spainenglish.com/2026/11/16/repsol-seeks-e120-million-from-power-companies-over-iberian-blackout/) “around €1.6 billion” Iberian blackout record of this data set: gross figure of the employers. |

Standard values from `data/cost_model.toml`: `range_allowance_low` = 0.4.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost national output | The full day of output is cut to about a quarter. | The figure is gross. The Spanish blackout of 2025 is the only one in this data set with both a gross and a net figure, and the net was about a quarter. | Use the press figure. | +$704M |

## Lives and injuries

Deaths: not known (low / central / high). not sourced

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Hürriyet Daily News](https://www.hurriyetdailynews.com/blackout-cost-turkey-over-700-million-80469) | gdp_output | USD 700,000,000 (2015) | Chamber head's daily-GDP rule of thumb. |
