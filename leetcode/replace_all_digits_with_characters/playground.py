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
from helpers import assert_replace_digits, run_replace_digits
from solution import Solution

# %%
# Example test case
s = "a1c1e1"
expected = "abcdef"

# %%
result = run_replace_digits(Solution, s)
result

# %%
assert_replace_digits(result, expected)
