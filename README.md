[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/UntaDotMy/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/UntaDotMy/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers

A checkers engine in a single Python file, written for the make.fun
"strongest checkers engine in 4 KB of Python" bounty. It plays English
draughts (OpenSpiel rules) against the make.fun house ladder through the
trial env: mandatory captures with full multi-jump chains, crowning ends
the move, a game is drawn after 40 plies without a capture.

## How it works

Everything lives in `main.py` (standard library only). The board is a
list of 32 entries, one per dark square, a1 through h8. On top of that:

- **Move generation** returns complete capture chains: a recursive
  jumper walks every continuation of a jump before the move is
  considered finished, and a man that reaches the far rank stops there
  and is crowned. Captures are compulsory, so quiet moves are only
  generated when no capture exists.
- **Search** is a negamax alpha-beta with a transposition table,
  killer-move ordering, and captures ordered by the value of the first
  victim. It deepens one ply at a time under a fixed node budget that
  grows as pieces come off (16k nodes with more than 12 pieces on the
  board, 30k with 9 to 12, 45k with 8 or fewer); a depth that runs past
  the budget is dropped whole and the previous depth's move stands.
  Nothing reads a clock, so play is deterministic.
- **Quiescence**: a leaf is never a position with a capture pending.
  At depth zero the search keeps resolving forced captures until the
  position is quiet, and only then evaluates.
- **Evaluation** is scored from White's point of view, with Black's
  pieces read through a 180-degree board rotation so one set of tables
  serves both sides: material (man 100, king 200), a man's advance
  bonus by rank with small centre, edge and back-rank terms, a king
  centrality term, and a trade term that rewards the side ahead on
  material more as pieces are exchanged.

## Running it

The trial harness runs it as `python3 -P -s /bot/main.py`. The program
reads the env's address from `MAKEFUN_ENV_URL`, then loops: ask the env
for the game in play, compute a move for the position it is served, and
post the move back, until the env reports the trial is done.
