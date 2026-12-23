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
from helpers import assert_min_absolute_sum_diff, run_min_absolute_sum_diff
from solution import Solution

# %%
# Example test case
nums1 = [1, 7, 5]
nums2 = [2, 3, 5]
expected = 3

# %%
result = run_min_absolute_sum_diff(Solution, nums1, nums2)
result

# %%
assert_min_absolute_sum_diff(result, expected)
