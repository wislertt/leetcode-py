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
from helpers import assert_number_of_combinations, run_number_of_combinations
from solution import Solution

# %%
# Example test case
num = "327"
expected = 2

# %%
result = run_number_of_combinations(Solution, num)
result

# %%
assert_number_of_combinations(result, expected)
