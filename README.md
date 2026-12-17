# Data Retention Policy Template

A starter, sample-only template for planning how long different kinds of
business data are kept, who owns them, when they are reviewed, and how they
are disposed of when the retention period ends.

![Sample / Demo diagram](docs/diagram.png)

## What this is

- A plain-language starting point for an IT / operations retention policy.
- A sample CSV register you can adapt: data category, example records,
  sample retention period, owner, storage location, review cycle, and
  disposal method.
- A small starter learning script that summarises the register by owner
  and disposal method.

## What this is not

- Not legal advice. Retention periods depend on your country's laws,
  tax rules, contracts, and regulator requirements — confirm every
  period with a qualified legal / compliance adviser before use.
- Not a record of any real company. All rows are invented examples.
- Not a claim of production use. This is a learning template.

## How to use

1. Copy `data-retention-policy-template.csv` and replace the sample rows
   with your own data categories.
2. For each category, agree the retention period, owner, and disposal
   method with the people responsible for that data.
3. Add a legal-hold rule: data under legal hold is never deleted on
   schedule until the hold is released.
4. Review the register on the cycle you set (for example, yearly).
5. Run the starter script to summarise the register:

```bash
python3 scripts/retention-summary.py data-retention-policy-template.csv
```

## Files

| File | Purpose |
| --- | --- |
| `data-retention-policy-template.csv` | Sample retention register |
| `docs/retention-guide.md` | How to fill in and review the register |
| `docs/diagram.png` | Sample / Demo lifecycle diagram |
| `scripts/retention-summary.py` | Starter learning script (summary only) |
| `SECURITY.md` | Handling notes for this template |

## Licence

MIT — see `LICENSE`. Sample / Demo content only.
