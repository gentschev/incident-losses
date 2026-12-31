# Bhopal methyl isocyanate leak

`bhopal-1984` · industrial · started 1984-12-02 · confidence low

A toxic gas leak from a Union Carbide pesticide plant killed thousands and injured hundreds of thousands.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $784M | $1.78B | $4.47B |
| Loss to society | $771M | $1.74B | $4.37B |
| Loss to those harmed, lives and injuries priced | $16.8B | $92.6B | $465B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Medical care: health_care | 262.6 | 634.4 | 1,007.5 | 1 | calculated |
| 2 | Lost work of disabled survivors: output_loss | 370.1 | 884.1 | 2,878.5 | 1 | calculated |
| 3 | Closed plant: property_damage | 27.9 | 46.5 | 77.5 | 1 | adjusted |
| 4 | Local business losses: business_interruption | 24.8 | 70.7 | 201.4 | 0.5 | adjusted |
| 5 | Relief and rehabilitation without medical care: response_cleanup | 86.1 | 107.5 | 182.1 | 1 | adjusted |
| 6 | Polluted soil and groundwater: environmental_damage | not measured | not measured | not measured | 1 |  |
| 7 | Lawyers and claims handling: legal_admin | 12.2 | 36.6 | 122.1 | 1 | calculated |
| 8 | Union Carbide settlement: death_injury_compensation (beside the loss, not added) | 1,220.6 | 1,220.6 | 1,220.6 | 0 | adopted |

### 1. Medical care

State spending on medical care: Rs 268M to 1990, Rs 1,504M in the 1990s and Rs 2,738M to 2010, about $89M in 1986 prices. Plus the victims' own spending: a survey put 61 percent of compensation into treatment (Amnesty 2004), at most $254M; central takes half of it, low none, high all.

| | Formula | Gives | Stored, USD of 1986 |
|---|---|---|---|
| low | `state_care` | 89,413,727 | 89,400,000 |
| central | `state_care + own_share * own_care` | 216,159,610 | 216,000,000 |
| high | `state_care + own_care` | 342,905,492 | 343,000,000 |

To 2025 US dollars: multiply by 2.9372 (US consumer prices).

### 2. Lost work of disabled survivors

30,000 permanently disabled people (Supreme Court of India) losing half of about $776 a year over 25 years = $0.29B, plus $10M for shorter illness. $776 is two and a half times income per person in 1986. The loss of half is assumed. Low uses income per person itself, because most victims were poor day labourers. High counts the 100,000 chronically ill people that Amnesty names. It stays below de Grazia's $1.3B, which includes lost earnings of the dead.

| | Formula | Gives | Stored, USD of 1986 |
|---|---|---|---|
| low | `disabled * loss_share * income_person * years_lost + short_illness` | 126,426,250 | 126,000,000 |
| central | `disabled * loss_share * earnings_multiple * income_person * years_lost + short_illness` | 301,065,625 | 301,000,000 |
| high | `chronically_ill * loss_share * earnings_multiple * income_person * years_lost + short_illness` | 980,218,750 | 980,000,000 |

To 2025 US dollars: multiply by 2.9372 (US consumer prices).

### 3. Closed plant

The closed plant cost $25M to build (Shrivastava). It ran at a loss and was up for sale, so central takes 60 percent. High is the full cost of building it. Low is 0.6 times the central amount.

| | Formula | Gives | Stored, USD of 1984 |
|---|---|---|---|
| low | `plant_cost * plant_share * range_estimate_low` | 9,000,000 | 9,000,000 |
| central | `plant_cost * plant_share` | 15,000,000 | 15,000,000 |
| high | `plant_cost` | 25,000,000 | 25,000,000 |

To 2025 US dollars: multiply by 3.0991 (US consumer prices).

### 4. Local business losses

Local business losses from closure and two evacuations, $8M to $65M (Morehouse and Subramaniam, in Shrivastava). Central is the geometric mean of the two, because the high is eight times the low.

| | Formula | Gives | Stored, USD of 1984 |
|---|---|---|---|
| low | `business_low` | 8,000,000 | 8,000,000 |
| central | `geomean(business_low, business_high)` | 22,803,509 | 22,800,000 |
| high | `business_high` | 65,000,000 | 65,000,000 |

To 2025 US dollars: multiply by 3.0991 (US consumer prices).

### 5. Relief and rehabilitation without medical care

Relief and rehabilitation by the state other than medical care: Rs 405M to 1990, Rs 1,077M in the 1990s and Rs 474M from 1999 to 2010, about $62M in 1986 prices. Central leaves out Rs 320M of cash and food given to families, which are payments and not a cost of repair. High leaves them in. Low is 0.8 times the central amount.

| | Formula | Gives | Stored, USD of 1986 |
|---|---|---|---|
| low | `relief * range_reported_low` | 29,312,596 | 29,300,000 |
| central | `relief` | 36,640,745 | 36,600,000 |
| high | `relief_all` | 62,015,754 | 62,000,000 |

To 2025 US dollars: multiply by 2.9372 (US consumer prices).

### 6. Polluted soil and groundwater

Polluted soil and groundwater around the plant. Most of it was never cleaned up and no full cost was found.

### 7. Lawyers and claims handling

3 percent (1 to 10) of the $470M settlement.

| | Formula | Gives | Stored, USD of 1989 |
|---|---|---|---|
| low | `legal_other_low * settlement` | 4,700,000 | 4,700,000 |
| central | `legal_other_central * settlement` | 14,100,000 | 14,100,000 |
| high | `legal_other_high * settlement` | 47,000,000 | 47,000,000 |

To 2025 US dollars: multiply by 2.5970 (US consumer prices).

### 8. Union Carbide settlement

Union Carbide's settlement with the Indian government, February 1989.

| | Formula | Gives | Stored, USD of 1989 |
|---|---|---|---|
| low | `settlement` | 470,000,000 | 470,000,000 |
| central | `settlement` | 470,000,000 | 470,000,000 |
| high | `settlement` | 470,000,000 | 470,000,000 |

To 2025 US dollars: multiply by 2.5970 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `care_1990` | 267,600,000 | INR | [Government of Madhya Pradesh, action plan](https://www.bhopal.net/wp-content/uploads/PDF_Files/Enclosure-8.pdf) “Out of this Rs. 26.76 crores was spent on medical rehabilitation” To 1990. Changed to dollars at the rate of 1986. |
| `care_1990s` | 1,503,500,000 | INR | [Government of Madhya Pradesh, action plan](https://www.bhopal.net/wp-content/uploads/PDF_Files/Enclosure-8.pdf) “This plan provided for Rs. 150.35 crore for medical rehabilitation” 1990 to 1999. Changed to dollars at the rate of 1995. |
| `care_2010` | 2,737,800,000 | INR | [Government of Madhya Pradesh, action plan](https://www.bhopal.net/wp-content/uploads/PDF_Files/Enclosure-8.pdf) “Rs. 273.78 crores) has been spent on medical rehabilitation” 1999 to October 2010. Changed to dollars at the rate of 2005. |
| `state_care` | 89,413,727 | USD of 1986 | `care_1990 / fx("INR", 1986) * cpi(1986, 1986) + care_1990s / fx("INR", 1995) * cpi(1995, 1986) + care_2010 / fx("INR", 2005) * cpi(2005, 1986)` State spending on medical care. |
| `chronically_ill` | 100,000 | people | [Amnesty International 2004, Clouds of Injustice](https://www.amnesty.org/en/wp-content/uploads/2024/03/ASA200152004ENGLISH.pdf) People with long illness. For the high case. |
| `spent_1990` | 672,400,000 | INR | [Government of Madhya Pradesh, action plan](https://www.bhopal.net/wp-content/uploads/PDF_Files/Enclosure-8.pdf) “Till 1990, the state government spent Rs. 67.24 crores on the rehabilitation” |
| `cash_given` | 128,000,000 | INR | [Government of Madhya Pradesh, action plan](https://www.bhopal.net/wp-content/uploads/PDF_Files/Enclosure-8.pdf) “Rs. 12.80 crores was distributed amongst the affected families as immediate relief” |
| `food_given` | 192,000,000 | INR | [Government of Madhya Pradesh, action plan](https://www.bhopal.net/wp-content/uploads/PDF_Files/Enclosure-8.pdf) “Rs. 19.20 crore worth of milk and grain was distributed free of cost” |
| `plan_1990s` | 2,580,000,000 | INR | [Government of Madhya Pradesh, action plan](https://www.bhopal.net/wp-content/uploads/PDF_Files/Enclosure-8.pdf) “first five year action plan worth Rs. 258 crores was sanctioned” |
| `spent_2010` | 3,212,200,000 | INR | [Government of Madhya Pradesh, action plan](https://www.bhopal.net/wp-content/uploads/PDF_Files/Enclosure-8.pdf) “It has made expenditure to the tune of Rs. 321.22” 1999 to October 2010. |
| `relief_all` | 62,015,754 | USD of 1986 | `(spent_1990 - care_1990) / fx("INR", 1986) * cpi(1986, 1986) + (plan_1990s - care_1990s) / fx("INR", 1995) * cpi(1995, 1986) + (spent_2010 - care_2010) / fx("INR", 2005) * cpi(2005, 1986)` State spending other than medical care. |
| `relief` | 36,640,745 | USD of 1986 | `relief_all - (cash_given + food_given) / fx("INR", 1986)` Without the cash and food given to families. |
| `settlement` | 470,000,000 | USD of 1989 | [Government of India, Department of Chemicals](https://chemicals.gov.in/bhopal-gas-leak-disaster) “deposited a compensation amount of US$ 470 million in February, 1989” |
| `care_from_compensation` | 0.61 | share | [Amnesty International 2004, Clouds of Injustice](https://www.amnesty.org/en/wp-content/uploads/2024/03/ASA200152004ENGLISH.pdf) “nearly 61% of compensation money was used for medical expenses” Survey by the Fact Finding Mission on Bhopal. |
| `own_care` | 253,491,765 | USD of 1986 | `care_from_compensation * settlement * cpi(1989, 1986)` The victims' own spending at most, if all of the settlement was paid out. |
| `own_share` | 0.5 | share | **Our judgement.** Central takes half of the most that the survey allows. No reason given. |
| `disabled` | 30,000 | people | [Supreme Court of India 1989, quoted by Amnesty International 2004](https://www.amnesty.org/en/wp-content/uploads/2024/03/ASA200152004ENGLISH.pdf) “30,000 permanent or total disabilities” |
| `loss_share` | 0.5 | share | **Our judgement.** The loss of half of earnings is assumed. |
| `earnings_multiple` | 2.5 | times income per person | **Our judgement.** Earnings of a worker against income per person. About four in ten people in India worked, so each worker earned for two and a half. |
| `income_person` | 310.47 | USD of 1986 a year | [World Bank, income per person of India in 1986, on IndexMundi](https://www.indexmundi.com/facts/india/gdp-per-capita) “1986 \| $310.47” The present World Bank series gives $315. Found while writing down the workings; the record says $775 for 2.5 times. |
| `years_lost` | 25 | years | **Our judgement.** Assumed. The basis takes 25 full years. |
| `short_illness` | 10,000,000 | USD of 1986 | **Our judgement.** Allowance. Lost work of people who were ill for a short time: about 150,000 workers for a month at $65. |
| `plant_cost` | 25,000,000 | USD | [Shrivastava, United Nations University](https://archive.unu.edu/unupress/unupbooks/uu21le/uu21le0c.htm) “The UCIL plant, a $25 million investment, was shut down immediately after the accident” |
| `plant_share` | 0.6 | share | **Our judgement.** It ran at a loss and was up for sale. |
| `business_low` | 8,000,000 | USD | [Shrivastava, United Nations University, citing Morehouse and Subramaniam](https://archive.unu.edu/unupress/unupbooks/uu21le/uu21le0c.htm) “resulting business losses of $8-65 million” Closure and two evacuations. |
| `business_high` | 65,000,000 | USD | [Shrivastava, United Nations University, citing Morehouse and Subramaniam](https://archive.unu.edu/unupress/unupbooks/uu21le/uu21le0c.htm) |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_estimate_low` = 0.6, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Medical care | Half of the victims' possible own spending counts. | The survey gives an upper limit. The half is ours. | Count all of it. | +$372M |
| Lost work of disabled survivors | The number of disabled people is that of the settlement of 1989. | It is the figure of the Supreme Court. Amnesty puts the number of chronically ill at about 100,000. | Use 100,000 people, as in the high case. | +$1.99B |
| Lost work of disabled survivors | Earnings are Indian wages of the time. | The rule is to price what was lost where it was lost. This makes the money loss small against the human loss. |  |  |
| the whole record | The published totals of $1.3B (de Grazia), $4B (Subramaniam and Morehouse) and the claim of $3.3B by India are not used. | They include deaths, or are claims made in court. | Use $1.3B as the total. | not worked out |
| Polluted soil and groundwater | Left without an amount. | Most of the ground was never cleaned up and no full cost was found. | Use an estimate for cleaning the site. | not worked out |

## Lives and injuries

Deaths: 5295 / 15248 / 22000 (low / central / high). low: official 5,295 used in Supreme Court case; central: Madhya Pradesh government 15,248 by 2003; high: Amnesty, more than 22,000

Serious injuries: 30000 / 35000 / 100000 (low / central / high). 30,000-40,000 serious (court record); Amnesty about 100,000 with chronic illness

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The loss is overwhelmingly human. The money figures are small because they use Indian prices and wages of the time. Polluted ground at the site has no amount.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Government of India, Department of Chemicals](https://chemicals.gov.in/bhopal-gas-leak-disaster) | settlement_compensation | USD 470,000,000 (1989) | 1989 Union Carbide settlement; far below harm |
| [Supreme Court of India, curative petition judgment](https://api.sci.gov.in/supremecourt/2010/60172/60172_2010_2_1501_42809_Judgement_14-Mar-2023.pdf) | total_economic | USD 3,300,000,000 (1989) | Amount India claimed in litigation; a claim, includes deaths and injuries |
| [Amnesty International, Clouds of Injustice (citing Subramaniam and Morehouse, 1986)](https://www.amnesty.org/en/wp-content/uploads/2024/03/ASA200152004ENGLISH.pdf) | total_economic | USD 4,000,000,000 (1986) | Economic losses, medical, rehabilitation, legal; may include earnings lost to death |
| [Shrivastava, United Nations University](https://archive.unu.edu/unupress/unupbooks/uu21le/uu21le0c.htm) | business_interruption | USD 8,000,000 to 65,000,000 (1984) | Local businesses in the weeks after the leak, citing Morehouse and Subramaniam. |
| [Government of Madhya Pradesh, rehabilitation spending](https://www.bhopal.net/wp-content/uploads/PDF_Files/Enclosure-8.pdf) | response_cleanup | INR 2,580,000,000 (1995) | Action plan of the 1990s: medical care Rs 1,503M and other rehabilitation. Further Rs 672M before 1990 and Rs 3,212M after 1999. |
