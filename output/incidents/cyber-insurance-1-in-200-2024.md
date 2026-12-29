# Insurance models: 1-in-200-year cyber catastrophe

`cyber-insurance-1-in-200-2024` · cyber · started 2024 · confidence medium

Three commercial models run on the same world portfolio of cyber insurance to find the yearly loss expected once in 200 years.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | no figure | no figure | no figure |
| Loss to society | no figure | no figure | no figure |
| Loss to those harmed, lives and injuries priced | no figure | no figure | no figure |

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Insured share of large cyber losses is perhaps 10 to 30 percent, so these insured figures and the Henderson economic range are roughly consistent with each other.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Guy Carpenter, using CyberCube, Cyence and Moody's models](https://www.guycarp.com/content/dam/guycarp-rebrand/insights-images/2025/02/24-402261-GL_MKT_Global_GC_Whitepaper_publish.pdf) | insured | USD 24,100,000,000 (2024) | Insured losses only, at a 1-in-200-year return period: Moody's $20.1 billion, Cyence $24.1 billion, CyberCube $45.6 billion. At 1 in 50 years: $6.7 billion to $24.9 billion. World cyber premiums were about $16.6 billion. The amount shown is the middle model. |
| [Henderson 2026, power-law fit](https://arxiv.org/pdf/2609.07486v1) | total_economic | USD 100,000,000,000 to 250,000,000,000 (2026) | Economic loss from an event 100 times the largest of 2020 to 2024, expected about once in 206 years. Fitted to few events, so very uncertain. |
