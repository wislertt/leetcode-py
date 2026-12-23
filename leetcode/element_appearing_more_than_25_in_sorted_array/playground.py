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
from helpers import assert_find_special_integer, run_find_special_integer
from solution import Solution

# %%
# Example test case
arr = [1, 2, 2, 6, 6, 6, 6, 7, 10]
expected = 6

# %%
result = run_find_special_integer(Solution, arr)
result

# %%
assert_find_special_integer(result, expected)
