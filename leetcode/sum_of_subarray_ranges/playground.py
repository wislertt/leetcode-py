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
from helpers import assert_sub_array_ranges, run_sub_array_ranges
from solution import Solution

# %%
# Example test case
nums = [4, -2, -3, 4, 1]
expected = 59

# %%
result = run_sub_array_ranges(Solution, nums)
result

# %%
assert_sub_array_ranges(result, expected)
