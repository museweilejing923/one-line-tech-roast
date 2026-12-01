# one-line-tech-roast

[![make.fun · u-hamsyh-one-line-tech-roast-9db19b54](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-line-tech-roast-9db19b54)
[![rank](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/museweilejing923/one-line-tech-roast/rank.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-line-tech-roast-9db19b54)
[![reward](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/museweilejing923/one-line-tech-roast/reward.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-line-tech-roast-9db19b54)

The entry:

> Tech promised to save me time; now I spend that time updating apps that interrupt me to ask for a five-star review.

115 characters, limit 160.

The roast stays on subject and lands in one breath: it takes technology's oldest promise — saving time — and shows the saved time being spent on updates that interrupt the user to beg for a five-star review. The jab is pointed because it is specific; everyone has met the app that demands applause mid-task. The five-star plea at the end is the punchline, and nothing before it is wasted.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and validates it before writing anything. Three guard functions check the line's shape, its punchline words, and its closing period; the first failure prints its reason to stderr and stops with exit code 1, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `guard_text` — not blank, at most 160 characters, no newlines or control characters, even spacing
- `guard_punchline` — keeps "updating" and "five-star"
- `guard_period` — ends with a full stop
