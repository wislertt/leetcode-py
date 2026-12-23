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
from helpers import assert_largest_number, run_largest_number
from solution import Solution

# %%
# Example test case
cost = [4, 3, 2, 5, 6, 7, 2, 5, 5]
target = 9
expected = "7772"

# %%
result = run_largest_number(Solution, cost, target)
result

# %%
assert_largest_number(result, expected)
