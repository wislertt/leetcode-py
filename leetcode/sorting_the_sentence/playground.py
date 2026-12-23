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
from helpers import assert_sort_sentence, run_sort_sentence
from solution import Solution

# %%
# Example test case
s = "is2 sentence4 This1 a3"
expected = "This is a sentence"

# %%
result = run_sort_sentence(Solution, s)
result

# %%
assert_sort_sentence(result, expected)
