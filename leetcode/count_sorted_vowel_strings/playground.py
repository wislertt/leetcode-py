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
from helpers import assert_count_vowel_strings, run_count_vowel_strings
from solution import Solution

# %%
# Example test case
n = 2
expected = 15

# %%
result = run_count_vowel_strings(Solution, n)
result

# %%
assert_count_vowel_strings(result, expected)
