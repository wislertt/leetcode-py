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
from helpers import assert_num_triplets, run_num_triplets
from solution import Solution

# %%
# Example test case
nums1 = [7, 4]
nums2 = [5, 2, 8, 9]
expected = 1

# %%
result = run_num_triplets(Solution, nums1, nums2)
result

# %%
assert_num_triplets(result, expected)
