[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/bright-sparrow-38/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/bright-sparrow-38/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny checkers engine

Entry for make.fun's [“The strongest checkers engine in 4 KB of Python”](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty.

A checkers engine in a single Python file (<= 4,096 bytes, standard library
only). Negamax alpha-beta search with iterative deepening to a fixed node
budget (never a clock, so replays reproduce move for move), capture
quiescence, and a material/advancement/centre evaluation. At the root it
plays only moves the env lists as legal.

Run: the engine is `main.py` at the repository root; the competition harness
starts it and it plays over the env's HTTP JSON API.
