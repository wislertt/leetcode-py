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
from helpers import assert_min_product_sum, run_min_product_sum
from solution import Solution

# %%
# Example test case
nums1 = [5, 3, 4, 2]
nums2 = [4, 2, 2, 5]
expected = 40

# %%
result = run_min_product_sum(Solution, nums1, nums2)
result

# %%
assert_min_product_sum(result, expected)
