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
from helpers import assert_find_rotation, run_find_rotation
from solution import Solution

# %%
# Example test case
mat = [[0, 1], [1, 0]]
target = [[1, 0], [0, 1]]
expected = True

# %%
result = run_find_rotation(Solution, mat, target)
result

# %%
assert_find_rotation(result, expected)
