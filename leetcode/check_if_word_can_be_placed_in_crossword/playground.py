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
from helpers import assert_place_word_in_crossword, run_place_word_in_crossword
from solution import Solution

# %%
# Example test case
board = [["#", " ", "#"], [" ", " ", "#"], ["#", "c", " "]]
word = "abc"
expected = True

# %%
result = run_place_word_in_crossword(Solution, board, word)
result

# %%
assert_place_word_in_crossword(result, expected)
