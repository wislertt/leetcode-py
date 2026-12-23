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
from helpers import assert_min_swaps, run_min_swaps
from solution import Solution

# %%
# Example test case
grid = [[0, 0, 1], [1, 1, 0], [1, 0, 0]]
expected = 3

# %%
result = run_min_swaps(Solution, grid)
result

# %%
assert_min_swaps(result, expected)
