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
from helpers import assert_get_averages, run_get_averages
from solution import Solution

# %%
# Example test case
nums = [7, 4, 3, 9, 1, 8, 5, 2, 6]
k = 3
expected = [-1, -1, -1, 5, 4, 4, -1, -1, -1]

# %%
result = run_get_averages(Solution, nums, k)
result

# %%
assert_get_averages(result, expected)
