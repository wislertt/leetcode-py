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
from helpers import assert_break_palindrome, run_break_palindrome
from solution import Solution

# %%
# Example test case
palindrome = "abccba"
expected = "aaccba"

# %%
result = run_break_palindrome(Solution, palindrome)
result

# %%
assert_break_palindrome(result, expected)
