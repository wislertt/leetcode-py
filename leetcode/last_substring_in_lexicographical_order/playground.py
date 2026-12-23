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
from helpers import assert_last_substring, run_last_substring
from solution import Solution

# %%
# Example test case
s = "abab"
expected = "bab"

# %%
result = run_last_substring(Solution, s)
result

# %%
assert_last_substring(result, expected)
