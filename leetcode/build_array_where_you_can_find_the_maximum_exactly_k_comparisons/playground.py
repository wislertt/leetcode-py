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
from helpers import assert_num_of_arrays, run_num_of_arrays
from solution import Solution

# %%
# Example test case
n = 2
m = 3
k = 1
expected = 6

# %%
result = run_num_of_arrays(Solution, n, m, k)
result

# %%
assert_num_of_arrays(result, expected)
