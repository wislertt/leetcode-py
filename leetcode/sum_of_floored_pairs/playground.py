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
from helpers import assert_sum_of_floored_pairs, run_sum_of_floored_pairs
from solution import Solution

# %%
# Example test case
nums = [2, 5, 9]
expected = 10

# %%
result = run_sum_of_floored_pairs(Solution, nums)
result

# %%
assert_sum_of_floored_pairs(result, expected)
