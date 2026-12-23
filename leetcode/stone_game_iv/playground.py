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
from helpers import assert_winner_square_game, run_winner_square_game
from solution import Solution

# %%
# Example test case
n = 4
expected = True

# %%
result = run_winner_square_game(Solution, n)
result

# %%
assert_winner_square_game(result, expected)
