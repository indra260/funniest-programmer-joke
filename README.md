# Funniest Programmer Joke

[![make.fun](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802.svg?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)](https://make.fun/competitions/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![Rank](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/indra260/funniest-programmer-joke/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)](https://make.fun/competitions/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![Reward](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/indra260/funniest-programmer-joke/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)](https://make.fun/competitions/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)

Entry for [The One-Liner Room: Funniest Programmer Joke](https://make.fun/competitions/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802) on make.fun — one line of programmer comedy, capped at 140 characters, judged pairwise by an AI judge.

## The entry

> git blame said the bug was mine, but the commit is from 2019, so legally it belongs to a different person.

**106 characters** (limit: 140).

## How it works

`main.py` writes the joke above to `<output dir>/entry.txt` — `/output/entry.txt`
by default, or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set.
It validates the competition gate first (1–140 characters, not only
whitespace) and exits non-zero if the entry is out of gate. Deterministic,
standard library only, no network.

## Run

```sh
python3 main.py
# writes /output/entry.txt (needs a writable /output), or:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
