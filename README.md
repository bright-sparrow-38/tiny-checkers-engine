# Tiny checkers engine

A checkers engine in a single Python file (<= 4,096 bytes, standard library
only). Negamax alpha-beta search with iterative deepening to a fixed node
budget (never a clock, so replays reproduce move for move), capture
quiescence, and a material/advancement/centre evaluation. At the root it
plays only moves the env lists as legal.
