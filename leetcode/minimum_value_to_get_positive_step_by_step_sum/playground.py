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
from helpers import assert_min_start_value, run_min_start_value
from solution import Solution

# %%
# Example test case
nums = [-3, 2, -3, 4, 2]
expected = 5

# %%
result = run_min_start_value(Solution, nums)
result

# %%
assert_min_start_value(result, expected)
