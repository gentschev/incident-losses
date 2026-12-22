# Updating the data

## Add or correct an incident

1. Write one JSON object per incident, one per line, with the fields in [schema.md](schema.md): the columns of `incidents.csv` at the top level, `deaths` and
   `serious_injuries` as `{low, central, high, basis}`, and `estimates` and `components` as lists.
2. `python3 scripts/import_jsonl.py new.jsonl` adds new ids. `--replace` swaps in a new version of an existing record. For a small correction, edit the CSV directly.
3. `python3 scripts/validate.py`, then build, analyze, charts and tests as in the README.

## Rules for a record

- Record at least one published figure, with the words that contain the number and a link. Store it even if it looks wrong, and say why in `scope_note`.
- Take a published total apart before believing it. Find what it adds up, whether it prices lives and at how much, and what remains without them.
- Build our total from parts that do not overlap. If a part is an assumption, say so in `basis`.
- Leave out fines, settlements and market value, unless a payment is the only evidence of the harm.
- Give the loss net of money recovered, and put the gross figure in `notes`.
- One root cause is one record. Yearly totals are `annual_aggregate` and never enter the rates.
- If no loss figure exists, leave the components empty. Blank means unknown.

## Regular review

Every quarter:

- New incidents of $1B or more. Good places to look: Swiss Re sigma, Marsh, Aon and Gallagher Re catastrophe reports, the UK Cyber Monitoring Centre, DefiLlama hacks, company annual reports, the AI Incident Database.
- Records less than two years old. Early figures are usually wrong, and thefts are often partly recovered.
- `known_missing.csv`, largest first.

Every year:

- Add the new CPI, exchange-rate and world GDP rows in `data/reference/`, and move `price_year` in `cost_model.toml`.
- FBI Internet Crime Report (April): the AI-related total.
- US Department of Transportation value of a statistical life, and National Safety Council injury costs.
