# Spectre and Meltdown processor flaws

`spectre-meltdown-2018` · cyber · started 2018-01-03 · confidence low

Design flaws in nearly all modern processors allowed data to leak between programs. Patches slowed some workloads. No significant real-world theft using them has been documented in the sources read.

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

Deaths: 0 / 0 / 0 (low / central / high). None attributed

Serious injuries: 0 / 0 / 0 (low / central / high). None attributed

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

EVIDENCE ON WHY: attacks are difficult and easier routes exist, which favours overestimation of the practical threat; patches and browser changes also closed the easiest paths. Early reports of a 30% slowdown were extreme cases; Datadog measured under 1% on average (via RedMonk). Intel told investors on 25 January 2018 that it did not 'expect any material impact of this security exploit on our spending or product cost'. RedMonk wrote: 'It’s not feasible to assign a specific industry-wide dollar value'. The $100 figure is a unit cost kept only because nothing better exists.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [RedMonk](https://redmonk.com/rstephens/2018/02/09/cost-of-meltdown-spectre/) | mitigation_post | USD 100 (2018) | Added monthly cloud cost for one four-node database at an 11% slowdown. An illustration per unit; the author says an industry-wide figure is not feasible. Do not aggregate. |
