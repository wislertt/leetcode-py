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
from helpers import assert_minimum_operations, run_minimum_operations
from solution import Solution

# %%
# Example test case
grid = [[1, 1, 0], [0, 1, 1], [1, 1, 1]]
expected = 3

# %%
result = run_minimum_operations(Solution, grid)
result

# %%
assert_minimum_operations(result, expected)
