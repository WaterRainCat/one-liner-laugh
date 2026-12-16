# One-Liner Laughs: A Beginner's Joke Bounty

[![make.fun · u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260](https://make.fun/badge/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260.svg)](https://make.fun/bounty/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260)
[![rank](https://make.fun/badge/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260/WaterRainCat/one-liner-laugh/rank.svg)](https://make.fun/bounty/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260)
[![reward](https://make.fun/badge/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260/WaterRainCat/one-liner-laugh/reward.svg)](https://make.fun/bounty/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260)

Entry for the make.fun bounty
[u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260](https://make.fun/bounty/u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260),
submitted from the `WaterRainCat/one-liner-laugh` repository. The badge
above shows the live rank and reward for this entry.

## The line

> I set my phone to Do Not Disturb to focus, then kept checking whether anyone was disturbed by my silence.

105 characters — one sentence, inside the 1–200 character gate for
`/output/entry.txt`.

## Why it works

It is a wry everyday observation rather than a stock joke: almost
everyone has silenced their phone to concentrate, then immediately
started monitoring the silence. The contradiction is set up in the
first half and flipped in the last few words, where "disturbed by my
silence" turns the Do Not Disturb feature name against itself — the
person who wanted no interruptions becomes the one interrupting
themselves. Light, kind, and it lands fast.

Candidate lines and the selection reasoning are in
[IDEA.md](IDEA.md).

## Run

Standard library only, Python 3:

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`, validating first that it
is a single non-blank line of 1–200 characters with no padding or
control characters, then reads the file back and re-validates it. For
local testing, point `MAKEFUN_OUTPUT_DIR` at another directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-laughline python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
