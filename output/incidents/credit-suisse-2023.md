# Credit Suisse rescue

`credit-suisse-2023` · financial_market · started 2023-03-19 · confidence medium

After years of scandals and a run by depositors, Credit Suisse was sold to UBS over a weekend and its riskiest bonds were written to zero.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $0 | $18.8B | $19.4B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $0 | $18.8B | $19.4B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Bonds written to zero: victim_financial_loss | 0.0 | 18,815.3 | 19,403.2 | 0 | adopted |
| 2 | Wind-down and inquiries: response_cleanup | not measured | not measured | not measured | not known |  |

### 1. Bonds written to zero

Bonds written to zero on 19 March 2023. The gain went to the buyer, UBS. A Swiss court annulled the order in October 2025, but the bonds stay at zero until the Federal Supreme Court rules, and no ruling was published by December 2026. Low is zero in case the bonds are restored.

| | Formula | Gives | Stored, CHF of 2023 |
|---|---|---|---|
| low | `zero_if_restored` | 0 | 0 |
| central | `bonds` | 16,000,000,000 | 16,000,000,000 |
| high | `bonds_court` | 16,500,000,000 | 16,500,000,000 |

To 2025 US dollars: divide by 0.8985 CHF for a dollar, then multiply by 1.0566 (US consumer prices).

### 2. Wind-down and inquiries

Cost of taking the failed bank apart and of the inquiries. UBS reports $14.6 billion of integration expenses to September 2026, but the same work saves it $13.2 billion a year, and the part due to the failure is not known.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `bonds` | 16,000,000,000 | CHF | [swissinfo](https://www.swissinfo.ch/eng/business/swiss-financial-regulator-defends-write-down-of-credit-suisse-at1-bonds/48385266) “worth around CHF16 billion ($17 billion)” Face value. |
| `bonds_court` | 16,500,000,000 | CHF | [finews.asia on the Federal Administrative Court ruling](https://finews.asia/finance/44170-landmark-decision-court-rules-credit-suisse-bond-wipeout-was-unlawful?tmpl=component&format=pdf) “16.5 billion francs” The same bonds. |
| `zero_if_restored` | 0 | CHF | **Our judgement.** A Swiss court annulled the write-off in October 2025. If the Federal Supreme Court agrees, the bonds are restored and the loss is zero. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Bonds written to zero | The write-off counts as a loss although a court annulled it. | The bonds stay at zero until the Federal Supreme Court rules, and no ruling was published by December 2026. | Count nothing until the case is decided. | −$18.8B |
| Bonds written to zero | Nothing counts as a loss to society. | The gain went to the buyer, UBS. |  |  |
| the whole record | The fall in the value of the shares is left out. | It is a fall in market value. |  |  |
| Wind-down and inquiries | The row is left blank. | UBS reports $14.6 billion of integration expenses, but the same work saves it $13.2 billion a year, and the part due to the failure is not known. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: not known (low / central / high). Not assessed.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

No resource-loss estimate was found. Shareholders' loss is a fall in market value and is not included. Laeven and Valencia report 168 billion francs of central bank loans and a 9 billion franc state guarantee, and no fiscal outlays. A Swiss court annulled the write-off in October 2025; appeals were pending in December 2026. Counted as a victims' loss, not a loss of resources.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [swissinfo](https://www.swissinfo.ch/eng/business/swiss-financial-regulator-defends-write-down-of-credit-suisse-at1-bonds/48385266) | victim_financial_loss | CHF 16,000,000,000 (2023) | Face value of additional tier 1 bonds (debt that absorbs losses first) written to zero. The gain went to UBS. |
| [finews.asia on the Federal Administrative Court ruling](https://finews.asia/finance/44170-landmark-decision-court-rules-credit-suisse-bond-wipeout-was-unlawful?tmpl=component&format=pdf) | victim_financial_loss | CHF 16,500,000,000 (2023) | Same bonds. The court held in October 2025 that the write-off lacked a legal basis; the regulator and UBS are appealing. |
| [UBS third quarter 2026 report, integration expenses](https://www.ubs.com/content/dam/assets/cc/investor-relations/quarterlies/2026/3q26/full-report-ubs-group-consolidated-3q26.pdf) | other | USD 14,600,000,000 (2023) | Buys cost savings as well; not counted |
