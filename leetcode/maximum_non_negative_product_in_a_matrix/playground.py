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
from helpers import assert_max_product_path, run_max_product_path
from solution import Solution

# %%
# Example test case
grid = [[1, -2, 1], [1, -2, 1], [3, -4, 1]]
expected = 8

# %%
result = run_max_product_path(Solution, grid)
result

# %%
assert_max_product_path(result, expected)
