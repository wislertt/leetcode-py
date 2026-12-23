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
cost = [6, 5, 7, 9, 2, 2]
expected = 23

# %%
result = run_minimum_cost(Solution, cost)
result

# %%
assert_minimum_cost(result, expected)
