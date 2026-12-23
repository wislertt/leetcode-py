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
from helpers import assert_num_different_integers, run_num_different_integers
from solution import Solution

# %%
# Example test case
word = "a123bc34d8ef34"
expected = 3

# %%
result = run_num_different_integers(Solution, word)
result

# %%
assert_num_different_integers(result, expected)
