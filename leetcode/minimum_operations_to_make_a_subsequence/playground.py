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
from helpers import assert_min_operations, run_min_operations
from solution import Solution

# %%
# Example test case
target = [5, 1, 3]
arr = [9, 4, 2, 3, 4]
expected = 2

# %%
result = run_min_operations(Solution, target, arr)
result

# %%
assert_min_operations(result, expected)
