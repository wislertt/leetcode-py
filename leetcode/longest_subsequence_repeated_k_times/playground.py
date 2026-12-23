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
from helpers import assert_longest_subsequence_repeated_k, run_longest_subsequence_repeated_k
from solution import Solution

# %%
# Example test case
s = "letsleetcode"
k = 2
expected = "let"

# %%
result = run_longest_subsequence_repeated_k(Solution, s, k)
result

# %%
assert_longest_subsequence_repeated_k(result, expected)
