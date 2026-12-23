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
from helpers import assert_can_convert, run_can_convert
from solution import Solution

# %%
# Example test case
str1 = "aabcc"
str2 = "ccdee"
expected = True

# %%
result = run_can_convert(Solution, str1, str2)
result

# %%
assert_can_convert(result, expected)
