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
from helpers import assert_matrix_rank_transform, run_matrix_rank_transform
from solution import Solution

# %%
# Example test case
matrix = [[1, 2], [3, 4]]
expected = [[1, 2], [2, 3]]

# %%
result = run_matrix_rank_transform(Solution, matrix)
result

# %%
assert_matrix_rank_transform(result, expected)
