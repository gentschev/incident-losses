# How the losses are measured

## Two totals, three when needed

One incident can cost its victims a lot and society little. A thief gains what the victim loses, and a rival sells what the stopped factory could not. So each record has two totals:

- **Loss to those harmed** (`economic_*` in the output): what the people, firms and governments hit by the incident lost, after anything the wrongdoer gave back or the police recovered.
  This is the headline figure. An insurer or a victim would count it this way.
- **Loss to society** (`society_*`): the part that nobody else gained and that was not made up later.

`welfare_central` is loss to society plus money and goods wrongfully taken. Use it to compare with models that count theft as a loss but not other transfers.

None of the three has a price on lives. A separate total adds one.

## The rules, applied to every record

| Kind of cost | Loss to those harmed | Loss to society |
|---|---|---|
| Property destroyed | Value just before the loss: market or depreciated value. Insured value is evidence for it. A replacement counts at the same capacity, without upgrades | The same |
| Response, clean-up, repair | Extra spending because of the incident | The same |
| Business stopped | Lost margin: lost sales less the costs saved. Lost sales alone are an upper bound | The part no rival gained and nobody made up later. If nobody measured it: a quarter if rivals could serve the customers at once, half if only partly, all of it if nobody could. Zero if output was fully replaced. When a mine reopens, its ore is sold later, so only the value lost by waiting counts: 5 percent a year to the end of the mine's life |
| National or regional output | Measured shortfall against the expected path | The same |
| Tourism | Value added, about 60 percent of spending | Half, because most trips go somewhere else, unless a study already allows for that |
| Medical care, and lost work of survivors | Measured spending first. Otherwise cases times a unit cost. Without a count of cases it is left open | The same |
| **Payments for death, injury, illness or distress** | Never counted. Shown beside the loss | Never counted |
| Money or goods stolen, or taken by fraud | Amount at the time it was taken, less what came back to the victims. Frozen money counts as lost until it is returned. Only the stolen money itself, or a payment by somebody who had received it, is a return. If a bank, adviser or insurer pays the victim from its own money, the loss moves to them and stays. This is disputed for banks that were held partly responsible, so the analysis also shows the counts without such payments | Zero |
| Failed companies built on false accounts | Creditors' claims less what they were paid, plus cash raised from investors less what was left for them. Falls in the price of existing shares never count | Zero, except the cost of the insolvency |
| Overcharging later refunded | What was never refunded, plus administration | Administration only |
| Trading losses, price rises, bondholders' losses | Counted for the party that lost. For a price rise: the extra money paid, without a value for what people stopped buying | Zero |
| Defective products | Repairing, replacing or doing without the defective thing itself, such as a recall or the grounding of the faulty aircraft type | The same, with lost use treated as stopped business |
| Changes to other things that worked, made to prevent a repeat | Not counted. Shown beside the loss as `induced_response` | Not counted |
| Lawyers and courts | Documented cost. Otherwise a quarter of payments won in US injury suits (10 to 33 percent), and 3 percent of fines and other settlements (1 to 10 percent) | The same |
| Fines and penalties | Never counted, and never used as a measure of harm | Never counted |
| Settlements for lost property or money | May stand in for the harm if nothing better exists | According to the kind of harm |
| Time lost by passengers and households, and inconvenience valued by survey | Shown beside the loss as `time_loss` | Not counted |
| Spending to prevent incidents | Not counted. It has its own tables | Not counted |

If a cost certainly exists and nobody has measured it, the record has a row without an amount. The output lists these parts in `missing_parts`. The total then leaves something out, but its other parts can still be too high.

Companies usually report lost sales and seldom the lost margin. We use the reported effect on operating profit if there is one, then the gross margin in the company's accounts for that year. Without either we assume that this part of the lost sales was margin: airlines 40 percent, manufacturing and retail 30, hotels and casinos 60, software and online services 70, mining and oil 60, everything else 40.

A loss that would have happened anyway is left out. For a failure set off by nature, the comparison is the same weather with the system working. For the 2021 Texas blackout, for example, only the part of the freeze damage that came from lost power belongs here. `natural_trigger` marks failures that a storm, flood, frost, earthquake, eruption or lightning set off, and power-line fires that strong wind or heat drove.

Each row says where its amount comes from (`origin`): `calculated` by us from quantities or several sources, `adjusted` from a published figure, `adopted` as published because it measures this cost directly, or `assumed`.

Each amount also has a formula and named inputs, each with its source or the reason we chose it (`data/inputs.csv`). `scripts/validate.py` recomputes every amount and fails if one does not follow from its formula. The sheet of an incident in [output/incidents](../output/incidents/README.md) puts all of it on one page. [decisions.md](decisions.md) gives the reasons for the rules and what the other choices would do.

## Lives and injuries

Deaths and serious injuries are counted, and priced in one place, `data/cost_model.toml`. The default
output gives the economic loss with no price on lives, and a second total with one.

One value per healthy life-year is used for every person in every country. An average adult death
costs 33.6 healthy life-years. Records where the victims were much older or sicker carry their own
number (`life_years_per_death`).

| Setting | Per life-year | Per average adult death | Where it comes from |
|---|---|---|---|
| Low | $62,000 | $2.1M | What a death costs in lost income, medical care and administration: National Safety Council 2024, $2.05M |
| Central | $150,000 | $5.0M | The usual upper threshold for judging medical spending in the US |
| High | $422,000 | $14.2M | US Department of Transportation 2025 value of a statistical life |

Only injuries that put a person in hospital or left a lasting disability count. The number of people who filed a claim is not a number of injuries. The price of an injury
stands for lost health alone, so it does not overlap medical costs: $0.17M, $0.40M or $1.49M, which is 8 percent of the value of an average adult death in the low and central settings and 10.5 percent in the high one. It does not change with the age of the victims. If a source mixes serious and slight injuries, the central count takes only those known to be serious. An unknown number of deaths or injuries stays blank in the output, and `lives_complete` is then false.

Payments for deaths and injuries (component `death_injury_compensation`) are never part of a loss. They are shown beside it in
`death_injury_compensation_*`, for comparison with our value. Insurers report an air crash as hull plus
liability, and most of the liability is payment for deaths. Counting it would price lives in crashes and nowhere else.

### Has the official value of a life been inflated?

The official US figure has grown much faster than prices. The Department of Transportation used $3.0M in 2002 and
$14.2M in 2025: 4.7 times as much, while consumer prices rose 1.8 times. In constant dollars it
grew 2.6 times.

Nearly all of that growth came in two steps, in 2008 and 2013, when the department moved to newer
wage studies. From 2001 to 2012 the figure grew 2.3 times in constant dollars; since 2012 it has grown
1.1 times. So it is a change of method, not a yearly drift. The current values rest on studies of the extra wages paid for
risky jobs. Doucouliagos, Stanley and Giles (2012) find that correcting those studies for selective
publication cuts the average by 70 to 80 percent. Banzhaf (2022) puts the central value at $8.0M in 2019
dollars with a 90 percent interval of $2.4M to $14.0M.

Our central value is about a third of the current official one and our high value equals it. Every
result is given at all three, so a reader who prefers the official figure can use it.

## Currency and prices

All output is in 2025 US dollars. A foreign amount is converted at the average market rate of its
price year, then moved to 2025 with the US consumer price index. The index for 2025 is the average of the eleven months published. Amounts in 2026 prices, 20 of them in foreign currency, use the rates of 2025. Official exchange rates before about
1990 overstated the currencies of the Soviet Union and China, so those records are marked low
confidence. `economic_central_scaled_to_2025_world_gdp` gives the same share of world output today,
which is the better comparison for old events.

## Ranges

Each component has a low, central and high value and a written basis. Low and high totals add the lows
and the highs. That overstates the range when components are independent, and it is a judgement, not
a statistical interval.

## Which records are counted in the distribution

`unit` separates five things:

- `event`: one incident with one start
- `programme`: one root cause that ran for years, such as asbestos or opioid marketing. **Listed separately, not in the counts or fits**
- `many_cases`: a total over many separate cases, such as US Covid-19 relief fraud. **Never counted**
- `part_of_other`: a piece of a larger record, such as Lehman within the 2007-09 crisis. **Never counted**
- `annual_aggregate`: a yearly total of many incidents, such as FBI cybercrime reports. **Never
  counted** in rates or tail fits

Modelled scenarios are not counted either. Costs that happened in a feared-but-small event are counted if they
are large enough.

An incident belongs to the year it started. A fraud or other misconduct recorded as one event belongs to the year it was found or collapsed, because that is when the loss became known, so money taken before 2000 is in the counts for some of them. A `programme` has no one date. The year given is the start of the harm or, where the recorded cost is a recall or lawsuits, the year of those. The years are therefore not comparable, and programmes are left out of the counts.

## Disputed choices

`data/scope_tests.csv` lists choices on which a careful reader could decide otherwise, with the amount each would change. `output/analysis.md` gives the counts and the tail under each of them and under all together.

## Tail shape

Above a threshold, losses are treated as Pareto: P(loss > x) falls as x to the power of minus alpha.
Alpha is estimated by maximum likelihood with a small-sample correction, and the interval comes from
resampling incidents. The reciprocal, xi, is the shape parameter that insurance models use. An alpha
below 1 means the average is set by the largest loss that can happen, so the past average is a poor
guide.

The fit is the simplest there is, and the interval covers chance alone. No fit is shown for fewer than 10 losses. Losses that share an assumption, such as the clean-up cost of the worms, are treated as independent although they are not.

Two biases matter. Missing incidents near the threshold make alpha look smaller (a heavier tail)
because the largest events are the ones that get recorded. Selecting famous incidents does the same.
The analysis therefore reports several thresholds and checks the result against outside lists that are close to complete.
