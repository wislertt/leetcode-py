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
from helpers import assert_closest_cost, run_closest_cost
from solution import Solution

# %%
# Example test case
base_costs = [1, 7]
topping_costs = [3, 4]
target = 10
expected = 10

# %%
result = run_closest_cost(Solution, base_costs, topping_costs, target)
result

# %%
assert_closest_cost(result, expected)
