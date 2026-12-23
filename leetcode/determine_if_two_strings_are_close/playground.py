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
from helpers import assert_close_strings, run_close_strings
from solution import Solution

# %%
# Example test case
word1 = "abc"
word2 = "bca"
expected = True

# %%
result = run_close_strings(Solution, word1, word2)
result

# %%
assert_close_strings(result, expected)
