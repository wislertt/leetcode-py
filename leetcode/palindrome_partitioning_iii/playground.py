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
from helpers import assert_palindrome_partition, run_palindrome_partition
from solution import Solution

# %%
# Example test case
s = "abc"
k = 2
expected = 1

# %%
result = run_palindrome_partition(Solution, s, k)
result

# %%
assert_palindrome_partition(result, expected)
