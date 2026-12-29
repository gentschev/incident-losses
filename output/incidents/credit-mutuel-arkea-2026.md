# Crédit Mutuel Arkéa instant-payment heist

`credit-mutuel-arkea-2026` · ai_automation · started 2026-11-01 · confidence low

Attackers entered through a service provider and pushed about €100M out by instant payments.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $54.6M | $109M | $240M |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $54.6M | $109M | $240M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Money taken by instant payments: victim_financial_loss | 54.6 | 109.2 | 240.3 | 0 | adopted |

### 1. Money taken by instant payments

The bank's own figure of about 100 million euros. Recovery is under way with no amount published, so low allows for half. High is the 220 million the Paris prosecutor first gave and then called uncertain.

| | Formula | Gives | Stored, EUR of 2026 |
|---|---|---|---|
| low | `bank_figure * low_share_not_recovered` | 50,000,000 | 50,000,000 |
| central | `bank_figure` | 100,000,000 | 100,000,000 |
| high | `prosecutor_first` | 220,000,000 | 220,000,000 |

To 2025 US dollars: divide by 0.885 EUR for a dollar, then multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `bank_figure` | 100,000,000 | EUR | [BFM / AFP interview with chairman](https://www.bfmtv.com/crypto/le-douteux-honneur-d-etre-la-premiere-banque-francaise-attaquee-avec-succes-le-patron-du-credit-mutuel-arkea-raconte-le-casse-informatique-a-100-millions-d-euros_AD-202611130373.html) “une centaine de millions d'euros” The bank's own estimate before final recovery. |
| `low_share_not_recovered` | 0.5 | share | **Our judgement.** Recovery is under way with no amount published, so low allows for half. |
| `prosecutor_first` | 220,000,000 | EUR | [Le Monde, 21 December 2026, on the Paris prosecutor](https://www.lemonde.fr/societe/article/2026/12/21/neuf-personnes-mises-en-examen-apres-la-cyberattaque-au-credit-mutuel-arkea-pour-un-prejudice-estime-a-une-centaine-de-millions-d-euros_6823843_3224.html) “Un préjudice de 220 millions d’euros avait été évoqué” The prosecutor then called it not certain. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Money taken by instant payments | The bank's figure of 100 million euros is central, not the prosecutor's 220 million. | The prosecutor called the higher figure not certain. | Use the prosecutor's first figure. | +$131M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Likely also in the cyber set.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [BFM / AFP interview with chairman](https://www.bfmtv.com/crypto/le-douteux-honneur-d-etre-la-premiere-banque-francaise-attaquee-avec-succes-le-patron-du-credit-mutuel-arkea-raconte-le-casse-informatique-a-100-millions-d-euros_AD-202611130373.html) | victim_financial_loss | EUR 100,000,000 (2026) | Bank estimate before final recovery |
