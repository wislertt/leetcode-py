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
from helpers import assert_min_characters, run_min_characters
from solution import Solution

# %%
# Example test case
a = "aba"
b = "caa"
expected = 2

# %%
result = run_min_characters(Solution, a, b)
result

# %%
assert_min_characters(result, expected)
