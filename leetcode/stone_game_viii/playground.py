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
from helpers import assert_stone_game_viii, run_stone_game_viii
from solution import Solution

# %%
# Example test case
stones = [-1, 2, -3, 4, -5]
expected = 5

# %%
result = run_stone_game_viii(Solution, stones)
result

# %%
assert_stone_game_viii(result, expected)
