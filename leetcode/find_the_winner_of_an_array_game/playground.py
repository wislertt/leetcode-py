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
from helpers import assert_get_winner, run_get_winner
from solution import Solution

# %%
# Example test case
arr = [2, 1, 3, 5, 4, 6, 7]
k = 2
expected = 5

# %%
result = run_get_winner(Solution, arr, k)
result

# %%
assert_get_winner(result, expected)
