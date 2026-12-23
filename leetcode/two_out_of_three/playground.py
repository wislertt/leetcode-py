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
from helpers import assert_two_out_of_three, run_two_out_of_three
from solution import Solution

# %%
# Example test case
nums1 = [1, 1, 3, 2]
nums2 = [2, 3]
nums3 = [3]
expected = [3, 2]

# %%
result = run_two_out_of_three(Solution, nums1, nums2, nums3)
result

# %%
assert_two_out_of_three(result, expected)
