# makefun-tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/tamchill/makefun-tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/tamchill/makefun-tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in under 4 KB of Python, written for
the make.fun bounty "The strongest checkers engine in 4 KB of Python".
`main.py` is the whole engine: it talks to the contest env over HTTP
(`POST /game`, `POST /move`) and plays the house ladder with a fixed-node
alpha-beta search — transposition table, killer-move ordering, capture
quiescence, and a material + piece-square evaluation. The search is sized by
a fixed node budget, never by a clock, so a replay plays the same moves.
It makes no model calls.

## Run it

```sh
MAKEFUN_ENV_URL=http://store:8080 python3 -P -s main.py
```

## Files

- `main.py` — the engine (at most 4,096 bytes)
- `LICENSE` — MIT
- `.makefun/owner.json` — claim file naming the entrant's wallet

---

<sub>Entered on [make.fun](https://make.fun/?ref=w9mnwyvw&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
