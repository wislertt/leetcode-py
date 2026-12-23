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
from helpers import assert_stone_game_vi, run_stone_game_vi
from solution import Solution

# %%
# Example test case
alice_values = [1, 3]
bob_values = [2, 1]
expected = 1

# %%
result = run_stone_game_vi(Solution, alice_values, bob_values)
result

# %%
assert_stone_game_vi(result, expected)
