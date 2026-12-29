# Arup deepfake video-call fraud

`arup-deepfake-2024` · ai_automation · started 2024-01 · confidence high

An employee was tricked by deepfaked colleagues on a video call into sending HK$200M.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $26.3M | $26.3M | $26.3M |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $26.3M | $26.3M | $26.3M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Money sent to fraudsters: victim_financial_loss | 26.3 | 26.3 | 26.3 | 0 | adopted |

### 1. Money sent to fraudsters

Amount sent; no recovery reported.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `sent` | 25,600,000 | 25,600,000 |
| central | `sent` | 25,600,000 | 25,600,000 |
| high | `sent` | 25,600,000 | 25,600,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `sent` | 25,600,000 | USD | [South China Morning Post](https://www.scmp.com/news/hong-kong/law-and-crime/article/3263151/uk-multinational-arup-confirmed-victim-hk200-million-deepfake-scam-used-digital-version-cfo-dupe) “HK$200 million (US$25.6 million)” HK$200 million. No recovery reported. |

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
| [South China Morning Post](https://www.scmp.com/news/hong-kong/law-and-crime/article/3263151/uk-multinational-arup-confirmed-victim-hk200-million-deepfake-scam-used-digital-version-cfo-dupe) | victim_financial_loss | USD 25,600,000 (2024) | Gross transfer |
