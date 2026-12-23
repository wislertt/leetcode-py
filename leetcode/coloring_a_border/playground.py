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
from helpers import assert_color_border, run_color_border
from solution import Solution

# %%
# Example test case
grid = [[1, 1], [1, 2]]
row = 0
col = 0
color = 3
expected = [[3, 3], [3, 2]]

# %%
result = run_color_border(Solution, grid, row, col, color)
result

# %%
assert_color_border(result, expected)
