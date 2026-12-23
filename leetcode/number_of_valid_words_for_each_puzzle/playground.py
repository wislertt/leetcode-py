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
from helpers import assert_find_num_of_valid_words, run_find_num_of_valid_words
from solution import Solution

# %%
# Example test case
words = ["apple", "pleas", "please"]
puzzles = ["aelwxyz", "aelpxyz", "aelpsxy", "saelpxy", "xaelpsy"]
expected = [0, 1, 3, 2, 0]

# %%
result = run_find_num_of_valid_words(Solution, words, puzzles)
result

# %%
assert_find_num_of_valid_words(result, expected)
