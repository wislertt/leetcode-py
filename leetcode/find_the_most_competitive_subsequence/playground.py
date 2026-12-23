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
from helpers import assert_most_competitive, run_most_competitive
from solution import Solution

# %%
# Example test case
nums = [3, 5, 2, 6]
k = 2
expected = [2, 6]

# %%
result = run_most_competitive(Solution, nums, k)
result

# %%
assert_most_competitive(result, expected)
