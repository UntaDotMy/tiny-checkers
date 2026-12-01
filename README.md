# Tiny Checkers Engine

A checkers (English draughts) engine in under 4 KB of Python, built for the
make.fun "strongest checkers engine in 4 KB of Python" bounty.

`main.py` is the whole engine: alpha-beta search with a transposition table,
capture quiescence and piece-square evaluation, playing over the make.fun
trial env over HTTP. It searches to a fixed node budget so every move is
derived from the position alone and replays identically.
