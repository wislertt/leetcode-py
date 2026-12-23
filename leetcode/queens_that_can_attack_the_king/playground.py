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
from helpers import assert_queens_attack_the_king, run_queens_attack_the_king
from solution import Solution

# %%
# Example test case
queens = [[0, 1], [1, 0], [4, 0], [0, 4], [3, 3], [2, 4]]
king = [0, 0]
expected = [[0, 1], [1, 0], [3, 3]]

# %%
result = run_queens_attack_the_king(Solution, queens, king)
result

# %%
assert_queens_attack_the_king(result, expected)
