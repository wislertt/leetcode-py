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
from helpers import assert_largest_magic_square, run_largest_magic_square
from solution import Solution

# %%
# Example test case
grid = [[5, 1, 3, 1], [9, 3, 3, 1], [1, 3, 3, 8]]
expected = 2

# %%
result = run_largest_magic_square(Solution, grid)
result

# %%
assert_largest_magic_square(result, expected)
