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
from helpers import assert_get_no_zero_integers, run_get_no_zero_integers
from solution import Solution

# %%
# Example test case
n = 11
expected = [2, 9]

# %%
result = run_get_no_zero_integers(Solution, n)
result

# %%
assert_get_no_zero_integers(result, expected)
