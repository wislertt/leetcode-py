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
from helpers import assert_distinct_echo_substrings, run_distinct_echo_substrings
from solution import Solution

# %%
# Example test case
text = "abcabcabc"
expected = 3

# %%
result = run_distinct_echo_substrings(Solution, text)
result

# %%
assert_distinct_echo_substrings(result, expected)
