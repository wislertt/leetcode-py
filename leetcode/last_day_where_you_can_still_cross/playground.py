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
from helpers import assert_latest_day_to_cross, run_latest_day_to_cross
from solution import Solution

# %%
# Example test case
row = 2
col = 2
cells = [[1, 1], [2, 1], [1, 2], [2, 2]]
expected = 2

# %%
result = run_latest_day_to_cross(Solution, row, col, cells)
result

# %%
assert_latest_day_to_cross(result, expected)
