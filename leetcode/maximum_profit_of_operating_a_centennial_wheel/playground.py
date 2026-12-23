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
from helpers import assert_min_operations_max_profit, run_min_operations_max_profit
from solution import Solution

# %%
# Example test case
customers = [8, 3]
boarding_cost = 5
running_cost = 6
expected = 3

# %%
result = run_min_operations_max_profit(Solution, customers, boarding_cost, running_cost)
result

# %%
assert_min_operations_max_profit(result, expected)
