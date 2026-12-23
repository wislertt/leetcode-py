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
from helpers import assert_smallest_subsequence, run_smallest_subsequence
from solution import Solution

# %%
# Example test case
s = "leet"
k = 3
letter = "e"
repetition = 1
expected = "eet"

# %%
result = run_smallest_subsequence(Solution, s, k, letter, repetition)
result

# %%
assert_smallest_subsequence(result, expected)
