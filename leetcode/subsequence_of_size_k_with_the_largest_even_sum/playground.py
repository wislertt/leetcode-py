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
from helpers import assert_largest_even_sum, run_largest_even_sum
from solution import Solution

# %%
# Example test case
nums = [4, 1, 5, 3, 1]
k = 3
expected = 12

# %%
result = run_largest_even_sum(Solution, nums, k)
result

# %%
assert_largest_even_sum(result, expected)
