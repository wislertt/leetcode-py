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
from helpers import assert_largest_integer, run_largest_integer
from solution import Solution

# %%
# Example test case
num = 1234
expected = 3412

# %%
result = run_largest_integer(Solution, num)
result

# %%
assert_largest_integer(result, expected)
