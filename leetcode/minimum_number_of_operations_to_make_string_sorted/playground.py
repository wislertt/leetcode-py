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
from helpers import assert_make_string_sorted, run_make_string_sorted
from solution import Solution

# %%
# Example test case
s = "cba"
expected = 5

# %%
result = run_make_string_sorted(Solution, s)
result

# %%
assert_make_string_sorted(result, expected)
