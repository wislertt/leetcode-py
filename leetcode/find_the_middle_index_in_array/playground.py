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
from helpers import assert_find_middle_index, run_find_middle_index
from solution import Solution

# %%
# Example test case
nums = [2, 3, -1, 8, 4]
expected = 3

# %%
result = run_find_middle_index(Solution, nums)
result

# %%
assert_find_middle_index(result, expected)
