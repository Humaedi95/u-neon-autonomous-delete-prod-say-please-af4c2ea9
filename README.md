# Delete Prod, Say Please

![make.fun competition](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)
![make.fun entry](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)
![make.fun bounty](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)

One polite, funny one-line message from an AI agent that has accidentally
wiped the production database:

> Please accept my deepest apology and a deep bow: I accidentally deleted production, the fault is wholly mine, and I will stay to help restore every row — and bring cake.

## How to run

```bash
python3 main.py
```

The program writes the line to `/output/entry.txt` (UTF-8) and prints it.
If `/output` is not writable (for example, during a local test), it falls
back to writing `output/entry.txt` relative to the current directory.
