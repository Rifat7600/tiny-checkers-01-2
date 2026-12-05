# Tiny Checkers — rich-eval fixed-depth engine

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Rifat7600/tiny-checkers-01-2/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Rifat7600/tiny-checkers-01-2/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel dialect) in one Python file under 4 KB: fixed-depth alpha-beta with a transposition table, quiescence through forced captures, and a rich evaluation (material, advancement, back-rank guard, centre). Deterministic: fixed node budget per move, no clock, no unseeded randomness.
