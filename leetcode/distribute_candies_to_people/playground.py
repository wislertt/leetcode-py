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
from helpers import assert_distribute_candies, run_distribute_candies
from solution import Solution

# %%
# Example test case
candies = 7
num_people = 4
expected = [1, 2, 3, 1]

# %%
result = run_distribute_candies(Solution, candies, num_people)
result

# %%
assert_distribute_candies(result, expected)
