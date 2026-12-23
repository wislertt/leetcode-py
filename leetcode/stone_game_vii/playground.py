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
from helpers import assert_stone_game_vii, run_stone_game_vii
from solution import Solution

# %%
# Example test case
stones = [5, 3, 1, 4, 2]
expected = 6

# %%
result = run_stone_game_vii(Solution, stones)
result

# %%
assert_stone_game_vii(result, expected)
