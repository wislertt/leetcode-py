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
from helpers import assert_subtract_product_and_sum, run_subtract_product_and_sum
from solution import Solution

# %%
# Example test case
n = 234
expected = 15

# %%
result = run_subtract_product_and_sum(Solution, n)
result

# %%
assert_subtract_product_and_sum(result, expected)
