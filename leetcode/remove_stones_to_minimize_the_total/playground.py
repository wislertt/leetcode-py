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
from helpers import assert_min_stone_sum, run_min_stone_sum
from solution import Solution

# %%
# Example test case
piles = [5, 4, 9]
k = 2
expected = 12

# %%
result = run_min_stone_sum(Solution, piles, k)
result

# %%
assert_min_stone_sum(result, expected)
