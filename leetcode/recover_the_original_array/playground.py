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
from helpers import assert_recover_array, run_recover_array
from solution import Solution

# %%
# Example test case
nums = [2, 10, 6, 4, 8, 12]
expected = [3, 7, 11]

# %%
result = run_recover_array(Solution, nums)
result

# %%
assert_recover_array(result, expected, nums)
