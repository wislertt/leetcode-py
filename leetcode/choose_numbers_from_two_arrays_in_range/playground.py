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
from helpers import assert_count_subranges, run_count_subranges
from solution import Solution

# %%
# Example test case
nums1 = [1, 2, 5]
nums2 = [2, 6, 3]
expected = 3

# %%
result = run_count_subranges(Solution, nums1, nums2)
result

# %%
assert_count_subranges(result, expected)
