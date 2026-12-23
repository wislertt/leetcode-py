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
from helpers import assert_nearest_valid_point, run_nearest_valid_point
from solution import Solution

# %%
# Example test case
x = 3
y = 4
points = [[1, 2], [3, 1], [2, 4], [2, 3], [4, 4]]
expected = 2

# %%
result = run_nearest_valid_point(Solution, x, y, points)
result

# %%
assert_nearest_valid_point(result, expected)
