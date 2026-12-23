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
from helpers import assert_distinct_numbers, run_distinct_numbers
from solution import Solution

# %%
# Example test case
nums = [1, 2, 3, 2, 2, 1, 3]
k = 3
expected = [3, 2, 2, 2, 3]

# %%
result = run_distinct_numbers(Solution, nums, k)
result

# %%
assert_distinct_numbers(result, expected)
