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
from helpers import assert_stone_game_ix, run_stone_game_ix
from solution import Solution

# %%
# Example test case
stones = [2, 1]
expected = True

# %%
result = run_stone_game_ix(Solution, stones)
result

# %%
assert_stone_game_ix(result, expected)
