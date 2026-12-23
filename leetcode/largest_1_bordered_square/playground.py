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
from helpers import assert_largest_1_bordered_square, run_largest_1_bordered_square
from solution import Solution

# %%
# Example test case
grid = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
expected = 9

# %%
result = run_largest_1_bordered_square(Solution, grid)
result

# %%
assert_largest_1_bordered_square(result, expected)
