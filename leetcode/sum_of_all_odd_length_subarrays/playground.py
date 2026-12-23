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
from helpers import assert_sum_odd_length_subarrays, run_sum_odd_length_subarrays
from solution import Solution

# %%
# Example test case
arr = [1, 4, 2, 5, 3]
expected = 58

# %%
result = run_sum_odd_length_subarrays(Solution, arr)
result

# %%
assert_sum_odd_length_subarrays(result, expected)
