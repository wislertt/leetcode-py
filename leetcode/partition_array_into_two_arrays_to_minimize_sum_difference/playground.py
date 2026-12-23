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
from helpers import assert_minimum_difference, run_minimum_difference
from solution import Solution

# %%
# Example test case
nums = [3, 9, 7, 3]
expected = 2

# %%
result = run_minimum_difference(Solution, nums)
result

# %%
assert_minimum_difference(result, expected)
