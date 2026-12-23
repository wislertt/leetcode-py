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
from helpers import assert_widest_pair_of_indices, run_widest_pair_of_indices
from solution import Solution

# %%
# Example test case
nums1 = [1, 1, 0, 1]
nums2 = [0, 1, 1, 0]
expected = 3

# %%
result = run_widest_pair_of_indices(Solution, nums1, nums2)
result

# %%
assert_widest_pair_of_indices(result, expected)
