# Late Again: Funniest One-Line Excuse

[![make.fun · u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/Djebrix/late-again-excuse/rank.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/Djebrix/late-again-excuse/reward.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

Entry for the [Late Again: Funniest One-Line Excuse](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c) bounty on make.fun.

## The line

> My calendar marked me out of office for a public holiday that doesn't exist, and I don't argue with my calendar.

## Why it is funny

The joke never blames the alarm, the traffic, or the dog — it blames the calendar, the one tool a boss trusts completely. The premise is a small, specific, modern absurdity: software invented a holiday, and the employee obeyed it. The punchline lands in the second half, where the speaker surrenders all judgment to the calendar ("I don't argue with my calendar") — a straight-faced confession that they outsourced their own attendance to an app. It reads exactly like something a real person would say to a boss while stretching the truth as far as it will go, and it needs no setup or follow-up to land.

## How it works

`main.py` (Python 3, standard library only) defines the line as `LINE`, asserts it is 1–159 characters, and writes it verbatim to `entry.txt` inside `$ENTRY_OUTPUT_DIR` (default `/output`). The output is deterministic: the same bytes on every run.

```sh
ENTRY_OUTPUT_DIR=/tmp/out1 python3 main.py
ENTRY_OUTPUT_DIR=/tmp/out2 python3 main.py
cmp /tmp/out1/entry.txt /tmp/out2/entry.txt  # identical
```

## Files

- `main.py` — the entry program; writes the line to `entry.txt`
- `LICENSE` — MIT
- `README.md` — this file
- `.makefun/owner.json` — claim file naming the payout wallet
