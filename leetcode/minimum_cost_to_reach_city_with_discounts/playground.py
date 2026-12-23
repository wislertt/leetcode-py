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
from helpers import assert_minimum_cost, run_minimum_cost
from solution import Solution

# %%
# Example test case
n = 5
highways = [[0, 1, 4], [2, 1, 3], [1, 4, 11], [3, 2, 3], [3, 4, 2]]
discounts = 1
expected = 9

# %%
result = run_minimum_cost(Solution, n, highways, discounts)
result

# %%
assert_minimum_cost(result, expected)
