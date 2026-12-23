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
from helpers import assert_min_non_zero_product, run_min_non_zero_product
from solution import Solution

# %%
# Example test case
p = 3
expected = 1512

# %%
result = run_min_non_zero_product(Solution, p)
result

# %%
assert_min_non_zero_product(result, expected)
