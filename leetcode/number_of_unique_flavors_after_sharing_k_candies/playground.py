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
from helpers import assert_share_candies, run_share_candies
from solution import Solution

# %%
# Example test case
candies = [1, 2, 2, 3, 4, 3]
k = 3
expected = 3

# %%
result = run_share_candies(Solution, candies, k)
result

# %%
assert_share_candies(result, expected)
