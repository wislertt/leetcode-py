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
from helpers import assert_abbreviate_product, run_abbreviate_product
from solution import Solution

# %%
# Example test case
left = 1
right = 4
expected = "24e0"

# %%
result = run_abbreviate_product(Solution, left, right)
result

# %%
assert_abbreviate_product(result, expected)
