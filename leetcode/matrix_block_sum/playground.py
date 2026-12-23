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
from helpers import assert_matrix_block_sum, run_matrix_block_sum
from solution import Solution

# %%
# Example test case
mat = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
k = 1
expected = [[12, 21, 16], [27, 45, 33], [24, 39, 28]]

# %%
result = run_matrix_block_sum(Solution, mat, k)
result

# %%
assert_matrix_block_sum(result, expected)
