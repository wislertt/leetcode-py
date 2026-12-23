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
from helpers import assert_nim_game, run_nim_game
from solution import Solution

# %%
# Example test case
piles = [1, 2, 3]
expected = False

# %%
result = run_nim_game(Solution, piles)
result

# %%
assert_nim_game(result, expected)
