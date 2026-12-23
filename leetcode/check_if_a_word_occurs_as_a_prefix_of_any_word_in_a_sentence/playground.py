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
from helpers import assert_is_prefix_of_word, run_is_prefix_of_word
from solution import Solution

# %%
# Example test case
sentence = "i love eating burger"
search_word = "burg"
expected = 4

# %%
result = run_is_prefix_of_word(Solution, sentence, search_word)
result

# %%
assert_is_prefix_of_word(result, expected)
