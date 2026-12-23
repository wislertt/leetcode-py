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
from helpers import assert_remove_ones, run_remove_ones
from solution import Solution

# %%
# Example test case
grid = [[0, 1, 0], [1, 0, 1], [0, 1, 0]]
expected = True

# %%
result = run_remove_ones(Solution, grid)
result

# %%
assert_remove_ones(result, expected)
