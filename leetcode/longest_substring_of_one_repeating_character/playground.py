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
from helpers import assert_longest_repeating, run_longest_repeating
from solution import Solution

# %%
# Example test case
s = "babacc"
query_characters = "bcb"
query_indices = [1, 3, 3]
expected = [3, 3, 4]

# %%
result = run_longest_repeating(Solution, s, query_characters, query_indices)
result

# %%
assert_longest_repeating(result, expected)
