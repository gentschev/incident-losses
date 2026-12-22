# How the losses are measured

## What counts as a loss

A loss is real resources destroyed, used up or not produced because of one incident: property, lost
output, clean-up and response, health care, money taken from victims, legal and administrative work,
environmental damage, relocation. It is measured for society as a whole, not for one company.

Four things are often reported as losses and are not counted here. They are stored in
`external_estimates.csv` with their own `kind` so that nobody has to look them up again.

| Reported figure | Why it is left out |
|---|---|
| Fines and penalties | A transfer from the company to the state |
| Settlements and compensation | A transfer to victims, who already bore the harm. Payments for deaths and injuries are kept in their own component and never counted. Other payments are used as a stand-in only where no direct measure of the harm exists, and the `basis` says so |
| Fall in market value | Reflects expected future payments and sentiment, and often reverses |
| Spending on prevention | A choice made to avoid losses. Kept in its own tables |

Theft is a transfer too, but the victim's loss is counted because the thief's gain is not a gain anyone
would add to the books. This is the usual convention for crime. The `nature` column marks these parts, and `analysis.md`
gives the counts without them.

## Three separate kinds of cost

1. **Loss** from the incident (`economic_*` in the output).
2. **Induced response** (`induced_response_*`): costs of a decision taken afterwards to prevent a
   repeat, such as grounding the Boeing 737 MAX or keeping Japan's undamaged reactors shut. It can be
   larger than the loss itself. It is never added to the loss.
3. **Prevention spending** (`mitigation_programs.csv`, and estimates of kind `mitigation_pre` and
   `mitigation_post`): what was spent to stop incidents of a type.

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

Payments for deaths and injuries (component `death_injury_compensation`) are never part of the loss. They are shown beside it in
`death_injury_compensation_*`, for comparison with our value. This matters most for aircraft: insurers report a crash as hull plus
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
price year, then moved to 2025 with the US consumer price index. Official exchange rates before about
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
- `programme`: one root cause that ran for years, such as asbestos or opioid marketing
- `many_cases`: a total over many separate cases, such as US Covid-19 relief fraud. **Never counted**
- `part_of_other`: a piece of a larger record, such as Lehman within the 2007-09 crisis. **Never counted**
- `annual_aggregate`: a yearly total of many incidents, such as FBI cybercrime reports. **Never
  counted** in rates or tail fits

Modelled scenarios are not counted either. Costs that happened in a feared-but-small event are counted if they
are large enough.

## Tail shape

Above a threshold, losses are treated as Pareto: P(loss > x) falls as x to the power of minus alpha.
Alpha is estimated by maximum likelihood with a small-sample correction, and the interval comes from
resampling incidents. The reciprocal, xi, is the shape parameter that insurance models use. An alpha
below 1 means the average is set by the largest loss that can happen, so the past average is a poor
guide.

Two biases matter. Missing incidents near the threshold make alpha look smaller (a heavier tail)
because the largest events are the ones that get recorded. Selecting famous incidents does the same.
The analysis therefore reports several thresholds and checks the result against outside lists that are close to complete.
