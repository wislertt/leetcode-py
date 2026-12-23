# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.8
#   kernelspec:
#     display_name: leetcode-py-py3.13
#     language: python
#     name: python3
# ---

# %%
from helpers import assert_distance_to_cycle, run_distance_to_cycle
from solution import Solution

# %%
# Example test case
n = 7
edges = [[1, 2], [2, 4], [4, 3], [3, 1], [0, 1], [5, 2], [6, 5]]
expected = [1, 0, 0, 0, 0, 1, 2]

# %%
result = run_distance_to_cycle(Solution, n, edges)
result

# %%
assert_distance_to_cycle(result, expected)
