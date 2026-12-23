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
from helpers import assert_sum_four_divisors, run_sum_four_divisors
from solution import Solution

# %%
# Example test case
nums = [21, 4, 7]
expected = 32

# %%
result = run_sum_four_divisors(Solution, nums)
result

# %%
assert_sum_four_divisors(result, expected)
