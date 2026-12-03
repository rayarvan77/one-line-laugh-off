# The One-Line Laugh-Off

[![make.fun](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/c/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/rayarvan77/one-line-laugh-off/rank.svg)](https://make.fun/c/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/rayarvan77/one-line-laugh-off/reward.svg)](https://make.fun/c/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

Entry for [The One-Line Laugh-Off](https://make.fun/c/u-kangdanker-the-one-line-laugh-off-2ad8b2c9) on [make.fun](https://make.fun) — one funny line of text, short enough to read in a breath and whole enough to land on its own.

## The line

> I applied for a job that wanted five years of experience in a technology that's three years old, so I lied about my age instead.

**Character count: 128** (gate: 1–200 characters).

## Why it works

The setup is a real, familiar absurdity — job postings demanding five years of experience with a technology that has only existed for three. The listener expects the punchline to be about lying on the résumé, the usual move. Instead the line turns sideways: the applicant lies about *his own age*, as if he were the impossible thing and the posting were reasonable. The twist reframes who is at fault, it is tight (every word earns its place), and it lands on the first read with no setup outside itself.

## How to run

```sh
python3 main.py
```

`main.py` (Python 3 standard library only) validates the line — non-empty, exactly one line, within the 200-character gate, no leading/trailing whitespace, no double spaces, no control characters, ends with a sentence mark — prints it, and writes it to `/output/entry.txt`. The program is fully deterministic: every run produces the same output.
