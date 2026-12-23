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
from helpers import assert_most_words_found, run_most_words_found
from solution import Solution

# %%
# Example test case
sentences = ["please wait", "continue to fight", "continue to win"]
expected = 3

# %%
result = run_most_words_found(Solution, sentences)
result

# %%
assert_most_words_found(result, expected)
