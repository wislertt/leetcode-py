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
from helpers import assert_minimum_xor_sum, run_minimum_xor_sum
from solution import Solution

# %%
# Example test case
nums1 = [1, 0, 3]
nums2 = [5, 3, 4]
expected = 8

# %%
result = run_minimum_xor_sum(Solution, nums1, nums2)
result

# %%
assert_minimum_xor_sum(result, expected)
