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
from helpers import assert_max_result, run_max_result
from solution import Solution

# %%
# Example test case
nums = [1, -1, -2, 4, -7, 3]
k = 2
expected = 7

# %%
result = run_max_result(Solution, nums, k)
result

# %%
assert_max_result(result, expected)
