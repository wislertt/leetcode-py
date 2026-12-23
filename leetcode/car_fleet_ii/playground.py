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
from helpers import assert_get_collision_times, run_get_collision_times
from solution import Solution

# %%
# Example test case
cars = [[1, 2], [2, 1], [4, 3], [7, 2]]
expected = [1.0, -1.0, 3.0, -1.0]

# %%
result = run_get_collision_times(Solution, cars)
result

# %%
assert_get_collision_times(result, expected)
