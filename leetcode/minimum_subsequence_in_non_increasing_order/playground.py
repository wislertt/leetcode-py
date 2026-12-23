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
from helpers import assert_min_subsequence, run_min_subsequence
from solution import Solution

# %%
# Example test case
nums = [4, 3, 10, 9, 8]
expected = [10, 9]

# %%
result = run_min_subsequence(Solution, nums)
result

# %%
assert_min_subsequence(result, expected)
