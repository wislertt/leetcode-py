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
from helpers import assert_max_ice_cream, run_max_ice_cream
from solution import Solution

# %%
# Example test case
costs = [1, 3, 2, 4, 1]
coins = 7
expected = 4

# %%
result = run_max_ice_cream(Solution, costs, coins)
result

# %%
assert_max_ice_cream(result, expected)
