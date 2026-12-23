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
from helpers import assert_longest_nice_substring, run_longest_nice_substring
from solution import Solution

# %%
# Example test case
s = "YazaAay"
expected = "aAa"

# %%
result = run_longest_nice_substring(Solution, s)
result

# %%
assert_longest_nice_substring(result, expected)
