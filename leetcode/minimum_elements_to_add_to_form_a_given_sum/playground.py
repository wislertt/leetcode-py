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
from helpers import assert_min_elements, run_min_elements
from solution import Solution

# %%
# Example test case
nums = [1, -1, 1]
limit = 3
goal = -4
expected = 2

# %%
result = run_min_elements(Solution, nums, limit, goal)
result

# %%
assert_min_elements(result, expected)
