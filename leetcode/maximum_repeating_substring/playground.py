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
from helpers import assert_max_repeating, run_max_repeating
from solution import Solution

# %%
# Example test case
sequence = "ababc"
word = "ab"
expected = 2

# %%
result = run_max_repeating(Solution, sequence, word)
result

# %%
assert_max_repeating(result, expected)
