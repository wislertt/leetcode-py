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
from helpers import assert_largest_sum_after_k_negations, run_largest_sum_after_k_negations
from solution import Solution

# %%
# Example test case
nums = [4, 2, 3]
k = 1
expected = 5

# %%
result = run_largest_sum_after_k_negations(Solution, nums, k)
result

# %%
assert_largest_sum_after_k_negations(result, expected)
