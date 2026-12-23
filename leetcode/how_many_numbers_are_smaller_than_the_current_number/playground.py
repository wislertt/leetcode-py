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
from helpers import assert_smaller_numbers_than_current, run_smaller_numbers_than_current
from solution import Solution

# %%
# Example test case
nums = [8, 1, 2, 2, 3]
expected = [4, 0, 1, 1, 3]

# %%
result = run_smaller_numbers_than_current(Solution, nums)
result

# %%
assert_smaller_numbers_than_current(result, expected)
