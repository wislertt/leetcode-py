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
from helpers import assert_min_abs_difference, run_min_abs_difference
from solution import Solution

# %%
# Example test case
nums = [5, -7, 3, 5]
goal = 6
expected = 0

# %%
result = run_min_abs_difference(Solution, nums, goal)
result

# %%
assert_min_abs_difference(result, expected)
