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
from helpers import assert_gcd_sort, run_gcd_sort
from solution import Solution

# %%
# Example test case
nums = [7, 21, 3]
expected = True

# %%
result = run_gcd_sort(Solution, nums)
result

# %%
assert_gcd_sort(result, expected)
