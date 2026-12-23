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
from helpers import assert_arrange_words, run_arrange_words
from solution import Solution

# %%
# Example test case
text = "Leetcode is cool"
expected = "Is cool leetcode"

# %%
result = run_arrange_words(Solution, text)
result

# %%
assert_arrange_words(result, expected)
