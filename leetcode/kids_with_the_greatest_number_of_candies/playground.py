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
from helpers import assert_kids_with_candies, run_kids_with_candies
from solution import Solution

# %%
# Example test case
candies = [2, 3, 5, 1, 3]
extra_candies = 3
expected = [True, True, True, False, True]

# %%
result = run_kids_with_candies(Solution, candies, extra_candies)
result

# %%
assert_kids_with_candies(result, expected)
