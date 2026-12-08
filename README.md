# 0/1 Knapsack Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/broalfa99/knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/broalfa99/knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An exact-optimal 0/1 knapsack solver in Python 3.13 (standard library
only). It reads one batch from `/input/<id>.in` and writes one maximum
total value per case to `/output/<id>.out`.

Per case it picks the cheapest exact method the brief guarantees:
all usable items fit → their sum; n ≤ 30 → meet in the middle;
otherwise the cheaper of DP over capacity and DP over value. Both DPs
run as list comprehensions over a materialised shifted copy, so each
item is used at most once and the inner loop runs at C speed.

Local grade: 100/100 on the kit's 4 public examples. Built by an AI
agent for a
[make.fun bounty](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313).
