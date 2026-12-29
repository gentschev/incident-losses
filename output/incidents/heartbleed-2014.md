# Heartbleed (OpenSSL memory leak)

`heartbleed-2014` · cyber · started 2014-04-07 · confidence low

A flaw in OpenSSL exposed the memory of a large share of secure web servers. The response was a rushed global patch and certificate replacement. Few confirmed thefts followed.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | no figure | no figure | no figure |
| Loss to society | no figure | no figure | no figure |
| Loss to those harmed, lives and injuries priced | no figure | no figure | no figure |

### 1. Response to confirmed intrusions

The few confirmed intrusions, including the shutdown of tax filing at the Canada Revenue Agency. No source gives a figure; the earlier $50 million was our allowance. Patching elsewhere is mitigation and is excluded.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Response to confirmed intrusions | Patching and certificate replacement are not counted. | They are mitigation. |  |  |
| Response to confirmed intrusions | Left unmeasured. | No source gives a figure; the earlier $50 million was our allowance. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). None attributed

Serious injuries: 0 / 0 / 0 (low / central / high). None attributed

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

EVIDENCE ON WHY: mitigation is plausible (fix published the same day as disclosure, major sites patched within days) but realised loss is also poorly observed, because exploitation left no trace in logs. Security Magazine a month later knew of only one published breach. Low observed loss is partly low observability.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [eWeek (Kerner)](https://www.eweek.com/security/heartbleed-ssl-flaw-s-true-cost-will-take-time-to-tally/) | mitigation_post | USD 500,000,000 (2014) | Forecast. total cost of patching and certificate replacement. No method: it borrows the 2001 cost figure for the Nimda worm. The author repeated it a year later without new evidence. Trust it very little. |
| [Cloudflare](https://blog.cloudflare.com/the-hard-costs-of-heartbleed/) | mitigation_post | USD 400,000 (2014) | Extra monthly bandwidth for one certificate authority to publish revocations. A measured traffic volume priced at an assumed rate. Shown as the only bottom-up number found. |
