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
from helpers import assert_get_descent_periods, run_get_descent_periods
from solution import Solution

# %%
# Example test case
prices = [3, 2, 1, 4]
expected = 7

# %%
result = run_get_descent_periods(Solution, prices)
result

# %%
assert_get_descent_periods(result, expected)
