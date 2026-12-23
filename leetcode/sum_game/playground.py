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
from helpers import assert_sum_game, run_sum_game
from solution import Solution

# %%
# Example test case
num = "25??"
expected = True

# %%
result = run_sum_game(Solution, num)
result

# %%
assert_sum_game(result, expected)
