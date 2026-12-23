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
from helpers import assert_is_good_array, run_is_good_array
from solution import Solution

# %%
# Example test case
nums = [12, 5, 7, 23]
expected = True

# %%
result = run_is_good_array(Solution, nums)
result

# %%
assert_is_good_array(result, expected)
