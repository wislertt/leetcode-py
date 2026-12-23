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
from helpers import assert_sum_of_beauties, run_sum_of_beauties
from solution import Solution

# %%
# Example test case
nums = [2, 4, 6, 4]
expected = 1

# %%
result = run_sum_of_beauties(Solution, nums)
result

# %%
assert_sum_of_beauties(result, expected)
