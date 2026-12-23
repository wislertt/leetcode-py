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
from helpers import assert_find_farmland, run_find_farmland
from solution import Solution

# %%
# Example test case
land = [[1, 0, 0], [0, 1, 1], [0, 1, 1]]
expected = [[0, 0, 0, 0], [1, 1, 2, 2]]

# %%
result = run_find_farmland(Solution, land)
result

# %%
assert_find_farmland(result, expected)
