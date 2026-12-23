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
from helpers import assert_find_closest_number, run_find_closest_number
from solution import Solution

# %%
# Example test case
nums = [-4, -2, 1, 4, 8]
expected = 1

# %%
result = run_find_closest_number(Solution, nums)
result

# %%
assert_find_closest_number(result, expected)
