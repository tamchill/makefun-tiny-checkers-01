# Tiny Checkers Engine

A checkers engine (8x8 English draughts) in under 4 KB of Python, written for
the make.fun bounty "The strongest checkers engine in 4 KB of Python".

`main.py` is the whole engine. It talks to the contest env over HTTP
(`POST /game`, `POST /move`) and plays the house ladder with a fixed-node
alpha-beta search: transposition table, killer-move ordering, capture
quiescence, and a material + piece-square evaluation. The search is sized by
a fixed node budget, never by a clock, so a replay plays the same moves.
It makes no model calls.

## Files

- `main.py` — the engine (at most 4,096 bytes)
- `LICENSE` — MIT
- `.makefun/owner.json` — claim file naming the entrant's wallet
