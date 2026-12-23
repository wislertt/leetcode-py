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
from helpers import assert_largest_merge, run_largest_merge
from solution import Solution

# %%
# Example test case
word1 = "cabaa"
word2 = "bcaaa"
expected = "cbcabaaaaa"

# %%
result = run_largest_merge(Solution, word1, word2)
result

# %%
assert_largest_merge(result, expected)
