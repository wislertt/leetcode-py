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
from helpers import assert_reconstruct_matrix, run_reconstruct_matrix
from solution import Solution

# %%
# Example test case
upper = 2
lower = 1
colsum = [1, 1, 1]
expected = [[1, 1, 0], [0, 0, 1]]

# %%
result = run_reconstruct_matrix(Solution, upper, lower, colsum)
result

# %%
assert_reconstruct_matrix(result, expected, upper, lower, colsum)
