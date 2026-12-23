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
from helpers import assert_ways_to_buy_pens_pencils, run_ways_to_buy_pens_pencils
from solution import Solution

# %%
# Example test case
total = 20
cost1 = 10
cost2 = 5
expected = 9

# %%
result = run_ways_to_buy_pens_pencils(Solution, total, cost1, cost2)
result

# %%
assert_ways_to_buy_pens_pencils(result, expected)
