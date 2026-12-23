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
from helpers import assert_btree_game_winning_move, run_btree_game_winning_move
from solution import Solution

# %%
# Example test case
root_list: list[int | None] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
n = 11
x = 3
expected = True

# %%
result = run_btree_game_winning_move(Solution, root_list, n, x)
result

# %%
assert_btree_game_winning_move(result, expected)
