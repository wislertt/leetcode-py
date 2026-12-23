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
from helpers import assert_longest_beautiful_substring, run_longest_beautiful_substring
from solution import Solution

# %%
# Example test case
word = "aeiaaioaaaaeiiiiouuuooaauuaeiu"
expected = 13

# %%
result = run_longest_beautiful_substring(Solution, word)
result

# %%
assert_longest_beautiful_substring(result, expected)
