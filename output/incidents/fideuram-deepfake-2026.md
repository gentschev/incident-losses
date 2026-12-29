# Fideuram (Intesa) AI-assisted impersonation fraud

`fideuram-deepfake-2026` · ai_automation · started 2026-02-23 · confidence medium

Fraudsters using AI-assisted messaging took about €95M from Intesa private bank Fideuram; much was recovered.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $39.3M | $43.1M | $45.9M |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $39.3M | $43.1M | $45.9M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Money not recovered: victim_financial_loss | 39.3 | 43.1 | 45.9 | 0 | calculated |

### 1. Money not recovered

ANSA, on the investigation file: of almost 95 million euros taken, 39.5 million is still missing. Low and high use the two amounts of recovered money in Reuters reports, 59 million and 53 million.

| | Formula | Gives | Stored, EUR of 2026 |
|---|---|---|---|
| low | `gross - recovered_high` | 36,000,000 | 36,000,000 |
| central | `still_missing` | 39,500,000 | 39,500,000 |
| high | `gross - recovered_low` | 42,000,000 | 42,000,000 |

To 2025 US dollars: divide by 0.885 EUR for a dollar, then multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `gross` | 95,000,000 | EUR | [Reuters via Euronext](https://live.euronext.com/en/financial-news/ai-messaging-scam-costs-italys-top-bank-intesa-millions-sources-say) “stole €95 million” Gross amount taken. |
| `recovered_low` | 53,000,000 | EUR | [Reuters via Euronext, September 2026](https://live.euronext.com/en/financial-news/ai-messaging-scam-costs-italys-top-bank-intesa-millions-sources-say) “Roughly €53 million was later recovered through cooperation between authorities in China, Portugal and Italy” Two sources familiar with the matter. |
| `recovered_high` | 59,000,000 | EUR | [Reuters via Euronext, September 2026](https://live.euronext.com/en/financial-news/ai-messaging-scam-costs-italys-top-bank-intesa-millions-sources-say) “some €36 million remains missing, the sources said” 95 million less the 36 million still missing. |
| `still_missing` | 39,500,000 | EUR | [ANSA, 25 September 2026](https://www.ansa.it/sito/notizie/cronaca/2026/09/25/truffa-da-395-milioni-allex-capo-di-fideuram-un-indagato_f747847d-aaa5-4f5f-9bee-1d476b6bea1e.html) “quasi 95 milioni, di cui, stando agli atti, ora mancano all’appello, però, solo 39,5 milioni” Amount in the investigation file. |

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Reuters via Euronext](https://live.euronext.com/en/financial-news/ai-messaging-scam-costs-italys-top-bank-intesa-millions-sources-say) | victim_financial_loss | EUR 95,000,000 (2026) | Gross stolen |
