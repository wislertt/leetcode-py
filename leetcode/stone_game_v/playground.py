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
from helpers import assert_stone_game_v, run_stone_game_v
from solution import Solution

# %%
# Example test case
stone_value = [6, 2, 3, 4, 5, 5]
expected = 18

# %%
result = run_stone_game_v(Solution, stone_value)
result

# %%
assert_stone_game_v(result, expected)
