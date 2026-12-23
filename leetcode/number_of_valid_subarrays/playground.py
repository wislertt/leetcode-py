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
from helpers import assert_valid_subarrays, run_valid_subarrays
from solution import Solution

# %%
# Example test case
nums = [1, 4, 2, 5, 3]
expected = 11

# %%
result = run_valid_subarrays(Solution, nums)
result

# %%
assert_valid_subarrays(result, expected)
