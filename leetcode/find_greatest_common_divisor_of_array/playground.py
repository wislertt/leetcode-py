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
from helpers import assert_find_gcd, run_find_gcd
from solution import Solution

# %%
# Example test case
nums = [2, 5, 6, 9, 10]
expected = 2

# %%
result = run_find_gcd(Solution, nums)
result

# %%
assert_find_gcd(result, expected)
