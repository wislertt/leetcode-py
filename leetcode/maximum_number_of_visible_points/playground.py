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
from helpers import assert_visible_points, run_visible_points
from solution import Solution

# %%
# Example test case
points = [[2, 1], [2, 2], [3, 3]]
angle = 90
location = [1, 1]
expected = 3

# %%
result = run_visible_points(Solution, points, angle, location)
result

# %%
assert_visible_points(result, expected)
