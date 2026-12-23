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
from helpers import assert_diagonal_sort, run_diagonal_sort
from solution import Solution

# %%
# Example test case
mat = [[3, 3, 1, 1], [2, 2, 1, 2], [1, 1, 1, 2]]
expected = [[1, 1, 1, 1], [1, 2, 2, 2], [1, 2, 3, 3]]

# %%
result = run_diagonal_sort(Solution, mat)
result

# %%
assert_diagonal_sort(result, expected)
