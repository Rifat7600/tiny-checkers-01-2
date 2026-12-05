# Tiny Checkers — rich-eval fixed-depth engine

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Rifat7600/tiny-checkers-01-2/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Rifat7600/tiny-checkers-01-2/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel dialect) in one Python file under 4 KB: fixed-depth alpha-beta with a transposition table, quiescence through forced captures, and a rich evaluation (material, back-rank guard, centre, mobility, endgame material scaling — deliberately no advancement bonus: pushing men forward was measured to cost Elo). Deterministic: fixed node budget per move, no clock, no unseeded randomness. The search also tracks the 40-ply no-capture draw rule so winning positions are converted instead of shuffled into draws.

Practice trials (grade-local, 3 instances of practice/trial-0..2, 24 games each): mean Elo 937 (trials 985 / 902 / 925), 8.7 wins / 6.3 draws / 9 losses per trial; every replay matched byte for byte.
