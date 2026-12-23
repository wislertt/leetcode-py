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
from helpers import assert_number_of_arrays, run_number_of_arrays
from solution import Solution

# %%
# Example test case
s = "1317"
k = 2000
expected = 8

# %%
result = run_number_of_arrays(Solution, s, k)
result

# %%
assert_number_of_arrays(result, expected)
