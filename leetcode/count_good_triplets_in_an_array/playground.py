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
from helpers import assert_good_triplets, run_good_triplets
from solution import Solution

# %%
# Example test case
nums1 = [2, 0, 1, 3]
nums2 = [0, 1, 2, 3]
expected = 1

# %%
result = run_good_triplets(Solution, nums1, nums2)
result

# %%
assert_good_triplets(result, expected)
