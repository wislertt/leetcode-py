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
from helpers import assert_max_subsequence, run_max_subsequence
from solution import Solution

# %%
# Example test case
nums = [2, 1, 3, 3]
k = 2
expected = [3, 3]

# %%
result = run_max_subsequence(Solution, nums, k)
result

# %%
assert_max_subsequence(result, expected, nums, k)
