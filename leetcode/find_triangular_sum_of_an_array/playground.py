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
from helpers import assert_triangular_sum, run_triangular_sum
from solution import Solution

# %%
# Example test case
nums = [1, 2, 3, 4, 5]
expected = 8

# %%
result = run_triangular_sum(Solution, nums)
result

# %%
assert_triangular_sum(result, expected)
