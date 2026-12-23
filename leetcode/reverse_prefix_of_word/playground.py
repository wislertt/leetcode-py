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
from helpers import assert_reverse_prefix, run_reverse_prefix
from solution import Solution

# %%
# Example test case
word = "abcdefd"
ch = "d"
expected = "dcbaefd"

# %%
result = run_reverse_prefix(Solution, word, ch)
result

# %%
assert_reverse_prefix(result, expected)
