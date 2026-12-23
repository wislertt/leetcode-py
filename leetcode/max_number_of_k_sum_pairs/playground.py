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
from helpers import assert_max_operations, run_max_operations
from solution import Solution

# %%
# Example test case
nums = [1, 2, 3, 4]
k = 5
expected = 2

# %%
result = run_max_operations(Solution, nums, k)
result

# %%
assert_max_operations(result, expected)
