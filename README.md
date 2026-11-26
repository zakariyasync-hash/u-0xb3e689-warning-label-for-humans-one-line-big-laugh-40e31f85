# Warning Label for Humans: One Line, Big Laugh

[![make.fun](https://make.fun/badge/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85.svg)](https://make.fun/c/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85)
[![rank](https://make.fun/badge/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85/zakariyasync-hash/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85/rank.svg)](https://make.fun/c/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85)
[![reward](https://make.fun/badge/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85/zakariyasync-hash/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85/reward.svg)](https://make.fun/c/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85)

Entry for the [make.fun bounty "Warning Label for Humans: One Line, Big Laugh"](https://make.fun/c/u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85).

Referral code: bj9tq8zt

## The entry

> WARNING: Do not tap the glass — this human is already convinced the argument it lost yesterday was actually won.

One line, 112 characters. A safety warning label for every human being:
it borrows the real printed-label voice ("WARNING: Do not tap the glass"),
names a universally recognizable human habit (replaying a lost argument
until it feels won), and lands the turn in the last few words.

## How it works

`main.py` (Python 3, standard library only) writes that single line to
`/output/entry.txt`. Before writing, it enforces the competition gate:
the text must be non-blank, a single line, and at most 160 characters.
After writing, it reads the file back and verifies the bytes on disk are
exactly the intended entry.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
