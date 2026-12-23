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
from helpers import assert_rotate_grid, run_rotate_grid
from solution import Solution

# %%
# Example test case
grid = [[40, 10], [30, 20]]
k = 1
expected = [[10, 20], [40, 30]]

# %%
result = run_rotate_grid(Solution, grid, k)
result

# %%
assert_rotate_grid(result, expected)
