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
from helpers import assert_find_lonely, run_find_lonely
from solution import Solution

# %%
# Example test case
nums = [10, 6, 5, 8]
expected = [10, 8]

# %%
result = run_find_lonely(Solution, nums)
result

# %%
assert_find_lonely(result, expected)
