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
from helpers import assert_sum_of_digits, run_sum_of_digits
from solution import Solution

# %%
# Example test case
nums = [34, 23, 1, 24, 75, 33, 54, 8]
expected = 0

# %%
result = run_sum_of_digits(Solution, nums)
result

# %%
assert_sum_of_digits(result, expected)
