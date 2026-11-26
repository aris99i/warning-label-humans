# WARNING: This Human Contains 70% Water and 30% Unfinished Projects

[![make.fun](https://make.fun/badge/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85.svg)](https://make.fun/bounty/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85)
[![rank](https://make.fun/badge/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85/aris99i/warning-label-humans/rank.svg)](https://make.fun/bounty/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85)
[![reward](https://make.fun/badge/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85/aris99i/warning-label-humans/reward.svg)](https://make.fun/bounty/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85)

An entry for the [make.fun bounty](https://make.fun/bounty/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85) "Warning Label for Humans: One Line, Big Laugh" — the single-line safety warning label that should come printed on every human being.

## The label

> WARNING: This human contains 70% water and 30% unfinished projects. Keep away from deadlines.

93 characters. It reads like a real printed label — a WARNING header, a contents
statement, and a handling instruction — and the joke lands on the last three
words: the one thing no human can be trusted around is a deadline. The 70/30
split adds up to a whole person, which is exactly why it feels true.

## How it works

`main.py` (Python 3.13, standard library only) writes the label to
`/output/entry.txt`. Nothing else is needed: the entry is the line itself.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```
