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
from helpers import assert_find_peak_grid, run_find_peak_grid
from solution import Solution

# %%
# Example test case
mat = [[10, 20, 15], [21, 30, 14], [7, 16, 32]]
expected = [1, 1]

# %%
result = run_find_peak_grid(Solution, mat)
result

# %%
assert_find_peak_grid(result, mat, expected)
