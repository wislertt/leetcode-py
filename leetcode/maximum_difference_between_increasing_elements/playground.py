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
from helpers import assert_maximum_difference, run_maximum_difference
from solution import Solution

# %%
# Example test case
nums = [7, 1, 5, 4]
expected = 4

# %%
result = run_maximum_difference(Solution, nums)
result

# %%
assert_maximum_difference(result, expected)
