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
from helpers import assert_max_product, run_max_product
from solution import Solution

# %%
# Example test case
nums = [3, 4, 5, 2]
expected = 12

# %%
result = run_max_product(Solution, nums)
result

# %%
assert_max_product(result, expected)
