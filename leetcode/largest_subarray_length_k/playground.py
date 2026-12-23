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
from helpers import assert_largest_subarray, run_largest_subarray
from solution import Solution

# %%
# Example test case
nums = [1, 4, 5, 2, 3]
k = 3
expected = [5, 2, 3]

# %%
result = run_largest_subarray(Solution, nums, k)
result

# %%
assert_largest_subarray(result, expected)
