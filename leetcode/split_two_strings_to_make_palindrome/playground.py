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
from helpers import assert_check_palindrome_formation, run_check_palindrome_formation
from solution import Solution

# %%
# Example test case
a = "ulacfd"
b = "jizalu"
expected = True

# %%
result = run_check_palindrome_formation(Solution, a, b)
result

# %%
assert_check_palindrome_formation(result, expected)
