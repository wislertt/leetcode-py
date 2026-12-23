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
from helpers import assert_min_cost, run_min_cost
from solution import Solution

# %%
# Example test case
start_pos = [1, 0]
home_pos = [2, 3]
row_costs = [5, 4, 3]
col_costs = [8, 2, 6, 7]
expected = 18

# %%
result = run_min_cost(Solution, start_pos, home_pos, row_costs, col_costs)
result

# %%
assert_min_cost(result, expected)
