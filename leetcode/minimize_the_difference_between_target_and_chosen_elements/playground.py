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
from helpers import assert_minimize_the_difference, run_minimize_the_difference
from solution import Solution

# %%
# Example test case
mat = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
target = 13
expected = 0

# %%
result = run_minimize_the_difference(Solution, mat, target)
result

# %%
assert_minimize_the_difference(result, expected)
