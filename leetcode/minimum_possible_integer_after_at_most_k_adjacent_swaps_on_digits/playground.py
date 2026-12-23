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
from helpers import assert_min_integer, run_min_integer
from solution import Solution

# %%
# Example test case
num = "4321"
k = 4
expected = "1342"

# %%
result = run_min_integer(Solution, num, k)
result

# %%
assert_min_integer(result, expected)
