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
from helpers import assert_halve_array, run_halve_array
from solution import Solution

# %%
# Example test case
nums = [5, 19, 8, 1]
expected = 3

# %%
result = run_halve_array(Solution, nums)
result

# %%
assert_halve_array(result, expected)
