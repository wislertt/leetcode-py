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
from helpers import assert_minimum_deletions, run_minimum_deletions
from solution import Solution

# %%
# Example test case
nums = [2, 10, 7, 5, 4, 1, 8, 6]
expected = 5

# %%
result = run_minimum_deletions(Solution, nums)
result

# %%
assert_minimum_deletions(result, expected)
