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
from helpers import assert_max_coins, run_max_coins
from solution import Solution

# %%
# Example test case
piles = [2, 4, 1, 2, 7, 8]
expected = 9

# %%
result = run_max_coins(Solution, piles)
result

# %%
assert_max_coins(result, expected)
