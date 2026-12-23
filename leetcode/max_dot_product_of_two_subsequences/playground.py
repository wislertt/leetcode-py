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
from helpers import assert_max_dot_product, run_max_dot_product
from solution import Solution

# %%
# Example test case
nums1 = [2, 1, -2, 5]
nums2 = [3, 0, -6]
expected = 18

# %%
result = run_max_dot_product(Solution, nums1, nums2)
result

# %%
assert_max_dot_product(result, expected)
