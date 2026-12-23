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
from helpers import assert_single_divisor_triplet, run_single_divisor_triplet
from solution import Solution

# %%
# Example test case
nums = [4, 6, 7, 3, 2]
expected = 12

# %%
result = run_single_divisor_triplet(Solution, nums)
result

# %%
assert_single_divisor_triplet(result, expected)
