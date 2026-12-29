# Air India 182 bombing

`air-india-182-1985` · terrorism_cbrn · started 1985-06-23 · confidence medium

A suitcase bomb loaded in Canada destroyed a Boeing 747; a linked bomb killed two baggage handlers in Tokyo.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $428M | $516M | $651M |
| Loss to society | $428M | $516M | $651M |
| Loss to those harmed, lives and injuries priced | $1.12B | $2.18B | $5.34B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Aircraft hull: property_damage | 239.4 | 299.3 | 374.1 | 1 | adjusted |
| 2 | Police investigation and sea search: response_cleanup | 108.9 | 136.1 | 170.1 | 1 | adjusted |
| 3 | Criminal trial: legal_admin | 78.7 | 78.7 | 98.3 | 1 | adopted |
| 4 | Payments to families, shown beside: death_injury_compensation (beside the loss, not added) | 58.3 | 69.7 | 87.2 | 0 | calculated |
| 5 | Lawyers and administration: legal_admin | 0.6 | 2.1 | 8.7 | 1 | calculated |

### 1. Aircraft hull

Hull insurance of about $100M (New York Times; Financial Times gives the same). Only the insured value is known, so it stands for market value. Low and high are the standard range for booked costs.

| | Formula | Gives | Stored, USD of 1985 |
|---|---|---|---|
| low | `hull_insurance * range_reported_low` | 80,000,000 | 80,000,000 |
| central | `hull_insurance` | 100,000,000 | 100,000,000 |
| high | `hull_insurance * range_reported_high` | 125,000,000 | 125,000,000 |

To 2025 US dollars: multiply by 2.9930 (US consumer prices).

### 2. Police investigation and sea search

Judgement: police investigation: over C$80M (Globe and Mail) to C$100M (Maclean's). Central is C$90M plus C$10M, our allowance in 2005 prices for the 1985 sea search and salvage, on which Canada said it spent a few million dollars. Low is the C$80M alone. High is the standard range for booked costs.

| | Formula | Gives | Stored, CAD of 2005 |
|---|---|---|---|
| low | `police_low` | 80,000,000 | 80,000,000 |
| central | `mean(police_low, police_top) + search_allowance` | 100,000,000 | 100,000,000 |
| high | `(mean(police_low, police_top) + search_allowance) * range_reported_high` | 125,000,000 | 125,000,000 |

To 2025 US dollars: divide by 1.211 CAD for a dollar, then multiply by 1.6485 (US consumer prices).

### 3. Criminal trial

Criminal trial of two accused, C$57.8M (Attorney General of British Columbia, in the Globe and Mail). High is the standard range for booked costs; earlier trials of another man are not in the figure. The 2006-10 public inquiry is left out.

| | Formula | Gives | Stored, CAD of 2005 |
|---|---|---|---|
| low | `trial_cost` | 57,800,000 | 57,800,000 |
| central | `trial_cost` | 57,800,000 | 57,800,000 |
| high | `trial_cost * range_reported_high` | 72,250,000 | 72,200,000 |

To 2025 US dollars: divide by 1.211 CAD for a dollar, then multiply by 1.6485 (US consumer prices).

### 4. Payments to families, shown beside

About $75,000 for each of 329 people aboard, $24.7M, plus the C$7.9M goodwill payment of 2011, which is $4.8M in 1991 prices. Low leaves the goodwill payment out. High is the standard range for booked costs.

| | Formula | Gives | Stored, USD of 1991 |
|---|---|---|---|
| low | `average_payment * people_aboard` | 24,675,000 | 24,675,000 |
| central | `payments_total` | 29,510,087 | 29,500,000 |
| high | `payments_total * range_reported_high` | 36,887,609 | 36,900,000 |

To 2025 US dollars: multiply by 2.3639 (US consumer prices).

### 5. Lawyers and administration

Lawyers and administration: 3 percent (1 to 10) of the payments to victims, the rate for settlements outside US injury suits.

| | Formula | Gives | Stored, USD of 1991 |
|---|---|---|---|
| low | `legal_other_low * average_payment * people_aboard` | 246,750 | 246,750 |
| central | `legal_other_central * payments_total` | 885,303 | 885,000 |
| high | `legal_other_high * payments_total * range_reported_high` | 3,688,761 | 3,690,000 |

To 2025 US dollars: multiply by 2.3639 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `hull_insurance` | 100,000,000 | USD | [New York Times](https://www.nytimes.com/1985/06/25/business/large-claim-seen-from-plane-crash.html) “So-called hull insurance on the value of the Boeing 747 aircraft and equipment amounted to about $100 million” |
| `police_low` | 80,000,000 | CAD | [Globe and Mail](https://www.theglobeandmail.com/news/national/air-india-trial-cost-almost-60-million/article18254128/) “police investigation of well over $80M” The wording of the quote is our summary of the page. |
| `police_top` | 100,000,000 | CAD | [Maclean's, police investigation](https://thecanadianencyclopedia.ca/index.php/en/article/air-india-trial-ends-in-acquittal) “two-decade, $100-million RCMP investigation” |
| `search_allowance` | 10,000,000 | CAD | **Our judgement.** Our allowance in 2005 prices for the 1985 sea search and salvage, on which Canada said it spent a few million dollars. |
| `trial_cost` | 57,800,000 | CAD | [Globe and Mail, trial and investigation cost](https://www.theglobeandmail.com/news/national/air-india-trial-cost-almost-60-million/article18254128/) “Total expenditures of the Air-India trial were $57.8-million.” |
| `average_payment` | 75,000 | USD a person | [Globe and Mail](https://www.theglobeandmail.com/news/politics/ottawa-talks-compensation-with-air-india-families-but-no-offer-yet/article1215415/) “the average payment was $75,000 (U.S.) for each person killed” |
| `people_aboard` | 329 | people | [Swiss Re, via Insurance Information Institute table](https://www-legacy.iii.org/table-archive/21423) “Air India Boeing 747 \| 249 \| 329” |
| `goodwill_2011` | 7,900,000 | CAD | [Toronto Star, goodwill payment](https://www.thestar.com/news/gta/families-of-air-india-victims-upset-over-payout/article_9adf34d3-8717-53f3-bea8-785f242e402a.html) “The $7.9 million payment for victims of the terrorist attack” Paid by the Canadian government in 2011. |
| `payments_total` | 29,510,087 | USD | `average_payment * people_aboard + goodwill_2011 / fx("CAD", 2011) * cpi(2011, 1991)` Payments of about 1991 plus the goodwill payment of 2011 in 1991 prices. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Aircraft hull | The insured value stands for market value. | Only the insured value is known. |  |  |
| Criminal trial | The 2006 to 2010 public inquiry is left out. | No reason on record. |  |  |

## Lives and injuries

Deaths: 331 / 331 / 331 (low / central / high). 329 aboard and two at Narita (Globe and Mail).

Serious injuries: 0 / not known / not known (low / central / high). Nobody aboard survived. People were also hurt in Tokyo; the number in hospital was not found.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The earlier output_loss of $20M was an assumption with no evidence and is removed. Investigating and trying the case cost more than the aircraft, and both defendants were acquitted.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Globe and Mail, trial and investigation cost](https://www.theglobeandmail.com/news/national/air-india-trial-cost-almost-60-million/article18254128/) | response_cleanup | CAD 138,000,000 (2005) | Dollar amount worked out by us from the source. Trial $57.8M plus police investigation of well over $80M (our sum). Excludes the 2006-10 public inquiry and victims' payments. |
| [Swiss Re, via Insurance Information Institute table](https://www-legacy.iii.org/table-archive/21423) | insured | USD 249,000,000 (2021) | Insured loss in 2021 dollars, roughly $100M at the time. |
| [New York Times](https://www.nytimes.com/1985/06/25/business/large-claim-seen-from-plane-crash.html) | insured | USD 100,000,000 (1985) | Hull insurance: aircraft and equipment, no liability. |
| [Maclean's, police investigation](https://thecanadianencyclopedia.ca/index.php/en/article/air-india-trial-ends-in-acquittal) | response_cleanup | CAD 100,000,000 (2005) | Police investigation over two decades. The Globe and Mail says well over $80M. |
| [Globe and Mail, average settlement](https://www.theglobeandmail.com/news/politics/ottawa-talks-compensation-with-air-india-families-but-no-offer-yet/article1215415/) | settlement_compensation | USD 24,675,000 (1991) | Our multiplication: average of $75,000 for each of the 329 people aboard. Settled between 1985 and 1991. |
| [Toronto Star, goodwill payment](https://www.thestar.com/news/gta/families-of-air-india-victims-upset-over-payout/article_9adf34d3-8717-53f3-bea8-785f242e402a.html) | settlement_compensation | CAD 7,900,000 (2011) | Later goodwill payment by the Canadian government. |
