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
from helpers import assert_max_taxi_earnings, run_max_taxi_earnings
from solution import Solution

# %%
# Example test case
n = 5
rides = [[2, 5, 4], [1, 5, 1]]
expected = 7

# %%
result = run_max_taxi_earnings(Solution, n, rides)
result

# %%
assert_max_taxi_earnings(result, expected)
