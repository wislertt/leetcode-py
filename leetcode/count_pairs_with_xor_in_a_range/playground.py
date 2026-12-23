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
from helpers import assert_count_pairs, run_count_pairs
from solution import Solution

# %%
# Example test case
nums = [1, 4, 2, 7]
low = 2
high = 6
expected = 6

# %%
result = run_count_pairs(Solution, nums, low, high)
result

# %%
assert_count_pairs(result, expected)
