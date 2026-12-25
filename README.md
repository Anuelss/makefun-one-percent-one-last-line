# One Percent, One Last Line

[![make.fun](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/Anuelss/makefun-one-percent-one-last-line/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4/leaderboard)
[![reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/Anuelss/makefun-one-percent-one-last-line/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)

A small pure Python 3 program with no dependencies. It writes one dramatic, funny final line from a smartphone at 1 percent battery to `/output/entry.txt`. The line is 132 characters, within the required limit of 159 characters.

## Run it

```bash
python3 main.py
```

The program creates `/output` if needed, writes the line with a trailing newline, then reads it back and checks that it contains 1 to 159 characters and is not only whitespace.
