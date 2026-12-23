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
from helpers import assert_smallest_divisor, run_smallest_divisor
from solution import Solution

# %%
# Example test case
nums = [1, 2, 5, 9]
threshold = 6
expected = 5

# %%
result = run_smallest_divisor(Solution, nums, threshold)
result

# %%
assert_smallest_divisor(result, expected)
