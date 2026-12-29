# Albanian pyramid schemes

`albania-pyramid-schemes-1997` · fraud · started 1997-01 · confidence low

Investment schemes that took in about half the country's yearly output collapsed, setting off riots and a near civil war.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.47B | $2.24B | $3.96B |
| Loss to society | $195M | $384M | $883M |
| Loss to those harmed, lives and injuries priced | $3.55B | $12.3B | $32.3B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Deposits not returned: victim_financial_loss | 1,272.6 | 1,851.4 | 3,078.8 | 0 | calculated |
| 2 | Output lost in the unrest: output_loss | 195.0 | 383.8 | 882.6 | 1 | calculated |
| 3 | Property destroyed in the unrest: property_damage | not measured | not measured | not measured | 1 |  |
| 4 | Lawyers and administration: legal_admin | not measured | not measured | not measured | 1 |  |

### 1. Deposits not returned

Eight schemes owed $1,708 million (IMF, 1999). In the two whose bank accounts were seized $167 million was not returned. Of the rest, 56% is taken as principal, the share found in the largest scheme, less $15 million recovered. High counts promised interest. Low is the same calculation with the $1.2 billion that the schemes owed in November 1996.

| | Formula | Gives | Stored, USD of 1996 |
|---|---|---|---|
| low | `(owed_xhafferi + owed_populli - (assets_xhafferi + assets_populli) / lek_per_dollar) + vefa_principal / (vefa_principal + vefa_interest) * (owed_november - owed_xhafferi - owed_populli) - recovered` | 619,659,166 | 620,000,000 |
| central | `(owed_xhafferi + owed_populli - (assets_xhafferi + assets_populli) / lek_per_dollar) + vefa_principal / (vefa_principal + vefa_interest) * (owed_all - owed_xhafferi - owed_populli) - recovered` | 901,881,389 | 902,000,000 |
| high | `owed_all - (assets_xhafferi + assets_populli) / lek_per_dollar - recovered` | 1,501,881,389 | 1,500,000,000 |

To 2025 US dollars: multiply by 2.0526 (US consumer prices).

### 2. Output lost in the unrest

Output fell about 7% in 1997, mostly because of the unrest (IMF), on output of $2.67 billion. Low: half of the fall. High adds growth of 9% that did not happen (our judgement).

| | Formula | Gives | Stored, USD of 1996 |
|---|---|---|---|
| low | `0.5 * fall * owed_all / owed_share_of_output` | 93,406,250 | 95,000,000 |
| central | `fall * owed_all / owed_share_of_output` | 186,812,500 | 187,000,000 |
| high | `(fall + growth_missed) * owed_all / owed_share_of_output` | 427,000,000 | 430,000,000 |

To 2025 US dollars: multiply by 2.0526 (US consumer prices).

### 3. Property destroyed in the unrest

Buildings, stores and public property destroyed in the unrest. No figure was found.

### 4. Lawyers and administration

The cost of courts, lawyers and liquidators was not looked up. The other large frauds have such a row, so this total is a little too low beside them.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `owed_all` | 1,708,000,000 | USD | [IMF Working Paper 99/98 (Jarvis), table 2](https://www.imf.org/external/pubs/ft/wp/1999/wp9998.pdf) “Totals \| \| \| 1,687,000 \| 177,122 \| 27,453 \| 1,708” Owed by eight schemes at the collapse, with promised interest. |
| `owed_xhafferi` | 297,000,000 | USD | [IMF Working Paper 99/98 (Jarvis), table 2](https://www.imf.org/external/pubs/ft/wp/1999/wp9998.pdf) “1,188,000 \| 30,833 \| 16,033 \| 297 \| 250” Principal owed by the Xhafferi scheme. |
| `owed_populli` | 61,000,000 | USD | [IMF Working Paper 99/98 (Jarvis), table 2](https://www.imf.org/external/pubs/ft/wp/1999/wp9998.pdf) “304,000 \| 6,310 \| 3,786 \| 61 \| 200” Principal owed by the Populli scheme. |
| `assets_xhafferi` | 16,033,000,000 | ALL | [IMF Working Paper 99/98 (Jarvis), table 2](https://www.imf.org/external/pubs/ft/wp/1999/wp9998.pdf) “1,188,000 \| 30,833 \| 16,033 \| 297 \| 250” Bank accounts of the Xhafferi scheme, seized and returned. |
| `assets_populli` | 3,786,000,000 | ALL | [IMF Working Paper 99/98 (Jarvis), table 2](https://www.imf.org/external/pubs/ft/wp/1999/wp9998.pdf) “304,000 \| 6,310 \| 3,786 \| 61 \| 200” Bank accounts of the Populli scheme, seized and returned. |
| `lek_per_dollar` | 103.7 | ALL per USD | [IMF Working Paper 99/98 (Jarvis), table 2](https://www.imf.org/external/pubs/ft/wp/1999/wp9998.pdf) “The exchange rate at December 1996 was 103.7 leks to US$1.” |
| `vefa_principal` | 250,000,000 | USD | [IMF Working Paper 99/98 (Jarvis), table 2](https://www.imf.org/external/pubs/ft/wp/1999/wp9998.pdf) “liabilities, excluding some US$200 million in accrued interest, amounted to US$250 million” Owed by VEFA, the largest scheme, without 200 million dollars of accrued interest. |
| `vefa_interest` | 200,000,000 | USD | [IMF Working Paper 99/98 (Jarvis), table 2](https://www.imf.org/external/pubs/ft/wp/1999/wp9998.pdf) “liabilities, excluding some US$200 million in accrued interest, amounted to US$250 million” Accrued interest of VEFA. |
| `recovered` | 15,000,000 | USD | [IMF Working Paper 99/98 (Jarvis)](https://www.imf.org/external/pubs/ft/wp/1999/wp9998.pdf) “have been able to realize so far (about US$15 million)” Recovered by the administrators of the other schemes. |
| `owed_share_of_output` | 0.64 | share of output in 1996 | [IMF Working Paper 99/98 (Jarvis)](https://www.imf.org/external/pubs/ft/wp/1999/wp9998.pdf) Gives output of 2.67 billion dollars. |
| `fall` | 0.07 | share of output | [IMF, Finance and Development (Jarvis)](https://www.imf.org/external/pubs/ft/fandd/2000/03/jarvis.htm) “Output fell by about 7 percent in 1997, with most of the decline being due” Fall in output in 1997, mostly because of the unrest. |
| `growth_missed` | 0.09 | share of output | **Our judgement.** Growth of 9 percent that did not happen in 1997. The assumption that it would have continued is ours. |
| `owed_november` | 1,200,000,000 | USD | [Bezemer 2001, quoted by a review of Albania since 1997](https://hrcak.srce.hr/file/262691) “the total value of pyramid deposits was estimated to amount to US$ 1.2 billion or some 50% of GDP” Before the last months, in which the schemes promised much higher interest. The IMF gives the same amount for November 1996. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Deposits not returned | Promised interest is left out. The principal share of the largest scheme is applied to the other schemes. | Promised interest was never paid in. Only VEFA's table separates it. | Count everything the schemes owed. | +$1.23B |
| Output lost in the unrest | All of the 7 percent fall is put down to the collapse of the schemes. | The IMF says that the fall was mostly because of the unrest, and the unrest followed the collapse. | Count half of the fall. | −$192M |
| Property destroyed in the unrest | The row is left blank. | No figure was found. |  |  |
| Deposits not returned | Nothing in this row counts as a loss to society. | Depositors' money went to other depositors and to the owners of the schemes. |  |  |

## Lives and injuries

Deaths: 1000 / 2000 / 2000 (low / central / high). 'some 2,000 people were killed' in the unrest that followed (IMF). Low is our allowance for deaths with other causes.

Serious injuries: not known (low / central / high). Not known. Many people were hurt in the unrest of 1997, but no count was read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The unrest that followed cost output, which is counted here, and property, for which no figure was found. Part of what depositors were owed was promised interest and is left out. Dated by when it was found or collapsed; the conduct began in 1996.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [IMF, Finance and Development (Jarvis)](https://www.imf.org/external/pubs/ft/fandd/2000/03/pdf/jarvis.pdf) | victim_financial_loss | USD 1,200,000,000 (1996) | Face value owed, including promised interest of up to several times the deposit, so well above money paid in. |
| [IMF Working Paper 99/98 (Jarvis)](https://www.imf.org/external/pubs/ft/wp/1999/wp9998.pdf) | other | USD 1,708,000,000 (1996) | Owed by eight schemes at the collapse, in millions, with promised interest. Equal to 64% of output in 1996. |
