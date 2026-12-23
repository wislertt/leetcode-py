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
from helpers import assert_can_be_typed_words, run_can_be_typed_words
from solution import Solution

# %%
# Example test case
text = "hello world"
broken_letters = "ad"
expected = 1

# %%
result = run_can_be_typed_words(Solution, text, broken_letters)
result

# %%
assert_can_be_typed_words(result, expected)
