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
from helpers import assert_kth_palindrome, run_kth_palindrome
from solution import Solution

# %%
# Example test case
queries = [1, 2, 3, 4, 5, 90]
int_length = 3
expected = [101, 111, 121, 131, 141, 999]

# %%
result = run_kth_palindrome(Solution, queries, int_length)
result

# %%
assert_kth_palindrome(result, expected)
