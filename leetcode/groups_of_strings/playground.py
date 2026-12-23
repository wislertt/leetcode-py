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
from helpers import assert_group_strings, run_group_strings
from solution import Solution

# %%
# Example test case
words = ["a", "b", "ab", "cde"]
expected = [2, 3]

# %%
result = run_group_strings(Solution, words)
result

# %%
assert_group_strings(result, expected)
