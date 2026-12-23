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
from helpers import assert_sort_string, run_sort_string
from solution import Solution

# %%
# Example test case
s = "aaaabbbbcccc"
expected = "abccbaabccba"

# %%
result = run_sort_string(Solution, s)
result

# %%
assert_sort_string(result, expected)
