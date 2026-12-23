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
from helpers import assert_max_distance, run_max_distance
from solution import Solution

# %%
# Example test case
nums1 = [55, 30, 5, 4, 2]
nums2 = [100, 20, 10, 10, 5]
expected = 2

# %%
result = run_max_distance(Solution, nums1, nums2)
result

# %%
assert_max_distance(result, expected)
