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
from helpers import assert_solve, run_solve
from solution import Solution

# %%
# Example test case
nums = [0, 1, 2, 3, 4, 5, 6, 7]
queries = [[0, 3], [5, 1], [4, 2]]
expected = [9, 18, 10]

# %%
result = run_solve(Solution, nums, queries)
result

# %%
assert_solve(result, expected)
