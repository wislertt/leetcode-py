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
from helpers import assert_tictactoe, run_tictactoe
from solution import Solution

# %%
# Example test case
moves = [[0, 0], [2, 0], [1, 1], [2, 1], [2, 2]]
expected = "A"

# %%
result = run_tictactoe(Solution, moves)
result

# %%
assert_tictactoe(result, expected)
