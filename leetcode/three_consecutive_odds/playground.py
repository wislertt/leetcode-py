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
from helpers import assert_three_consecutive_odds, run_three_consecutive_odds
from solution import Solution

# %%
# Example test case
arr = [1, 2, 34, 3, 4, 5, 7, 23, 12]
expected = True

# %%
result = run_three_consecutive_odds(Solution, arr)
result

# %%
assert_three_consecutive_odds(result, expected)
