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
from helpers import assert_find_final_value, run_find_final_value
from solution import Solution

# %%
# Example test case
nums = [5, 3, 6, 1, 12]
original = 3
expected = 24

# %%
result = run_find_final_value(Solution, nums, original)
result

# %%
assert_find_final_value(result, expected)
