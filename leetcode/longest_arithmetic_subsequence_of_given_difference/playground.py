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
from helpers import assert_longest_subsequence, run_longest_subsequence
from solution import Solution

# %%
# Example test case
arr = [1, 5, 7, 8, 5, 3, 4, 2, 1]
difference = -2
expected = 4

# %%
result = run_longest_subsequence(Solution, arr, difference)
result

# %%
assert_longest_subsequence(result, expected)
