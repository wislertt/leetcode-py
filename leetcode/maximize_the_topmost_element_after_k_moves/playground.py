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
from helpers import assert_maximum_top, run_maximum_top
from solution import Solution

# %%
# Example test case
nums = [5, 2, 2, 4, 0, 6]
k = 4
expected = 5

# %%
result = run_maximum_top(Solution, nums, k)
result

# %%
assert_maximum_top(result, expected)
