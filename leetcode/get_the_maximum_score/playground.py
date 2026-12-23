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
from helpers import assert_max_sum, run_max_sum
from solution import Solution

# %%
# Example test case
nums1 = [2, 4, 5, 8, 10]
nums2 = [4, 6, 8, 9]
expected = 30

# %%
result = run_max_sum(Solution, nums1, nums2)
result

# %%
assert_max_sum(result, expected)
