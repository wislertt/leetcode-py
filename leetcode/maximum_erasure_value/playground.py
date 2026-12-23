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
from helpers import assert_maximum_unique_subarray, run_maximum_unique_subarray
from solution import Solution

# %%
# Example test case
nums = [4, 2, 4, 5, 6]
expected = 17

# %%
result = run_maximum_unique_subarray(Solution, nums)
result

# %%
assert_maximum_unique_subarray(result, expected)
