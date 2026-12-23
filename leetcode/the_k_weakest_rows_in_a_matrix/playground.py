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
from helpers import assert_k_weakest_rows, run_k_weakest_rows
from solution import Solution

# %%
# Example test case
mat = [[1, 0, 0, 0], [1, 1, 1, 1], [1, 0, 0, 0], [1, 0, 0, 0]]
k = 2
expected = [0, 2]

# %%
result = run_k_weakest_rows(Solution, mat, k)
result

# %%
assert_k_weakest_rows(result, expected)
