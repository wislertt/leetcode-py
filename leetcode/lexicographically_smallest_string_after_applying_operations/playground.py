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
from helpers import assert_find_lex_smallest_string, run_find_lex_smallest_string
from solution import Solution

# %%
# Example test case
s = "5525"
a = 9
b = 2
expected = "2050"

# %%
result = run_find_lex_smallest_string(Solution, s, a, b)
result

# %%
assert_find_lex_smallest_string(result, expected)
