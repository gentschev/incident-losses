# Judgement calls that hold for every record

[method.md](method.md) states the rules. This page says why each was chosen, what else would be reasonable, and what the other choice would do. Choices about one incident are in `data/judgements.csv` and on that incident's sheet in [output/incidents](../output/incidents/README.md).

The counts are accidents, attacks, frauds and harmful products that started in 2000 to 2025, at $1B / $10B / $100B or more. The main result is 83 / 18 / 2. [output/analysis.md](../output/analysis.md) recomputes them.

## What counts as a loss

| Decision | Why | What else would be reasonable | Effect |
|---|---|---|---|
| Two totals: loss to those harmed (headline), and loss to society | A theft or a rival's extra sales is a full loss to the victim and none, or little, to the world. One number cannot show both | Loss to society alone, as in cost-benefit work | 66 / 12 / 2 |
| No price on lives in the headline. A second total adds one | The value chosen would decide the rank of most accidents, and official values are disputed | One total with lives | 102 / 21 / 2 at $5.0M a death |
| $5.0M for an average adult death, from $150,000 for each healthy life-year, the same for everyone everywhere | Between the cost of a death in lost income and care ($2.1M) and the US official value ($14.2M). Studies that correct for selective publication find values well below the official one | $14.2M, or values that rise with national income | 115 / 24 / 2 at $14.2M; 89 / 19 / 2 at $2.1M |
| Payments for deaths, injuries and distress are never a loss | They would put a price on lives in the few fields where insurers pay for them, mainly aviation, and nowhere else | Count what was paid, as insurers do | Large for air crashes; shown beside each loss |
| Fines never count. A settlement counts only as evidence of lost property or money | A fine follows from law and conduct, not from the harm | Count them as a cost to the company | Not worked out |
| A fall in a share price is never a loss | It mixes the damage with expected fines, lost trust and the mood of the market | Use it where nothing else is known | Not worked out |
| Spending on prevention and later safety decisions is kept apart | Shutting Japan's other reactors, or new airport security, was a choice made afterwards | Count the response as part of the harm. Fukushima would nearly double, by $205B | Not in the counts |
| Time lost by passengers and households is beside the loss | Few records have it, so counting it would favour those | Count it where known | Not worked out |
| A bank, adviser or insurer that pays the victim takes over the loss | The money the thief took is still gone | Take the payment off, if the payer was partly responsible | 83 / 17 / 2. Disputed by a reviewer, who later called this defensible |
| Money stolen is counted when taken. Frozen money counts as lost until it is returned | Freezing and returning are years apart, and part never comes back | Take off what is frozen | Matters for crypto thefts since 2022 |
| After a collapse, money counts as returned when it is paid out or when the victims own it | Steinhoff's creditors own what is left of the company, and Parmalat's were given shares. Wirecard's estate has paid nothing out | One treatment for all money still in hand | Wirecard would fall by $0.9B, or Steinhoff rise by $3.9B |
| Money returned years later is taken off at face value | Few records give the dates of payment | Discount it to the year of the loss, which makes the remaining loss larger | Not worked out. Largest for Madoff and Stanford |
| Every influenza pandemic uses one method: world output times the middle of the published shares lost | The studies differ by up to fourteen times, and none covers the world | The largest share, or measured shares only | 1918 would be $453B with the largest share and $33B with the smallest |
| For a price rise, the extra money paid counts, and not the value of what people stopped buying | The second needs a demand curve and is no payment | Add the lost value to consumers | African swine fever would rise by about $13B |
| Ore left in a mine that reopens is sold later, so only the value of waiting is lost, at 5 percent a year | The metal is still there | Count the full margin, or nothing | Grasberg would be about $11B instead of $6.7B |

## Shares and rates we chose

They are in `data/cost_model.toml` under `standard`, and formulas call them by name. No source gives them.

| Value | Why |
|---|---|
| Margin on lost sales: 30 percent in manufacturing and retail, 40 for airlines and others, 60 for hotels and mines, 70 for software | Typical gross margins. Used only when the company reports neither the effect on profit nor its margin |
| Share lost to society when nobody measured it: a quarter, half or all | A quarter if rivals could serve the customers at once, half if only partly, all if nobody could |
| Lawyers: 25 percent (10 to 33) of payments in US injury suits, 3 percent (1 to 10) of fines and other settlements | Contingency fees are common in the first and not in the second |
| Tourism: 60 percent of spending is value added, and half of that is lost to society | Most trips go somewhere else |
| Central amount when a source gives only a range: the mean, or the geometric mean if the high is three or more times the low | The geometric mean keeps a wide range from being ruled by its upper end |
| Range when no source or reason gives one: 0.8 to 1.25 times the central amount if it was booked or paid, 0.6 to 1.7 if it is an estimate, 0.4 to 2.5 if it is our own allowance | Set near the middle of the ranges chosen one by one before version 1.3, many of which had no recorded reason |
| Clean-up of one infected computer | Derived from surveys in [unit-costs.md](unit-costs.md) |
| Financial crises: low is half the published output loss and high is 1.5 times it | The published figure depends on a trend that may have been inflated, and stops after three years |

## Which incidents are counted

| Decision | Why | What else would be reasonable | Effect |
|---|---|---|---|
| Failures set off by weather or an earthquake stay in | The levees, the reactors and the grid failed because of how they were built and run | Leave them out | 71 / 12 / 1 |
| One root cause is one record, even if it ran for years. The counts hold single events only | A harm that ran for years has no one date, and dates by start, recall and lawsuit cannot be compared | Count them by the year on record | 94 / 20 / 2. The US opioid epidemic, dated 1999, would add a third loss above $100B if the window began a year earlier |
| Many separate cases of one kind are recorded and never counted | US Covid-19 relief fraud ($231B) is thousands of frauds | Count it as one failure of control | One more above $100B |
| A fraud belongs to the year it was found or collapsed | The loss became known then | The year it began | 78 / 14 / 2 |
| The range of a total adds up the lows and the highs of its parts | We do not know how the errors are related | Combine them as independent errors, which gives a narrower range | 66 / 11 / 1 with every low; 103 / 30 / 2 with every high |
| September 11 includes the wider loss of output | Eight studies agree that it was large | Direct costs only, about $64B | 83 / 18 / 1 |

## Money

- **A foreign amount is converted at the rate of its own year and then moved with US prices.** Moving it with local prices first would give other dollars when the exchange rate has changed a lot, as with the yen since 2020.
- **Future costs are not discounted**, except in low cases that say so. For Fukushima a 2 percent rate would take off about $8B.
- **Losses are not scaled to the size of the economy** in the headline. `economic_central_scaled_to_2025_world_gdp` does that, and gives 88 / 25 / 2.
- **Shortfalls of national output are not the same kind of figure as repair bills.** Epidemics and financial crises rest on them. They are compared with other records only with that warning.

## Review

Another AI model, from a different company, reviewed the work in four rounds in December 2026. It recomputed every total from the tables and got the same results. Most of its criticism was accepted: the two totals, one rule for payments to victims, the treatment of mines and price rises, evidence for the role of AI, and which published figures share a source with ours. What it still disputes is in the column `disputed` of `data/judgements.csv`. A third model, from another company again, reviewed version 1.3, checked 40 inputs against their sources, and pointed out the dating of the opioid epidemic. For version 1.4 two models read every alternative and its effect separately. They agreed on the size of the effect for 517 of 551, and the rest were settled one by one. No human expert has reviewed the data.
