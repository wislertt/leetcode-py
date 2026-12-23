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
from helpers import assert_count_k_difference, run_count_k_difference
from solution import Solution

# %%
# Example test case
nums = [1, 2, 2, 1]
k = 1
expected = 4

# %%
result = run_count_k_difference(Solution, nums, k)
result

# %%
assert_count_k_difference(result, expected)
