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
from helpers import assert_check_arithmetic_subarrays, run_check_arithmetic_subarrays
from solution import Solution

# %%
# Example test case
nums = [4, 6, 5, 9, 3, 7]
left = [0, 0, 2]
right = [2, 3, 5]
expected = [True, False, True]

# %%
result = run_check_arithmetic_subarrays(Solution, nums, left, right)
result

# %%
assert_check_arithmetic_subarrays(result, expected)
