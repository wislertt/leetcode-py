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
from helpers import assert_count_vowel_substrings, run_count_vowel_substrings
from solution import Solution

# %%
# Example test case
word = "cuaieuouac"
expected = 7

# %%
result = run_count_vowel_substrings(Solution, word)
result

# %%
assert_count_vowel_substrings(result, expected)
