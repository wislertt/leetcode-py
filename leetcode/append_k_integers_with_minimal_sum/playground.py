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
from helpers import assert_minimal_k_sum, run_minimal_k_sum
from solution import Solution

# %%
# Example test case
nums = [1, 4, 25, 10, 25]
k = 2
expected = 5

# %%
result = run_minimal_k_sum(Solution, nums, k)
result

# %%
assert_minimal_k_sum(result, expected)
