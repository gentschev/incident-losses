# Clean-up cost per infected computer

One schedule for every worm record. Amounts are 2025 US dollars: low / central / high. A record uses other figures only where it has better direct evidence, and its basis says so.

| Machine | Low | Central | High | Kind of evidence |
|---|---|---|---|---|
| Office or university PC | 60 | 290 | 413 | Measured |
| Home PC | 0 | 160 | 310 | Survey total, divided with an assumption |
| PC that may be either | 30 | 225 | 360 | Average of the two rows above |
| Server, patch and restart | 70 | 530 | 1,060 | Wage measured, hours assumed |
| Server with a back door (Exchange 2021) | 530 | 1,590 | not set | Wage measured, hours assumed |
| PC encrypted or wiped | 350 | 440 | 1,300 | Published model value, 2019 |

## Office or university PC

Survey of US universities after the Blaster worm (Chronicle of Higher Education, March 2004). Staff time only.

| University | Machines | Hours | Cost, 2003 dollars |
|---|---|---|---|
| Stanford | 6,000 | 18,420 | 806,000 |
| Chicago | 1,600 | 9,000 | 377,000 |
| Colorado | 265 | 465 | 9,000 |
| Michigan | 2,600 | 16,100 | 543,000 |
| Together | 10,465 | 43,985 | 1,735,000 |

That is 4.2 hours and $166 per machine in 2003, or $290 in 2025 dollars. The four universities range from $34 to $236 per machine, which gives the low and high values. The four are those that gave machine counts; 19 universities in the survey averaged $299,579 each.

## Home PC

Only money paid for repair counts here. The owner's own time belongs in `time_loss`. Consumer Reports put US household spending on repair and replacement of virus-hit PCs at $5.2 billion for 2004 and 2005 together. About 38 percent of about 70 million online households were infected, so about $195 per infected household. We assume two infections each, about $98 in 2005 or $160 in 2025 dollars. High assumes one infection each. Low is zero, because free removal tools existed.

## Server

One systems administrator at $66 an hour with benefits (US Bureau of Labor Statistics, May 2024: median pay $96,800 a year, $46.54 an hour; wages are 70.2 percent of employer cost). Assumed time: one hour, one day, two days. A server with a back door also needs a search for what the attacker did: one day (low), three days (central). A firm that hires outside help pays about $107,000 (Arctic Wolf, $90,000 on average in 2021), but only a few percent of exposed firms did.

## Encrypted or wiped PC

$350 per device in the Lloyd's "Bashe attack" report of 2019, about $440 in 2025 dollars. High is about three times that, for new hardware.

## Check against another source

For ILOVEYOU: 41 percent of 17,153 US firms with 500 or more staff, at $120,000 each (ICSA Labs), is $0.84 billion in 2000 or $1.6 billion in 2025 dollars. The schedule gives $1.45 billion for the world.

## Limits

The number of infected machines matters more than the cost per machine. For most worms it is an estimate from network scans or from one vendor, and it cannot tell home machines from office machines.
