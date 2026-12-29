# Cloudbleed (Cloudflare memory leak)

`cloudbleed-2017` · cyber · started 2016-09-22 · confidence low

A bug at a web infrastructure company leaked fragments of customers' private traffic into public pages 1.2 million times. It was fixed within hours of being reported and no abuse was found.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | no figure | no figure | no figure |
| Loss to society | no figure | no figure | no figure |
| Loss to those harmed, lives and injuries priced | no figure | no figure | no figure |

### 1. Investigation, cache purging, password resets

Investigation, cache purging and customer password resets. No source gives a figure; the earlier $5 million was our allowance.

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). None attributed

Serious injuries: 0 / 0 / 0 (low / central / high). None attributed

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

EVIDENCE ON WHY: luck and quick repair. The leak ran for five months before anyone noticed, so mitigation only shortened it. It was triggered 1,242,071 times across up to 6,457 sites. Leaked fragments were random, which limited their use to an attacker. The review found customer cookies but no passwords or card numbers in the pages sampled.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Cloudflare](https://blog.cloudflare.com/quantifying-the-impact-of-cloudbleed/) | other | USD 0 (2017) | REALISED loss reported as nil: no malicious exploitation found. The company assessed itself, had full logs for only ten days and had deleted the rest. |
