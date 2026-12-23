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
from helpers import assert_num_submat, run_num_submat
from solution import Solution

# %%
# Example test case
mat = [[1, 0, 1], [1, 1, 0], [1, 1, 0]]
expected = 13

# %%
result = run_num_submat(Solution, mat)
result

# %%
assert_num_submat(result, expected)
