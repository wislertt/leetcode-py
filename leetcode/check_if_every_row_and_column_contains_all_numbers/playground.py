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
from helpers import assert_check_valid, run_check_valid
from solution import Solution

# %%
# Example test case
matrix = [[1, 2, 3], [3, 1, 2], [2, 3, 1]]
expected = True

# %%
result = run_check_valid(Solution, matrix)
result

# %%
assert_check_valid(result, expected)
