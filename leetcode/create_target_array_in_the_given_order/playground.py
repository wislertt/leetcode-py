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
from helpers import assert_create_target_array, run_create_target_array
from solution import Solution

# %%
# Example test case
nums = [0, 1, 2, 3, 4]
index = [0, 1, 2, 2, 1]
expected = [0, 4, 1, 3, 2]

# %%
result = run_create_target_array(Solution, nums, index)
result

# %%
assert_create_target_array(result, expected)
