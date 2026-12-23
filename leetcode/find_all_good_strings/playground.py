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
from helpers import assert_find_good_strings, run_find_good_strings
from solution import Solution

# %%
# Example test case
n = 2
s1 = "aa"
s2 = "da"
evil = "b"
expected = 51

# %%
result = run_find_good_strings(Solution, n, s1, s2, evil)
result

# %%
assert_find_good_strings(result, expected)
