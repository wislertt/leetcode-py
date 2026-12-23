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
from helpers import assert_nearest_exit, run_nearest_exit
from solution import Solution

# %%
# Example test case
maze = [["+", "+", ".", "+"], [".", ".", ".", "+"], ["+", "+", "+", "."]]
entrance = [1, 2]
expected = 1

# %%
result = run_nearest_exit(Solution, maze, entrance)
result

# %%
assert_nearest_exit(result, expected)
