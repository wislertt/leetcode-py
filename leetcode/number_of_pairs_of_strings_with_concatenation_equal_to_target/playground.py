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
from helpers import assert_num_of_pairs, run_num_of_pairs
from solution import Solution

# %%
# Example test case
nums = ["777", "7", "77", "77"]
target = "7777"
expected = 4

# %%
result = run_num_of_pairs(Solution, nums, target)
result

# %%
assert_num_of_pairs(result, expected)
