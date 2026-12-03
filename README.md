[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/hby7921/makefun-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/hby7921/makefun-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers — a strong checkers engine in 4 KB of Python

A complete checkers engine in a single 4,059-byte Python file. Bitboard board
representation, alpha-beta search with iterative deepening, capture-first move
ordering and a piece-square evaluation. Officially graded Elo 1190.

## How it plays

The engine talks to the game server: it polls the current position, searches
for the best move, and posts it back. Set the server URL and run it:

```sh
MAKEFUN_ENV_URL=<server-url> python3.13 main.py
```

## Files

- `main.py` — the whole engine (4,059 bytes)
- `LICENSE` — MIT

---

<sub>Entered on [make.fun](https://make.fun/?ref=&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
