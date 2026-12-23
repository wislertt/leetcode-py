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
from helpers import assert_is_possible_divide, run_is_possible_divide
from solution import Solution

# %%
# Example test case
nums = [1, 2, 3, 3, 4, 4, 5, 6]
k = 4
expected = True

# %%
result = run_is_possible_divide(Solution, nums, k)
result

# %%
assert_is_possible_divide(result, expected)
