#!/usr/bin/env python3
"""0/1 Knapsack Blitz — exact-optimal solver, Python 3.13, stdlib only.

Reads one batch from /input/<id>.in (the only file in /input) and writes
one answer per case to /output/<id>.out. Optional argv overrides exist
only for local testing: main.py [input_dir] [output_dir].

Per case the solver picks the cheapest exact method the brief guarantees:
  * every usable item fits in W        -> the sum of all values
  * n <= 30                            -> meet in the middle
  * n * W <= n * total value           -> DP over capacity
  * otherwise                          -> DP over value
Items heavier than W and items of value 0 can never help and are dropped
first. Both DPs run as list comprehensions over a materialised shifted
copy, so each item is used at most once and the inner loop runs at C
speed; the meet-in-the-middle enumerates each half once, prunes the
second half to its Pareto frontier and binary-searches it.
"""

import os
import sys
from bisect import bisect_right

INF = 10 ** 19


def dp_capacity(items, W):
    """Max value with capacity W. items: (weight, value), all usable."""
    dp = [0] * (W + 1)
    for w, v in items:
        shifted = [x + v for x in dp[: W + 1 - w]]
        rest = dp[w:]
        dp[w:] = [a if a >= b else b for a, b in zip(rest, shifted)]
    return dp[W]


def dp_value(items, W, total_value):
    """Max value with capacity W, via min weight per value."""
    dp = [INF] * (total_value + 1)
    dp[0] = 0
    for w, v in items:
        shifted = [x + w for x in dp[: total_value + 1 - v]]
        rest = dp[v:]
        dp[v:] = [a if a <= b else b for a, b in zip(rest, shifted)]
    for value in range(total_value, -1, -1):
        if dp[value] <= W:
            return value
    return 0


def _subsets(part, W):
    """All (weight, value) pairs of subsets of part, weight <= W."""
    out = [(0, 0)]
    for w, v in part:
        out += [(sw + w, sv + v) for sw, sv in out if sw + w <= W]
    return out


def meet_in_the_middle(items, W):
    """Exact optimum for n <= 30 by splitting the items in two halves."""
    n = len(items)
    half = n // 2
    left = _subsets(items[:half], W)
    right = _subsets(items[half:], W)
    right.sort()
    weights = []
    best_values = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
            weights.append(w)
            best_values.append(v)
    answer = 0
    for w, v in left:
        rest = W - w
        i = bisect_right(weights, rest) - 1
        if i >= 0 and v + best_values[i] > answer:
            answer = v + best_values[i]
    return answer


def solve_case(items, W):
    """Exact max value for one case. items: raw (weight, value) pairs."""
    if W <= 0:
        return 0
    usable = [(w, v) for w, v in items if w <= W and v > 0]
    if not usable:
        return 0
    n = len(usable)
    total_weight = 0
    total_value = 0
    for w, v in usable:
        total_weight += w
        total_value += v
    if total_weight <= W:
        return total_value
    cost_cap = n * W
    cost_val = n * total_value
    cost_mitm = (1 << (n // 2)) + (1 << (n - n // 2)) if n <= 30 else None
    if cost_mitm is not None and cost_mitm <= cost_cap and cost_mitm <= cost_val:
        return meet_in_the_middle(usable, W)
    if cost_cap <= cost_val:
        return dp_capacity(usable, W)
    return dp_value(usable, W, total_value)


def main(argv):
    # The sandbox mounts the case at /input and expects /output; under the
    # process driver the same paths arrive as MAKEFUN_INPUT_DIR /
    # MAKEFUN_OUTPUT_DIR. Explicit argv paths exist only for local testing.
    input_dir = (
        argv[1]
        if len(argv) > 1
        else os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    )
    output_dir = (
        argv[2]
        if len(argv) > 2
        else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    if len(names) != 1:
        raise SystemExit(f"expected exactly one .in file in {input_dir}, found {names}")
    name = names[0]
    with open(os.path.join(input_dir, name), "r", encoding="utf-8") as f:
        numbers = list(map(int, f.read().split()))
    if not numbers:
        raise SystemExit("empty input")
    pos = 0
    t = numbers[pos]
    pos += 1
    answers = []
    for _ in range(t):
        n, w = numbers[pos], numbers[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            items.append((numbers[pos], numbers[pos + 1]))
            pos += 2
        answers.append(solve_case(items, w))
    os.makedirs(output_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(output_dir, out_name), "w", encoding="utf-8") as f:
        f.write("\n".join(str(a) for a in answers) + "\n")


if __name__ == "__main__":
    main(sys.argv)
