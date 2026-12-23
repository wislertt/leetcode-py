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
from helpers import assert_count_valid_words, run_count_valid_words
from solution import Solution

# %%
# Example test case
sentence = "cat and  dog"
expected = 3

# %%
result = run_count_valid_words(Solution, sentence)
result

# %%
assert_count_valid_words(result, expected)
