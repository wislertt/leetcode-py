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
max_time = 30
edges = [[0, 1, 10], [1, 2, 10], [2, 5, 10], [0, 3, 1], [3, 4, 10], [4, 5, 15]]
passing_fees = [5, 1, 2, 20, 20, 3]
expected = 11

# %%
result = run_min_cost(Solution, max_time, edges, passing_fees)
result

# %%
assert_min_cost(result, expected)
