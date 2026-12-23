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
from helpers import assert_most_frequent, run_most_frequent
from solution import Solution

# %%
# Example test case
nums = [1, 100, 200, 1, 100]
key = 1
expected = 100

# %%
result = run_most_frequent(Solution, nums, key)
result

# %%
assert_most_frequent(result, expected)
