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
from helpers import assert_reinitialize_permutation, run_reinitialize_permutation
from solution import Solution

# %%
# Example test case
n = 6
expected = 4

# %%
result = run_reinitialize_permutation(Solution, n)
result

# %%
assert_reinitialize_permutation(result, expected)
