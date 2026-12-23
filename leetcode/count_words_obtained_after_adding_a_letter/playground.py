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
from helpers import assert_word_count, run_word_count
from solution import Solution

# %%
# Example test case
start_words = ["ant", "act", "tack"]
target_words = ["tack", "act", "acti"]
expected = 2

# %%
result = run_word_count(Solution, start_words, target_words)
result

# %%
assert_word_count(result, expected)
