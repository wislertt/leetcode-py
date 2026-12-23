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
from helpers import assert_can_eat, run_can_eat
from solution import Solution

# %%
# Example test case
candies_count = [7, 4, 5, 3, 8]
queries = [[0, 2, 2], [4, 2, 4], [2, 13, 1000000000]]
expected = [True, False, True]

# %%
result = run_can_eat(Solution, candies_count, queries)
result

# %%
assert_can_eat(result, expected)
