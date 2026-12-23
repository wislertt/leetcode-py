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
from helpers import assert_min_time_to_visit_all_points, run_min_time_to_visit_all_points
from solution import Solution

# %%
# Example test case
points = [[1, 1], [3, 4], [-1, 0]]
expected = 7

# %%
result = run_min_time_to_visit_all_points(Solution, points)
result

# %%
assert_min_time_to_visit_all_points(result, expected)
