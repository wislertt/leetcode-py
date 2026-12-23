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
from helpers import assert_build_array, run_build_array
from solution import Solution

# %%
# Example test case
nums = [0, 2, 1, 5, 3, 4]
expected = [0, 1, 2, 4, 5, 3]

# %%
result = run_build_array(Solution, nums)
result

# %%
assert_build_array(result, expected)
