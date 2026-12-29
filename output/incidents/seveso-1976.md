# Seveso dioxin release

`seveso-1976` · industrial · started 1976-07-10 · confidence medium

A reactor overheated and released dioxin over residential areas, forcing evacuation and decontamination.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $164M | $728M | $1.82B |
| Loss to society | $164M | $728M | $1.82B |
| Loss to those harmed, lives and injuries priced | $167M | $736M | $2.1B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Clean-up, new homes, property and crops: response_cleanup | 157.0 | 707.1 | 1,744.6 | 1 | adopted |
| 2 | Lawyers and claims handling: legal_admin | 7.0 | 20.9 | 70.9 | 1 | calculated |

### 1. Clean-up, new homes, property and crops

Decontamination, new homes, property and crops: the regional forecast of 121.6B lire (parliamentary commission). Low is losses claimed to May 1978. High is 103B lire of public plus 200B of private settlements. A small part for illness could not be separated.

| | Formula | Gives | Stored, ITL of 1978 |
|---|---|---|---|
| low | `claimed_1978` | 27,272,014,118 | 27,000,000,000 |
| central | `regional_forecast` | 121,635,866,606 | 121,600,000,000 |
| high | `public_settlement + private_settlements` | 303,000,000,000 | 300,000,000,000 |

To 2025 US dollars: divide by 848.7 ITL for a dollar, then multiply by 4.9353 (US consumer prices).

### 2. Lawyers and claims handling

3 percent (1 to 10) of 121.6B lire paid mostly in settlements.

| | Formula | Gives | Stored, ITL of 1978 |
|---|---|---|---|
| low | `legal_other_low * regional_forecast` | 1,216,358,666 | 1,200,000,000 |
| central | `legal_other_central * regional_forecast` | 3,649,075,998 | 3,600,000,000 |
| high | `legal_other_high * regional_forecast` | 12,163,586,661 | 12,200,000,000 |

To 2025 US dollars: divide by 848.7 ITL for a dollar, then multiply by 4.9353 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `claimed_1978` | 27,272,014,118 | ITL | [Italian parliamentary commission of enquiry 1978, translated by IChemE](https://www.icheme.org/media/30814/seveso-report.pdf) “as claimed up to 31 May 1978, amount to 27,272,014,118 lire” |
| `regional_forecast` | 121,635,866,606 | ITL | [Italian parliamentary commission of enquiry 1978, translated by IChemE](https://www.icheme.org/media/30814/seveso-report.pdf) “121,635,866,606 lire” Forecast of the region of Lombardy for compensation, restoration and reclamation. |
| `public_settlement` | 103,000,000,000 | ITL | [Scienza in rete](https://www.scienzainrete.it/articoli/seveso-nube-bosco-leredita-disastro/) “una transazione di circa 103 miliardi di lire” Paid in 1980. |
| `private_settlements` | 200,000,000,000 | ITL | [Scienza in rete](https://www.scienzainrete.it/articoli/seveso-nube-bosco-leredita-disastro/) “per un onere complessivo superiore ai 200 miliardi di lire” More than seven thousand private claims, paid over later years. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Clean-up, new homes, property and crops | The regional forecast of 1978 is the central case and not the money that was paid. | No reason on record. | Use the settlements that were paid. | +$1.05B |
| Clean-up, new homes, property and crops | A small part for illness stays in. | It could not be separated. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). no acute deaths

Serious injuries: 17 / 19 / 193 (low / central / high). 19 children admitted to hospital with burns in the first week. High: all cases of chloracne, a skin disease that healed within six years. The 500 used before had light injuries.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Italian Parliamentary Commission of Enquiry (IChemE translation)](https://www.icheme.org/media/30814/seveso-report.pdf) | total_economic | ITL 121,635,866,606 (1978) | Lombardy region forecast of compensation, restoration and reclamation |
| [Scienza in rete](https://www.scienzainrete.it/articoli/seveso-nube-bosco-leredita-disastro/) | settlement_compensation | ITL 200,000,000,000 (1980) | Private claims settled by Givaudan, over and above the 103bn lire public settlement |
