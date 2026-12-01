[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/bright-sparrow-38/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/bright-sparrow-38/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny checkers engine

Entry for make.fun's [“The strongest checkers engine in 4 KB of Python”](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty.

Version 2. A checkers engine in a single Python file (3,008 bytes of the
4,096 cap, standard library only): the playing code travels lzma-compressed
inside a two-line loader, which buys room for a transposition table on top
of the negamax alpha-beta search — iterative deepening to a fixed node
budget (never a clock, so replays reproduce move for move), capture
quiescence, TT-guided move ordering, and an evaluation with material,
advancement, centre, king mobility and a near-crowning bonus. At the root
it plays only moves the env lists as legal. Local grade: Elo 1145
(v1: 969).

Run: the engine is `main.py` at the repository root; the competition harness
starts it and it plays over the env's HTTP JSON API.
