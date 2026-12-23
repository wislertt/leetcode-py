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
from helpers import assert_min_moves_to_make_palindrome, run_min_moves_to_make_palindrome
from solution import Solution

# %%
# Example test case
s = "aabb"
expected = 2

# %%
result = run_min_moves_to_make_palindrome(Solution, s)
result

# %%
assert_min_moves_to_make_palindrome(result, expected)
