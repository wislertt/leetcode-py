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
from helpers import assert_find_shortest_path, run_find_shortest_path
from solution import Solution

# %%
# Example test case
grid = [[2, 3], [1, 1]]
r1, c1 = 0, 1
r2, c2 = 1, 0
expected = 2

# %%
result = run_find_shortest_path(Solution, grid, r1, c1, r2, c2)
result

# %%
assert_find_shortest_path(result, expected)
