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
from helpers import assert_maximum_and_sum, run_maximum_and_sum
from solution import Solution

# %%
# Example test case
nums = [1, 2, 3, 4, 5, 6]
num_slots = 3
expected = 9

# %%
result = run_maximum_and_sum(Solution, nums, num_slots)
result

# %%
assert_maximum_and_sum(result, expected)
