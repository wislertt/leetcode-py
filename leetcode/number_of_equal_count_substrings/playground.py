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
from helpers import assert_equal_count_substrings, run_equal_count_substrings
from solution import Solution

# %%
# Example test case
s = "aaabcbbcc"
count = 3
expected = 3

# %%
result = run_equal_count_substrings(Solution, s, count)
result

# %%
assert_equal_count_substrings(result, expected)
