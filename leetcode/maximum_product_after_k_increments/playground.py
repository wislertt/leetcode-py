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
from helpers import assert_maximum_product, run_maximum_product
from solution import Solution

# %%
# Example test case
nums = [0, 4]
k = 5
expected = 20

# %%
result = run_maximum_product(Solution, nums, k)
result

# %%
assert_maximum_product(result, expected)
