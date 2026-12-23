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
from helpers import assert_find_maximums, run_find_maximums
from solution import Solution

# %%
# Example test case
nums = [0, 1, 2, 4]
expected = [4, 2, 1, 0]

# %%
result = run_find_maximums(Solution, nums)
result

# %%
assert_find_maximums(result, expected)
