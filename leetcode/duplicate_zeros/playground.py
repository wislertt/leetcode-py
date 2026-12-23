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
from helpers import assert_duplicate_zeros, run_duplicate_zeros
from solution import Solution

# %%
# Example test case
arr = [1, 0, 2, 3, 0, 4, 5, 0]
expected = [1, 0, 0, 2, 3, 0, 0, 4]

# %%
result = run_duplicate_zeros(Solution, arr)
result

# %%
assert_duplicate_zeros(result, expected)
