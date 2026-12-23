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
from helpers import assert_k_length_apart, run_k_length_apart
from solution import Solution

# %%
# Example test case
nums = [1, 0, 0, 0, 1, 0, 0, 1]
k = 2
expected = True

# %%
result = run_k_length_apart(Solution, nums, k)
result

# %%
assert_k_length_apart(result, expected)
