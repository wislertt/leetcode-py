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
from helpers import assert_num_of_strings, run_num_of_strings
from solution import Solution

# %%
# Example test case
patterns = ["a", "abc", "bc", "d"]
word = "abc"
expected = 3

# %%
result = run_num_of_strings(Solution, patterns, word)
result

# %%
assert_num_of_strings(result, expected)
