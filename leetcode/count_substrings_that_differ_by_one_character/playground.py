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
from helpers import assert_count_substrings, run_count_substrings
from solution import Solution

# %%
# Example test case
s = "aba"
t = "baba"
expected = 6

# %%
result = run_count_substrings(Solution, s, t)
result

# %%
assert_count_substrings(result, expected)
